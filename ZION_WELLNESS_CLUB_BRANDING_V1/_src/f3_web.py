"""F3 · Sistema digital (09). Gera components.css, components.html e templates. python3 _src/f3_web.py"""
import sys,pathlib;sys.path.insert(0,str(pathlib.Path(__file__).parent))
import brand as b, theme as t
ALT="A"
O=b.ROOT/"09_DIGITAL_DESIGN_SYSTEM"; (O/"templates").mkdir(exist_ok=True)
CONC="Imagem conceitual · projeto em desenvolvimento"
def logo(sc="positivo",orient="h",h=44):
    s=b.logo_svg(ALT,sc,orient); return s.replace("<svg ",f'<svg role="img" aria-label="Zion Wellness Club" style="height:{h}px;width:auto" ',1)
IMG=lambda n,k="conceito":f"../05_PHOTOGRAPHY/assets/{k}/{n}.jpg"
CSS=t.font_face("../04_TYPOGRAPHY/fonts")+t.root_vars()+"""
:root{--bg:#F8F5EE;--fg:#262B27;--brand:#243D32;--r:4px;--max:1180px}
*{box-sizing:border-box}html{-webkit-text-size-adjust:100%}
body{margin:0;background:var(--bg);color:var(--fg);font:400 16px/1.65 'Manrope','DM Sans',system-ui,sans-serif}
img{max-width:100%;display:block}
h1,h2,h3{font-family:'Cormorant Garamond','Playfair Display',Georgia,serif;font-weight:500;color:var(--brand);line-height:1.08;margin:0 0 .5em;letter-spacing:-.005em}
h1{font-size:clamp(40px,8vw,76px)}h2{font-size:clamp(32px,5vw,48px)}h3{font-size:24px;font-weight:600}
p{margin:0 0 1em;max-width:62ch}
.eyebrow{font:600 11px/1.3 'Manrope';letter-spacing:.24em;text-transform:uppercase;color:#4E5E44;margin:0 0 16px}
.quote{font-family:'Cormorant Garamond',Georgia,serif;font-style:italic;font-size:clamp(26px,4vw,38px);line-height:1.2;color:var(--brand)}
.wrap{max-width:var(--max);margin:0 auto;padding:0 20px}
section.band{padding:64px 0}.band--sand{background:var(--zwc-sand)}.band--forest{background:var(--zwc-forest);color:var(--zwc-offwhite)}
.band--forest h1,.band--forest h2,.band--forest h3,.band--forest .quote{color:var(--zwc-offwhite)}.band--forest .eyebrow{color:var(--zwc-sand)}
a{color:var(--brand);text-underline-offset:3px;text-decoration-thickness:1px}a:hover{text-decoration-thickness:2px}
:focus-visible{outline:3px solid var(--zwc-forest);outline-offset:3px;box-shadow:0 0 0 6px var(--zwc-sand)}
.band--forest :focus-visible{outline-color:var(--zwc-sand);box-shadow:none}
.link-arrow::after{content:" →"}
.btn{display:inline-flex;align-items:center;justify-content:center;min-height:48px;padding:0 28px;border-radius:2px;border:1px solid var(--brand);font:600 13px/1 'Manrope';letter-spacing:.14em;text-transform:uppercase;text-decoration:none;cursor:pointer;transition:background .2s,color .2s}
.btn--primary{background:var(--zwc-forest);color:var(--zwc-offwhite)}.btn--primary:hover{background:var(--zwc-forest-deep)}
.btn--secondary{background:transparent;color:var(--brand)}.btn--secondary:hover{background:var(--zwc-sand)}
.btn--light{background:var(--zwc-offwhite);color:var(--zwc-forest);border-color:var(--zwc-offwhite)}
.btn--ghost{border-color:transparent;color:var(--brand);padding:0 8px;text-decoration:underline}
.btn[disabled]{opacity:.45;cursor:not-allowed}
.field{display:block;margin:0 0 20px}.field>span{display:block;font:600 12px/1.2 'Manrope';letter-spacing:.12em;text-transform:uppercase;margin-bottom:8px;color:var(--fg)}
.field input,.field select,.field textarea{width:100%;min-height:48px;padding:12px 14px;font:400 16px 'Manrope';color:var(--fg);background:#fff;border:1px solid #6B706A;border-radius:2px}
.field small{display:block;color:#4A4F4A;font-size:13px;margin-top:6px}
.choice{display:flex;gap:12px;align-items:flex-start;margin:0 0 12px;font-size:15px}.choice input{margin-top:5px;width:18px;height:18px;accent-color:#243D32}
.card{background:#fff;border:1px solid rgba(36,61,50,.16);border-radius:2px;padding:28px}.card h3{margin-top:0}
.card--sand{background:var(--zwc-sand-light);border-color:transparent}.card--forest{background:var(--zwc-forest);color:var(--zwc-offwhite);border-color:transparent}.card--forest h3{color:var(--zwc-offwhite)}
.grid{display:grid;gap:20px}.grid-3{grid-template-columns:repeat(auto-fit,minmax(240px,1fr))}.grid-2{grid-template-columns:repeat(auto-fit,minmax(300px,1fr))}
.badge{display:inline-block;padding:6px 12px;border:1px solid var(--brand);border-radius:99px;font:600 11px/1 'Manrope';letter-spacing:.18em;text-transform:uppercase;color:var(--brand);background:var(--zwc-sand-light)}
.badge--dev::before{content:"";display:inline-block;width:7px;height:7px;border-radius:50%;background:var(--zwc-forest);margin-right:8px;vertical-align:1px}
.header{background:var(--bg);border-bottom:1px solid rgba(36,61,50,.14)}.header .wrap{display:flex;align-items:center;justify-content:space-between;gap:16px;min-height:76px}
.nav{display:none;gap:28px}.nav a{font:600 12px 'Manrope';letter-spacing:.16em;text-transform:uppercase;text-decoration:none;padding:8px 0;border-bottom:1px solid transparent}.nav a:hover,.nav a[aria-current]{border-color:var(--zwc-wood)}
@media(min-width:860px){.nav{display:flex}}
.footer{background:var(--zwc-forest);color:var(--zwc-sand);padding:56px 0 32px;font-size:14px}.footer a{color:var(--zwc-offwhite)}.footer small{display:block;margin-top:32px;opacity:.85;max-width:70ch}
.hero{display:grid;gap:40px;align-items:center;padding:56px 0}@media(min-width:900px){.hero{grid-template-columns:1.1fr .9fr;padding:88px 0}}
figure{margin:0}figcaption{font-size:12px;letter-spacing:.06em;color:#4A4F4A;margin-top:10px}
.arch{border-radius:999px 999px 0 0;overflow:hidden;aspect-ratio:4/5;background:var(--zwc-sand)}.arch img{width:100%;height:100%;object-fit:cover}
.hairline{border:0;border-top:1px solid var(--zwc-wood);width:64px;margin:24px 0}
.steps{counter-reset:s;list-style:none;padding:0;margin:0;display:grid;gap:0}.steps li{counter-increment:s;display:grid;grid-template-columns:56px 1fr;gap:12px;padding:20px 0;border-top:1px solid rgba(36,61,50,.2)}
.steps li::before{content:counter(s,decimal-leading-zero);font:500 28px 'Cormorant Garamond',serif;color:var(--brand)}
details.faq{border-top:1px solid rgba(36,61,50,.2);padding:18px 0}details.faq:last-of-type{border-bottom:1px solid rgba(36,61,50,.2)}
details.faq summary{cursor:pointer;font:600 16px 'Manrope';list-style:none;display:flex;justify-content:space-between;gap:16px;min-height:32px}details.faq summary::after{content:"+";font-size:22px;line-height:1}details.faq[open] summary::after{content:"–"}details.faq summary::-webkit-details-marker{display:none}
details.faq p{margin:12px 0 0}
table.tbl{width:100%;border-collapse:collapse;font-size:15px}.tbl th{font:600 11px 'Manrope';letter-spacing:.16em;text-transform:uppercase;text-align:left;padding:12px;border-bottom:2px solid var(--zwc-forest);color:var(--zwc-forest)}.tbl td{padding:14px 12px;border-bottom:1px solid rgba(36,61,50,.16)}
.tbl-wrap{overflow-x:auto}
.alert{border-left:4px solid var(--zwc-forest);background:var(--zwc-sand-light);padding:16px 20px;border-radius:2px;font-size:15px}.alert strong{display:block;margin-bottom:4px}
.alert--attention{border-left-color:var(--zwc-wood-deep)}.alert--success{border-left-color:var(--zwc-moss)}
.tag-example{display:inline-block;font:600 10px 'Manrope';letter-spacing:.2em;text-transform:uppercase;padding:4px 8px;background:var(--zwc-charcoal);color:var(--zwc-offwhite)}
.stepper{display:flex;gap:8px;list-style:none;padding:0;margin:0 0 24px;flex-wrap:wrap}.stepper li{font:600 11px 'Manrope';letter-spacing:.14em;text-transform:uppercase;padding:8px 12px;border:1px solid rgba(36,61,50,.3);border-radius:99px}.stepper li[aria-current]{background:var(--zwc-forest);color:var(--zwc-offwhite);border-color:var(--zwc-forest)}
.phone{width:340px;max-width:100%;border:10px solid var(--zwc-charcoal);border-radius:36px;background:#fff;overflow:hidden;margin:0 auto}.phone .scr{padding:24px 20px;min-height:560px}
.chat{background:#EFE9DC;padding:20px 14px;min-height:560px;display:flex;flex-direction:column;gap:10px}.bub{max-width:82%;padding:10px 14px;border-radius:12px;font-size:14.5px;line-height:1.45;background:#fff}.bub.me{align-self:flex-end;background:#DDE5D3}.bub small{display:block;opacity:.7;text-align:right;font-size:11px}
.chat-head{background:var(--zwc-forest);color:var(--zwc-offwhite);padding:14px;font:600 14px 'Manrope';display:flex;gap:10px;align-items:center}
.tile{aspect-ratio:1;display:flex;flex-direction:column;justify-content:flex-end;padding:18px;background:var(--zwc-forest);color:var(--zwc-offwhite);border-radius:2px}.tile b{font:500 26px 'Cormorant Garamond',serif}.tile span{font-size:12px;letter-spacing:.14em;text-transform:uppercase;color:var(--zwc-sand)}
.chat-head svg,.sym svg{width:100%;height:auto}
.spec{font-size:13px;color:#4A4F4A}
.swatch{height:72px;border-radius:2px;border:1px solid rgba(0,0,0,.08)}
"""
CSS+="@media(max-width:560px){.header .btn{display:none}}"
(O/"components.css").write_text(CSS)

def head(title,css="../components.css"):
    return f'<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex"><title>{title}</title><link rel="stylesheet" href="{css}"></head><body>'
NAV='<nav class="nav" aria-label="Principal"><a href="#" aria-current="page">O clube</a><a href="#">Experiências</a><a href="#">Natureza</a><a href="#">Founding Members</a></nav>'
def header(cta="Entrar na lista"):
    return f'<header class="header"><div class="wrap"><a href="#" aria-label="Zion Wellness Club · início">{logo("positivo","h",44)}</a>{NAV}<a class="btn btn--primary" href="#lista">{cta}</a></div></header>'
def footer():
    return f'<footer class="footer"><div class="wrap"><div class="grid grid-3"><div>{logo("negativo","h",44)}<p style="margin-top:16px">Reset. Recover. Live.</p></div><div><p class="eyebrow">Zion Wellness Club</p><p><a href="#">Sobre o projeto</a><br><a href="#">Privacidade</a><br><a href="#">Contato</a></p></div><div><p class="eyebrow">Zion Hotel Group International</p><p>Projeto em desenvolvimento · Florianópolis e região.</p></div></div><small>Zion Wellness Club é um projeto em desenvolvimento. Esta página reúne interesse e não representa empreendimento inaugurado. Não somos clínica médica e não prometemos tratamento, cura ou resultados de saúde. Imagens conceituais estão sinalizadas. Nome e marca sujeitos a verificação de propriedade intelectual.</small></div></footer>'
def fig(n,k="conceito",cap=None,arch=True):
    cap=cap or (CONC if k=="conceito" else "Foto real · Zion Bubble Glamping (referência de linguagem; não é o Wellness Club)")
    return f'<figure><div class="{"arch" if arch else ""}"><img src="{IMG(n,k)}" alt="" loading="lazy"></div><figcaption>{cap}</figcaption></figure>'
def page(path,title,body,css="../components.css"):
    (O/path).write_text(head(title,css)+f'<a href="#main" style="position:absolute;left:-999px">Pular para o conteúdo</a>'+body+"</body></html>")

# ---------- components.html ----------
sw="".join(f'<div><div class="swatch" style="background:{v}"></div><p class="spec"><b>{k}</b><br>{v}</p></div>' for k,v in b.WC.items())
comp=f'''{header()}<main id="main"><div class="wrap" style="padding-top:48px;padding-bottom:64px">
<p class="eyebrow">Zion Wellness Club · Digital Design System V1</p><h1>Componentes</h1><p>Sistema em HTML/CSS puro, mobile-first. Tokens em <code>03_COLOR_PALETTE/tokens.css</code>. Texto de corpo: Manrope 16/26. Contraste mínimo WCAG 2.1 AA: texto normal 4,5:1; moss sobre off white (4,40:1) apenas para texto grande ou ícones; wood só decorativo.</p>
<h2>Cores</h2><div class="grid grid-3" style="grid-template-columns:repeat(auto-fit,minmax(130px,1fr))">{sw}</div>
<h2 style="margin-top:56px">Tipografia</h2><p class="eyebrow">Eyebrow · Manrope 600 caixa alta</p><h1 style="font-size:56px">Menos ruído. Mais vida.</h1><h2>Título secundário</h2><h3>Título terciário</h3><p>Texto de corpo em Manrope, entrelinha confortável e largura de leitura limitada a 62 caracteres.</p><p class="quote">O luxo de ter tempo para você.</p>
<h2 style="margin-top:56px">Botões e links</h2><p><a class="btn btn--primary" href="#">Primário</a> <a class="btn btn--secondary" href="#">Secundário</a> <a class="btn btn--ghost" href="#">Terciário</a> <button class="btn btn--primary" disabled>Desabilitado</button></p><p><a href="#" class="link-arrow">Link editorial</a></p>
<div class="band--forest" style="padding:24px;margin-top:16px"><a class="btn btn--light" href="#">Botão em fundo escuro</a></div>
<h2 style="margin-top:56px">Formulário</h2><form style="max-width:520px" onsubmit="return false"><label class="field"><span>Nome</span><input type="text" placeholder="Seu nome" autocomplete="name"></label><label class="field"><span>Cidade</span><select><option>Florianópolis</option><option>São José</option><option>Palhoça</option><option>Outra</option></select><small>Texto de apoio com contraste AA.</small></label><label class="choice"><input type="checkbox"><span>Aceito receber comunicações sobre o projeto.</span></label><button class="btn btn--primary">Enviar</button></form>
<h2 style="margin-top:56px">Badge, alertas</h2><p><span class="badge badge--dev">Em desenvolvimento</span> <span class="tag-example">Exemplo</span></p><div class="grid grid-3"><div class="alert"><strong>Informação</strong>Projeto em desenvolvimento.</div><div class="alert alert--attention"><strong>Atenção</strong>Conteúdo sujeito a validação.</div><div class="alert alert--success"><strong>Recebido</strong>Seu interesse foi registrado.</div></div>
<h2 style="margin-top:56px">Cards e arco</h2><div class="grid grid-3"><div class="card"><h3>Reset</h3><p>Desconexão, relaxamento e renovação.</p></div><div class="card card--sand"><h3>Recovery</h3><p>Calor, frio e recuperação física.</p></div><div class="card card--forest"><h3>Duo</h3><p>Circuito para duas pessoas.</p></div></div>
<div style="max-width:320px;margin-top:24px">{fig("conceito-sauna-vidro")}</div>
<h2 style="margin-top:56px">Navegação em etapas, passos e FAQ</h2><ol class="stepper"><li>Experiência</li><li aria-current="step">Data</li><li>Pessoas</li><li>Confirmação</li></ol><ol class="steps"><li><div><h3>Sauna</h3><p>Panorâmica, madeira e vidro.</p></div></li><li><div><h3>Imersão gelada</h3><p>Refrigeração contínua.</p></div></li></ol>
<details class="faq"><summary>O clube já está aberto?</summary><p>Não. É um projeto em desenvolvimento e esta é uma pesquisa de interesse.</p></details><details class="faq"><summary>É uma clínica?</summary><p>Não. Somos um clube de bem-estar; não oferecemos tratamento médico.</p></details>
<h2 style="margin-top:56px">Tabela</h2><div class="tbl-wrap"><table class="tbl"><thead><tr><th>Experiência</th><th>Pessoas</th><th>Duração</th></tr></thead><tbody><tr><td>Exemplo A</td><td>1–2</td><td>[a definir]</td></tr><tr><td>Exemplo B</td><td>2</td><td>[a definir]</td></tr></tbody></table></div>
</div></main>{footer()}'''
(O/"components.html").write_text(head("Componentes · Zion Wellness Club","components.css").replace("</head>","")+'<a href="#main" style="position:absolute;left:-999px">Pular</a>'+comp.replace("../05_PHOTOGRAPHY","../05_PHOTOGRAPHY")+"</body></html>")

# ---------- templates ----------
def tp(name,title,body): page("templates/"+name,title,body,css="../components.css")
def figt(n,k="conceito",arch=True,cap=None): return fig(n,k,cap,arch).replace('src="../05','src="../../05')
def logot(*a,**k): return logo(*a,**k)
def hdr(): return header()
# website home
EXP=[("Reset","Desconexão, relaxamento e renovação."),("Recovery","Calor, frio e recuperação física."),("Longevity","Autocuidado recorrente e hábitos saudáveis."),("Duo","Circuito exclusivo para duas pessoas."),("Signature","Experiência premium com serviços complementares."),("Membership","Clube de membros com acesso recorrente.")]
cards="".join(f'<div class="card"><p class="eyebrow">Experiência</p><h3>Zion {n}</h3><p>{d}</p><a class="link-arrow" href="#">Saiba mais</a></div>' for n,d in EXP)
home=f'''{hdr()}<main id="main"><div class="wrap"><section class="hero"><div><span class="badge badge--dev">Projeto em desenvolvimento</span><h1 style="margin-top:20px">Seu corpo merece uma pausa.</h1><p style="font-size:18px">Um clube boutique de bem-estar integrado à natureza, com circuito térmico privativo para uma ou duas pessoas.</p><p><a class="btn btn--primary" href="#lista">Entrar na lista de interesse</a> <a class="btn btn--ghost" href="#clube">Conhecer o conceito</a></p></div>{figt("conceito-sauna-ducha-vapor")}</section></div>
<section class="band band--sand" id="clube"><div class="wrap"><p class="eyebrow">O clube</p><h2>Natural luxury wellness</h2><p class="quote" style="max-width:24ch">O luxo de ter tempo para você.</p><hr class="hairline"><p>Autocuidado, recuperação, relaxamento e natureza como rotina. Não somos academia, clínica ou spa romântico: somos um novo ritual para viver melhor.</p></div></section>
<section class="band"><div class="wrap"><p class="eyebrow">Circuito privativo</p><h2>Um ritual, cinco momentos</h2><ol class="steps"><li><div><h3>Sauna panorâmica</h3><p>Madeira e vidro, de frente para a mata.</p></div></li><li><div><h3>Imersão gelada</h3><p>Contraste térmico com refrigeração contínua.</p></div></li><li><div><h3>Hidromassagem</h3><p>Relaxamento em água quente.</p></div></li><li><div><h3>Descanso</h3><p>Silêncio, linho e luz indireta.</p></div></li><li><div><h3>Massagem</h3><p>Opcional, em área dedicada.</p></div></li></ol><p class="spec">Descrição conceitual do projeto; sujeita a validação técnica e de licenciamento.</p></div></section>
<section class="band band--forest"><div class="wrap"><p class="eyebrow">Família de experiências</p><h2>Seis jeitos de entrar no ritmo</h2><div class="grid grid-3">{cards.replace('class="card"','class="card card--sand"')}</div><p class="spec" style="color:#E7DDCB;margin-top:20px">Formatos, valores e benefícios ainda não definidos.</p></div></section>
<section class="band" id="lista"><div class="wrap"><div class="grid grid-2"><div><p class="eyebrow">Founding Members</p><h2>E se cuidar de você se tornasse o melhor momento da sua semana?</h2><p>Estamos medindo o interesse de Florianópolis e região. Deixe seu contato; não há compromisso nem cobrança.</p></div><div class="card"><form onsubmit="return false"><label class="field"><span>Nome</span><input autocomplete="name"></label><label class="field"><span>WhatsApp</span><input type="tel" autocomplete="tel"></label><button class="btn btn--primary">Quero ser avisado</button></form></div></div></div></section></main>{footer()}'''
tp("website-home.html","Zion Wellness Club · Home (template)",home)
# landing founding members
fm=f'''{header("Participar")}<main id="main"><div class="wrap"><section class="hero"><div><span class="badge badge--dev">Pesquisa de interesse · Projeto em desenvolvimento</span><p class="eyebrow" style="margin-top:24px">Zion Wellness Club — Founding Members</p><h1>E se cuidar de você se tornasse o melhor momento da sua semana?</h1><p style="font-size:18px">Sauna, gelo, hidromassagem, descanso e massagem em um circuito independente para uma ou duas pessoas. Ainda estamos desenvolvendo o projeto e queremos ouvir quem vive em Florianópolis e região.</p><a class="btn btn--primary" href="#lista">Entrar na lista de interesse</a></div>{figt("conceito-sauna-vidro")}</section></div>
<section class="band band--sand"><div class="wrap"><p class="eyebrow">O conceito</p><h2>Um circuito só seu</h2><ol class="steps"><li><div><h3>Sauna</h3><p>Calor em madeira e vidro, vista para a natureza.</p></div></li><li><div><h3>Gelo</h3><p>Imersão gelada para o contraste.</p></div></li><li><div><h3>Hidromassagem</h3><p>Água quente para desacelerar.</p></div></li><li><div><h3>Descanso</h3><p>Pausa silenciosa, sem pressa.</p></div></li><li><div><h3>Massagem</h3><p>Opcional, ao final do ritual.</p></div></li></ol></div></section>
<section class="band" id="lista"><div class="wrap"><div class="grid grid-2"><div><p class="eyebrow">Lista de interesse</p><h2>Conte o que faria sentido para você</h2><div class="alert"><strong>Transparência</strong>O clube ainda não foi inaugurado. Não há preço, reserva ou compra nesta etapa; o objetivo é entender o interesse.</div></div><form class="card" onsubmit="return false"><label class="field"><span>Nome</span><input autocomplete="name"></label><label class="field"><span>WhatsApp ou e-mail</span><input autocomplete="email"></label><label class="field"><span>Cidade</span><select><option>Florianópolis</option><option>São José</option><option>Palhoça</option><option>Biguaçu</option><option>Outra cidade</option></select></label><fieldset style="border:0;padding:0;margin:0 0 20px"><legend class="eyebrow">Tenho interesse em</legend><label class="choice"><input type="radio" name="i"><span>Experiências avulsas</span></label><label class="choice"><input type="radio" name="i"><span>Plano recorrente</span></label><label class="choice"><input type="radio" name="i"><span>Ainda não sei</span></label></fieldset><label class="choice"><input type="checkbox"><span>Autorizo o contato sobre o projeto, conforme a política de privacidade (LGPD).</span></label><button class="btn btn--primary">Entrar na lista</button></form></div></div></section>
<section class="band band--sand"><div class="wrap"><h2>Perguntas frequentes</h2><details class="faq"><summary>O clube já está aberto?</summary><p>Não. É um projeto em desenvolvimento.</p></details><details class="faq"><summary>Quanto custa?</summary><p>Valores e planos ainda não foram definidos.</p></details><details class="faq"><summary>É um tratamento de saúde?</summary><p>Não. É um clube de bem-estar, sem finalidade médica.</p></details><details class="faq"><summary>O que acontece com meus dados?</summary><p>Usamos apenas para informar sobre o projeto; você pode pedir a exclusão a qualquer momento.</p></details></div></section></main>{footer()}'''
tp("landing-founding-members.html","Founding Members · Pesquisa de interesse (template)",fm)
# meta form
def ph(inner): return f'<div class="phone"><div class="scr">{inner}</div></div>'
meta=f'''{head("Formulário instantâneo Meta (mock)","../components.css")}<main style="padding:32px 0"><div class="wrap"><p class="eyebrow">Mock visual · não publicado</p><h1 style="font-size:40px">Formulário instantâneo</h1><div class="grid grid-2" style="margin-top:24px">
{ph(f'<div style="margin-bottom:16px">{logo("positivo","h",36)}</div><span class="badge badge--dev">Pesquisa de interesse</span><h2 style="font-size:30px;margin-top:16px">Cuidar de você pode ser o melhor momento da semana.</h2><p style="font-size:14px">Projeto em desenvolvimento em Florianópolis. Conte seu interesse; sem compromisso.</p><label class="field"><span>Nome completo</span><input></label><label class="field"><span>WhatsApp</span><input></label><label class="field"><span>Interesse</span><select><option>Experiência avulsa</option><option>Plano recorrente</option><option>Ainda não sei</option></select></label><a class="btn btn--primary" style="width:100%" href="#">Enviar</a>')}
{ph(f'<div style="text-align:center;padding-top:60px"><div class="sym" style="width:72px;margin:0 auto 24px">{b.symbol_svg(ALT,"positivo")}</div><h2 style="font-size:30px">Recebemos o seu interesse.</h2><p style="font-size:14px;margin:0 auto 24px">Obrigado. Vamos avisar quando houver novidades sobre o projeto. Ainda não há reservas abertas.</p><a class="btn btn--secondary" href="#">Ver o conceito</a></div>')}
</div><p class="spec" style="margin-top:20px">Tela de conclusão: sem promessa de data de abertura, preço ou benefício.</p></div></main></body></html>'''
(O/"templates/formulario-meta-instantaneo.html").write_text(meta)
# whatsapp
MSG=[("Boas-vindas","Olá! Aqui é o Zion Wellness Club. Obrigado pelo interesse. Estamos desenvolvendo um clube de bem-estar integrado à natureza, em Florianópolis. Ainda não inauguramos; vamos te avisar das novidades. Posso te fazer duas perguntas rápidas sobre o que faria sentido para você?"),
("Confirmação de interesse","Tudo certo, {nome}! Seu interesse está registrado na lista Founding Members. Não há cobrança nem compromisso. Se quiser sair da lista, é só responder SAIR."),
("Pergunta de pesquisa","Para entender melhor: você pensa em ir sozinho(a) ou com mais uma pessoa? E com que frequência gostaria de cuidar de si, de forma avulsa ou recorrente?"),
("Atualização do projeto","Novidades do Zion Wellness Club: [conteúdo a aprovar]. Lembrando que seguimos em desenvolvimento e sem reservas abertas.")]
(O/"templates/whatsapp-mensagens.md").write_text("# WhatsApp · modelos de mensagem (rascunho para aprovação)\n\nStatus: **não enviar**. Modelos pendentes de aprovação de Bruno e de cadastro/aprovação de template no provedor oficial. Sem preço, sem data de abertura, sem promessa de saúde. Envio somente a quem deu consentimento.\n\n"+"\n\n".join(f"## {i+1}. {n}\n\n> {m}" for i,(n,m) in enumerate(MSG))+"\n\nVoz: acolhedora, clara, sem pressão. Sempre oferecer a opção de sair.\n")
bub="".join(f'<div class="bub{" me" if i%2 else ""}">{m.replace("{nome}","Ana (exemplo)")}<small>exemplo</small></div>' for i,(n,m) in enumerate([MSG[0],("","Pode ser!"),MSG[1]]))
(O/"templates/whatsapp-mockup.html").write_text(head("WhatsApp (mock)","../components.css")+f'<main style="padding:32px 0"><div class="wrap"><p class="eyebrow">Mock visual · modelos para aprovação</p><div class="phone"><div class="chat-head"><span class="sym" style="width:34px;display:block">{b.symbol_svg(ALT,"negativo")}</span>Zion Wellness Club</div><div class="chat">{bub}</div></div></div></main></body></html>')
# reservas
rs=f'''{header("Minha reserva")}<main id="main"><div class="wrap" style="padding:40px 20px 64px"><span class="tag-example">Exemplo · fluxo ilustrativo, sem reservas reais</span><h1 style="margin-top:16px;font-size:44px">Reservar um ritual</h1><ol class="stepper"><li>1 Experiência</li><li>2 Data</li><li>3 Pessoas</li><li aria-current="step">4 Confirmação</li></ol>
<div class="grid grid-2"><div class="card"><p class="eyebrow">1 · Experiência</p><label class="choice"><input type="radio" name="e" checked><span>Zion Reset (exemplo)</span></label><label class="choice"><input type="radio" name="e"><span>Zion Recovery (exemplo)</span></label><label class="choice"><input type="radio" name="e"><span>Zion Duo (exemplo)</span></label><p class="eyebrow" style="margin-top:20px">2 · Data e horário</p><label class="field"><span>Data</span><input type="date"></label><label class="field"><span>Horário</span><select><option>[horários a definir]</option></select></label><p class="eyebrow">3 · Pessoas</p><label class="choice"><input type="radio" name="p"><span>1 pessoa</span></label><label class="choice"><input type="radio" name="p" checked><span>2 pessoas</span></label></div>
<div class="card card--sand"><p class="eyebrow">4 · Confirmação</p><h3>Resumo (exemplo)</h3><div class="tbl-wrap"><table class="tbl"><tbody><tr><td>Experiência</td><td>Zion Reset</td></tr><tr><td>Data</td><td>[data de exemplo]</td></tr><tr><td>Pessoas</td><td>2</td></tr><tr><td>Valor</td><td>[a definir]</td></tr></tbody></table></div><div class="alert alert--attention" style="margin:20px 0"><strong>Antes de usar</strong>Regras de segurança, saúde e cancelamento ainda serão definidas e validadas.</div><a class="btn btn--primary" href="#">Confirmar reserva</a></div></div></div></main>{footer()}'''
tp("sistema-de-reservas.html","Sistema de reservas (mock)",rs)
# membros
mb=f'''{header("Sair")}<main id="main"><div class="wrap" style="padding:40px 20px 64px"><span class="tag-example">Exemplo · área de membros ilustrativa</span><p class="eyebrow" style="margin-top:20px">Olá, Ana (exemplo)</p><h1 style="font-size:48px">Seu ritmo desta semana</h1>
<div class="grid grid-3" style="margin:24px 0"><div class="tile"><span>Próximo ritual</span><b>[data]</b></div><div class="tile" style="background:var(--zwc-moss)"><span style="color:#fff">Sequência</span><b>[x] semanas</b></div><div class="tile" style="background:var(--zwc-sand);color:var(--zwc-forest)"><span style="color:var(--zwc-forest)">Convidados</span><b>[x]</b></div></div>
<div class="grid grid-2"><div class="card"><h3>Rituais em destaque</h3><ol class="steps"><li><div><h3>Reset</h3><p>Desacelerar ao fim do dia.</p></div></li><li><div><h3>Recovery</h3><p>Contraste térmico e descanso.</p></div></li></ol></div><div class="card"><h3>Agenda</h3><div class="tbl-wrap"><table class="tbl"><thead><tr><th>Data</th><th>Ritual</th><th>Status</th></tr></thead><tbody><tr><td>[exemplo]</td><td>Reset</td><td>Confirmado</td></tr><tr><td>[exemplo]</td><td>Recovery</td><td>Em aberto</td></tr></tbody></table></div><p class="spec">Planos, benefícios e preços da assinatura: a definir e validar.</p></div></div></div></main>{footer()}'''
tp("area-de-membros.html","Área de membros (mock)",mb)
# email
F="font-family:Manrope,'Helvetica Neue',Arial,sans-serif;"; G="font-family:'Cormorant Garamond',Georgia,'Times New Roman',serif;"
logo_png="../../02_LOGOTYPES/C_portal/png/zwc_C_horizontal_positivo.png"
email=f'''<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Zion Wellness Club · Newsletter (template)</title></head><body style="margin:0;padding:0;background:#E7DDCB">
<table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="background:#E7DDCB"><tr><td align="center" style="padding:24px 12px">
<table role="presentation" width="600" cellpadding="0" cellspacing="0" style="width:100%;max-width:600px;background:#F8F5EE">
<tr><td style="padding:32px 40px 16px"><img src="{logo_png}" alt="Zion Wellness Club" width="200" style="display:block;border:0;height:auto"></td></tr>
<tr><td style="padding:24px 40px 8px;{F}font-size:11px;letter-spacing:3px;text-transform:uppercase;color:#4E5E44;font-weight:600">Founding Members · atualização do projeto</td></tr>
<tr><td style="padding:0 40px;{G}font-size:40px;line-height:44px;color:#243D32;font-weight:500">Menos ruído.<br>Mais vida.</td></tr>
<tr><td style="padding:20px 40px;{F}font-size:16px;line-height:26px;color:#262B27">Olá, [nome],<br><br>[Texto da atualização a aprovar.] Seguimos desenvolvendo o Zion Wellness Club, um clube boutique de bem-estar integrado à natureza. O projeto ainda não foi inaugurado.</td></tr>
<tr><td style="padding:8px 40px 24px"><table role="presentation" cellpadding="0" cellspacing="0"><tr><td bgcolor="#243D32" style="border-radius:2px"><a href="#" style="display:inline-block;padding:16px 28px;{F}font-size:13px;letter-spacing:2px;text-transform:uppercase;font-weight:600;color:#F8F5EE;text-decoration:none">Responder à pesquisa</a></td></tr></table></td></tr>
<tr><td style="padding:0 40px 24px"><table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="background:#E7DDCB"><tr><td style="padding:20px;{G}font-style:italic;font-size:24px;line-height:30px;color:#243D32">O luxo de ter tempo para você.</td></tr></table></td></tr>
<tr><td bgcolor="#243D32" style="padding:28px 40px;{F}font-size:12px;line-height:19px;color:#E7DDCB">Zion Wellness Club · Reset. Recover. Live.<br>Projeto em desenvolvimento. Não somos clínica médica; sem promessa de tratamento ou resultado. <a href="#" style="color:#F8F5EE">Cancelar inscrição</a> · <a href="#" style="color:#F8F5EE">Privacidade</a></td></tr>
</table></td></tr></table></body></html>'''
(O/"templates/email-newsletter.html").write_text(email)
print("web ok")
