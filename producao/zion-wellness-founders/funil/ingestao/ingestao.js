// Wellness Founders · preparação da ingestão Meta → ClickMax (SOMENTE funções puras, sem rede, sem envio).
// Mecanismo real recomendado: integração nativa do ClickMax (Tráfego → Formulários de anúncio). Este módulo documenta e
// testa o mapeamento, a regra de consentimento, a chave de duplicidade e a conciliação com dados fictícios.
const FORMULARIO='1687046443148836';
const TZ='America/Sao_Paulo';

function normalizePhone(raw){
  if(raw==null) return null;
  let d=String(raw).replace(/\D/g,'');
  if(!d) return null;
  if(d.startsWith('00')) d=d.slice(2);
  if((d.length===10||d.length===11)) d='55'+d;           // DDD + número sem país
  if(!d.startsWith('55')||(d.length!==12&&d.length!==13)) return null; // só Brasil; senão revisão humana
  const local=d.slice(4);                                  // sem 55+DDD
  if(d.length===13&&local[0]!=='9') return null;           // celular de 9 dígitos precisa começar com 9
  return '+'+d;
}
function normalizeEmail(raw){
  if(!raw) return null; const e=String(raw).trim().toLowerCase();
  return /^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(e)?e:null;
}
const FAIXA={ 'Sim':'A partir de R$ 50 mil','Ainda não':'Abaixo de R$ 50 mil','Prefiro conversar primeiro':'Prefere conversar primeiro' };
const OK=new Set(['sim','s','yes']);
function toSaoPaulo(iso){
  const d=new Date(iso); if(isNaN(d)) return null;
  return new Intl.DateTimeFormat('pt-BR',{timeZone:TZ,dateStyle:'short',timeStyle:'medium'}).format(d);
}
// Meta lead (linha do Windsor `facebook_leads` ou payload do Graph) → plano de gravação. NÃO grava nada.
function mapLead(l){
  const phone=normalizePhone(l.phone_number??l.phone), email=normalizeEmail(l.email);
  const erros=[];
  if(String(l.form_id)!==FORMULARIO) erros.push('form_id diferente do formulário Wellness Founders: ignorar');
  if(!l.id) erros.push('sem id do lead Meta (chave de idempotência)');
  if(!phone&&!email) erros.push('sem telefone nem e-mail válidos: ClickMax marca como Ignorado');
  const consent=OK.has(String(l.whatsapp_ok||'').trim().toLowerCase());
  const faixa=FAIXA[String(l.faixa_50k||'').trim()]||null;
  const tags=['ZW_NOVO_LEAD','ZW_ORIGEM_META'];
  if(faixa==='A partir de R$ 50 mil') tags.push('ZW_TICKET_50K_MAIS');
  else if(faixa==='Abaixo de R$ 50 mil') tags.push('ZW_TICKET_ABAIXO_50K');
  if(consent) tags.push('ZW_WHATSAPP_AUTORIZADO');
  // etapa PRELIMINAR (o R$ 50 mil é parâmetro sujeito a aprovação comercial e jurídica; resposta declarada não comprova capacidade)
  const etapa=!faixa?'aguardando_qualificacao':faixa==='A partir de R$ 50 mil'?'qualificado_preliminar':faixa==='Abaixo de R$ 50 mil'?'abaixo_do_minimo_preliminar':'aguardando_qualificacao';
  return {
    valido: erros.length===0, erros,
    idempotencyKey: l.id?`meta:${l.id}`:null,
    dedupe: {phone, email},
    contato: {nome:l.full_name||null, phone, email, cidade:l.city||null, estado:l.state||null},
    camposZW: {
      'ZW Perfil':l.perfil||null,'ZW Interesse':l.interesse||null,'ZW Faixa de investimento':faixa,
      'ZW Prazo para investir':l.prazo||null,'ZW Autoriza WhatsApp':consent?'Sim':(l.whatsapp_ok?'Não':null)
    },
    tags, etapa,
    mensagemAutomaticaPermitida: consent&&!!phone,   // regra de consentimento: só com "Sim" + telefone válido
    origem: {
      fonte:'Formulário de anúncio (Meta)', metaLeadId:l.id||null, formId:l.form_id||null, formName:l.form_name||null,
      campanhaId:l.campaign_id||null, campanha:l.campaign||null, conjuntoId:l.adset_id||null, conjunto:l.adset_name||null,
      anuncio:l.ad_name||null, entradaUTC:l.created_time||null, entradaSaoPaulo:toSaoPaulo(l.created_time)
    }
  };
}
// Conciliação: leads do Meta × contatos do ClickMax. Não altera nada, só informa.
function reconciliar(metaLeads, clickmaxContatos){
  const mapa=new Map(); const dupMeta=[];
  const vistos=new Set();
  for(const l of metaLeads){ const m=mapLead(l); if(!m.idempotencyKey) continue;
    if(vistos.has(m.idempotencyKey)) {dupMeta.push(m.idempotencyKey);continue;} vistos.add(m.idempotencyKey); mapa.set(m.idempotencyKey,m); }
  const porTel=new Map(), porMail=new Map();
  for(const c of clickmaxContatos){ const p=normalizePhone(c.telefone), e=normalizeEmail(c.email);
    if(p) porTel.set(p,c); if(e) porMail.set(e,c); }
  const faltando=[],presentes=[],ignorados=[],jaEmOutroFunil=[];
  for(const [k,m] of mapa){
    if(!m.valido){ignorados.push({k,erros:m.erros});continue;}
    const c=(m.dedupe.phone&&porTel.get(m.dedupe.phone))||(m.dedupe.email&&porMail.get(m.dedupe.email));
    if(!c){faltando.push(k);continue;}
    presentes.push(k);
    if(c.pipelines&&c.pipelines.some(p=>p!=='Wellness Founders · Investidores')) jaEmOutroFunil.push({k,pipelines:c.pipelines});
  }
  return {totalMeta:mapa.size,presentes,faltando,ignorados,duplicadosNoMeta:dupMeta,jaEmOutroFunil};
}
module.exports={normalizePhone,normalizeEmail,mapLead,reconciliar,toSaoPaulo,FORMULARIO};
