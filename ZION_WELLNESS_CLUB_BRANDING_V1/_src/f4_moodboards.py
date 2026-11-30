import sys,pathlib,json,subprocess;sys.path.insert(0,str(pathlib.Path(__file__).parent))
import brand as b, theme as t
from PIL import Image,ImageEnhance
P=b.ROOT/"05_PHOTOGRAPHY";H=P/"_html";H.mkdir(exist_ok=True)
R,C="assets/real/","assets/conceito/"
boards={
 "moodboard_1_reset":("Reset","Desconexão, silêncio, tempo para você.",
   [(C+"conceito-sauna-vista-mata.jpg",0),(R+"store-dentro.jpg",1),(C+"futuro-ofuro.jpg",0),(R+"store-ceu.jpg",1),(C+"conceito-passarela-noite.jpg",0),(R+"op12.jpg",1)],
   ["forest","sand","offwhite","moss"]),
 "moodboard_2_recovery":("Recovery · calor e gelo","Calor, imersão, recuperação do corpo — sem promessas médicas.",
   [(C+"conceito-sauna-vidro.jpg",0),(C+"conceito-sauna-ducha-vapor.jpg",0),(C+"futuro-sauna.jpg",0),(R+"op11.jpg",1),(C+"futuro-massagem.jpg",0),(R+"store-hero.jpg",1)],
   ["forest","wood","sand","charcoal"]),
 "moodboard_3_natureza_arquitetura":("Natureza & arquitetura","Arquitetura integrada à vegetação, madeira, vidro e luz indireta.",
   [(C+"conceito-aerea-complexo.jpg",0),(R+"op08.jpg",1),(R+"op09.jpg",1),(C+"conceito-massagem-mata.jpg",0),(R+"store-deck.jpg",1),(R+"store-noturna.jpg",1)],
   ["forest","moss","wood","offwhite"])}
for k,(ti,sub,ph,chips) in boards.items():
    cells="".join(f'<figure class="f{i}"><img src="../{p}"><figcaption>{"Real · Zion Bubble Glamping" if r else "Conceitual · projeto em desenvolvimento"}</figcaption></figure>' for i,(p,r) in enumerate(ph))
    chp="".join(f'<div class="chip" style="background:{b.WC[c]};color:{"#F8F5EE" if b.lum(b.WC[c])<.3 else "#262B27"}"><b>{c.title()}</b>{b.WC[c]}</div>' for c in chips)
    html=f'''<!doctype html><meta charset=utf-8><style>{t.font_face("../../04_TYPOGRAPHY/fonts")}
body{{margin:0;width:2400px;height:1600px;background:#F8F5EE;font-family:Manrope;color:#262B27;display:grid;grid-template-columns:1700px 700px}}
.g{{display:grid;grid-template-columns:repeat(4,1fr);grid-template-rows:minmax(0,1fr) minmax(0,1fr);gap:16px;padding:48px 0 48px 48px;height:1600px;box-sizing:border-box}}
figure{{margin:0;position:relative;overflow:hidden;background:#243D32}}figure img{{width:100%;height:100%;object-fit:cover;display:block;filter:saturate(.9)}}
figcaption{{position:absolute;left:0;bottom:0;right:0;padding:8px 12px;font:600 14px Manrope;letter-spacing:.1em;text-transform:uppercase;background:#243D32;color:#E7DDCB}}
.f0{{grid-row:1/3;grid-column:1}}.f1{{grid-row:1;grid-column:2}}.f2{{grid-row:1;grid-column:3}}.f3{{grid-row:1/3;grid-column:4}}.f4{{grid-row:2;grid-column:2}}.f5{{grid-row:2;grid-column:3}}
.s{{padding:64px 56px;display:flex;flex-direction:column}}.e{{font:600 16px Manrope;letter-spacing:.3em;color:#B79A70;text-transform:uppercase}}
h1{{font:500 112px/1 'Cormorant Garamond';margin:24px 0 20px;color:#243D32}}p{{font:italic 400 36px/1.3 'Cormorant Garamond';margin:0}}
.chips{{margin-top:auto;display:grid;grid-template-columns:1fr 1fr;gap:12px}}.chip{{height:150px;border:1px solid rgba(38,43,39,.18);padding:16px;font:500 17px Manrope;display:flex;flex-direction:column;justify-content:flex-end}}.chip b{{font-weight:600}}
small{{margin-top:24px;font:500 14px/1.5 Manrope;color:#68775B}}</style>
<div class=g>{cells}</div><div class=s><div class=e>Zion Wellness Club · Moodboard</div><h1>{ti}</h1><p>{sub}</p><div class=chips>{chp}</div>
<small>Proposta de direção visual. Fotos REAIS são da operação Zion Bubble Glamping, não do Wellness Club. Imagens CONCEITUAIS são do projeto em desenvolvimento.</small></div>'''
    (H/f"{k}.html").write_text(html)
jobs=[{"html":str(H/f"{k}.html"),"out":str(P/f"{k}.png"),"w":2400,"h":1600} for k in boards]
# color grade
def grade(im):
    import numpy as np
    a=np.asarray(im).astype(float)/255
    lum=a.mean(2,keepdims=True)
    # sombras → forest, altas luzes → sand (suave), dessatura 12%, quente leve
    sh=np.array([0x24,0x3D,0x32])/255;hi=np.array([0xE7,0xDD,0xCB])/255
    a=a+(1-lum)**3*0.10*(sh-a)*2+lum**3*0.08*(hi-a)*1.5
    a=a*np.array([1.02,1.0,0.97])
    g=a.mean(2,keepdims=True);a=g+(a-g)*0.80
    return Image.fromarray((np.clip(a,0,1)*255).astype('uint8'))
imgs=["op08","store-hero"]
W=1200;tiles=[]
for n in imgs:
    o=Image.open(P/f"assets/real/{n}.jpg").convert("RGB");o.thumbnail((W,800));tiles+= [o,grade(o)]
sheet=Image.new("RGB",(W*2//1+0,0))
h=max(i.height for i in tiles)
S=Image.new("RGB",(2*W+30,2*h+30+90),"#F8F5EE")
from PIL import ImageDraw,ImageFont
d=ImageDraw.Draw(S);f=ImageFont.load_default(size=28)
for i,tl in enumerate(tiles):
    x=(i%2)*(W+30);y=(i//2)*(h+15)+45;S.paste(tl,(x,y));d.text((x,y-38),"ANTES (original)" if i%2==0 else "DEPOIS (ajuste leve de referencia)",fill="#243D32",font=f)
S.save(P/"colorgrade_antes_depois.png")
json.dump(jobs,open("/tmp/f4jobs.json","w"))
