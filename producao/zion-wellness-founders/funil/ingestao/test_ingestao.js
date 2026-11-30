// Testes com DADOS FICTÍCIOS. Sem rede, sem ClickMax, sem Meta, sem mensagens.
const assert=require('assert');const {normalizePhone,normalizeEmail,mapLead,reconciliar,FORMULARIO}=require('./ingestao');
let n=0;const t=(nome,f)=>{f();n++;console.log('ok',nome);};
const base={id:'FICT-1',created_time:'2026-12-01T13:05:09+0000',form_id:FORMULARIO,form_name:'ZION WELLNESS FOUNDERS | v1 (29/11)',
 campaign_id:'C1',campaign:'ZWR | FICTICIA',adset_id:'S1',adset_name:'Conjunto fictício',ad_name:'Carrossel fictício',
 full_name:'Pessoa Fictícia',phone_number:'+55 (48) 99999-0001',email:'  Ficticia@Exemplo.COM ',city:'Florianópolis',state:'SC',
 perfil:'Empresário',interesse:'Os dois',faixa_50k:'Sim',prazo:'Em até 3 meses',whatsapp_ok:'Sim'};
t('telefone BR em vários formatos',()=>{
  assert.strictEqual(normalizePhone('+5548999990001'),'+5548999990001');
  assert.strictEqual(normalizePhone('(48) 99999-0001'),'+5548999990001');
  assert.strictEqual(normalizePhone('48999990001'),'+5548999990001');
  assert.strictEqual(normalizePhone('4833330001'),'+554833330001');
  assert.strictEqual(normalizePhone('0055 48 99999 0001'),'+5548999990001');
  assert.strictEqual(normalizePhone('+1 305 555 0100'),null);   // fora do Brasil: revisão humana
  assert.strictEqual(normalizePhone('12345'),null);
  assert.strictEqual(normalizePhone('+5548899990001'),null);     // celular de 9 dígitos que não começa com 9
  assert.strictEqual(normalizePhone(null),null);});
t('e-mail normalizado',()=>{assert.strictEqual(normalizeEmail('  Ficticia@Exemplo.COM '),'ficticia@exemplo.com');assert.strictEqual(normalizeEmail('x@y'),null);});
t('lead qualificado preliminar, com consentimento',()=>{
  const m=mapLead(base);assert.ok(m.valido);assert.strictEqual(m.idempotencyKey,'meta:FICT-1');
  assert.strictEqual(m.camposZW['ZW Faixa de investimento'],'A partir de R$ 50 mil');
  assert.deepStrictEqual(m.tags,['ZW_NOVO_LEAD','ZW_ORIGEM_META','ZW_TICKET_50K_MAIS','ZW_WHATSAPP_AUTORIZADO']);
  assert.strictEqual(m.etapa,'qualificado_preliminar');assert.strictEqual(m.mensagemAutomaticaPermitida,true);
  assert.strictEqual(m.origem.entradaSaoPaulo.includes('01/12/2026'),true);assert.strictEqual(m.origem.fonte,'Formulário de anúncio (Meta)');});
t('sem consentimento: nenhuma mensagem automática',()=>{
  const m=mapLead({...base,whatsapp_ok:'Não'});assert.strictEqual(m.mensagemAutomaticaPermitida,false);
  assert.ok(!m.tags.includes('ZW_WHATSAPP_AUTORIZADO'));assert.strictEqual(m.camposZW['ZW Autoriza WhatsApp'],'Não');});
t('consentimento "Sim" mas telefone inválido: sem mensagem',()=>{
  const m=mapLead({...base,phone_number:'123'});assert.strictEqual(m.mensagemAutomaticaPermitida,false);assert.ok(m.valido);});
t('abaixo do mínimo e "prefere conversar" não viram qualificado',()=>{
  assert.strictEqual(mapLead({...base,faixa_50k:'Ainda não'}).etapa,'abaixo_do_minimo_preliminar');
  const c=mapLead({...base,faixa_50k:'Prefiro conversar primeiro'});assert.strictEqual(c.etapa,'aguardando_qualificacao');
  assert.ok(!c.tags.includes('ZW_TICKET_50K_MAIS')&&!c.tags.includes('ZW_TICKET_ABAIXO_50K'));});
t('formulário errado é recusado (identificação exclusiva)',()=>{
  const m=mapLead({...base,form_id:'2402615837235072'});assert.strictEqual(m.valido,false);assert.ok(m.erros[0].includes('form_id'));});
t('sem telefone e sem e-mail = ignorado',()=>{
  const m=mapLead({...base,phone_number:null,email:''});assert.strictEqual(m.valido,false);});
t('conciliação: faltando, presentes, duplicados, outro funil, ignorados',()=>{
  const metas=[base,{...base,id:'FICT-2',phone_number:'48999990002',email:'dois@exemplo.com'},{...base,id:'FICT-3',phone_number:'48999990003',email:'tres@exemplo.com'},
    {...base,id:'FICT-1'},{...base,id:'FICT-4',phone_number:null,email:null},{...base,id:'FICT-5',form_id:'outro'}];
  const cm=[{telefone:'+5548999990001',email:null,pipelines:['Wellness Founders · Investidores']},
            {telefone:null,email:'dois@exemplo.com',pipelines:['Funil Zion · Novo lead → Reunião → Venda']}];
  const r=reconciliar(metas,cm);
  assert.deepStrictEqual(r.presentes.sort(),['meta:FICT-1','meta:FICT-2']);assert.deepStrictEqual(r.faltando,['meta:FICT-3']);
  assert.deepStrictEqual(r.duplicadosNoMeta,['meta:FICT-1']);assert.strictEqual(r.ignorados.length,2);
  assert.deepStrictEqual(r.jaEmOutroFunil.map(x=>x.k),['meta:FICT-2']);});
console.log(`\n${n} testes ok, 0 falhas`);
