"""F1 · 19 mockups vetoriais/ilustrativos (não fotorrealistas). Troque ALT por 'A' ou 'B' para testar outra alternativa de logotipo."""
import sys,pathlib,re,json,subprocess
sys.path.insert(0,str(pathlib.Path(__file__).parent))
import brand as b, theme
ALT="A"
OUT=b.ROOT/"07_BRAND_APPLICATIONS"; SRC=OUT/"fonte"; SRC.mkdir(exist_ok=True)
F,M,S,W,O,C=[b.WC[k] for k in("forest","moss","sand","wood","offwhite","charcoal")]
SL,WD,FD,GL=b.EXTRA["sand_light"],b.EXTRA["wood_deep"],b.EXTRA["forest_deep"],b.EXTRA["glacier"]
def _fit(s): return re.sub(r'width="[\d.]+" height="[\d.]+"','style="width:100%;height:auto;display:block;overflow:visible"',s,1)
def L(sc="positivo",o="h",slogan=False,w=300,style=""):
    return f'<div style="width:{w}px;{style}">{_fit(b.logo_svg(ALT,sc,o,slogan))}</div>'
def SY(sc="positivo",w=80,style=""):
    return f'<div style="width:{w}px;{style}">{_fit(b.symbol_svg(ALT,sc))}</div>'
WOOD=f"background:repeating-linear-gradient(90deg,{W} 0 38px,#AE9064 38px 40px,{W} 40px 91px,#BFA37A 91px 93px),{W};"
WOODD=f"background:repeating-linear-gradient(90deg,{WD} 0 44px,#7F6744 44px 46px,{WD} 46px 97px,#977C55 97px 99px),{WD};"
LINEN=f"background:repeating-linear-gradient(0deg,rgba(0,0,0,.025) 0 1px,transparent 1px 4px),repeating-linear-gradient(90deg,rgba(0,0,0,.025) 0 1px,transparent 1px 4px),{O};"
SH="box-shadow:0 30px 50px -20px rgba(38,43,39,.35),0 6px 14px rgba(38,43,39,.12);"
CSS=f"""*{{box-sizing:border-box}}body{{margin:0;width:1600px;height:1200px;position:relative;overflow:hidden;font-family:'Manrope',sans-serif;color:{C};
background:radial-gradient(ellipse at 50% 38%,{SL} 0,{S} 100%)}}
.cap{{position:absolute;left:48px;bottom:34px;font-size:15px;letter-spacing:.14em;text-transform:uppercase;color:{FD};font-weight:600;z-index:9;text-shadow:0 0 6px rgba(248,245,238,.7)}}
.cap2{{position:absolute;right:48px;bottom:34px;font-size:14px;letter-spacing:.08em;color:{FD};z-index:9;text-shadow:0 0 6px rgba(248,245,238,.7)}}
.abs{{position:absolute}}.serif{{font-family:'Cormorant Garamond',serif}}.c{{display:flex;align-items:center;justify-content:center}}
.eyebrow{{font-size:13px;letter-spacing:.3em;text-transform:uppercase;font-weight:600}}
.tag{{position:absolute;top:36px;left:48px;font-size:14px;letter-spacing:.12em;text-transform:uppercase;font-weight:600;color:{FD};border:1px solid {FD};padding:8px 14px;border-radius:2px;background:rgba(248,245,238,.85);z-index:9}}
"""
def leaf(x,y,r,rot,col): return f'<ellipse cx="{x}" cy="{y}" rx="{r*0.28}" ry="{r}" transform="rotate({rot} {x} {y})" fill="{col}"/>'
def palm(x,y,s,col):
    return f'<rect x="{x-3*s}" y="{y-s*40}" width="{6*s}" height="{s*40+30}" fill="{FD}" opacity=".6"/>'+"".join(leaf(x+(i-3)*4*s, y-s*85, s*60, (i-3)*24, col) for i in range(7))
def bush(x,y,s,cols):
    return "".join(f'<circle cx="{x+dx*s}" cy="{y-dy*s}" r="{r*s}" fill="{cols[i%len(cols)]}"/>' for i,(dx,dy,r) in enumerate([(-40,10,45),(0,30,55),(45,10,48),(-15,-5,40),(25,-5,38)]))

def page(n,name,title,body,note="Mockup ilustrativo vetorial · exemplo, não é foto"):
    h=f"<!doctype html><meta charset=utf-8><style>{theme.font_face('../../04_TYPOGRAPHY/fonts')}{CSS}</style><body>{body}<div class=cap>{n:02d} · {title}</div><div class=cap2>{note}</div></body>"
    (SRC/f"{n:02d}-{name}.html").write_text(h); return f"{n:02d}-{name}"
P=[]
# 01 fachada
tree=lambda x,y,s:palm(x,y,s,M)+""
P.append(page(1,"fachada","Fachada","""<div class=tag>Conceito — projeto em desenvolvimento</div>"""+f"""
<svg class=abs width=1600 height=1200 viewBox="0 0 1600 1200">
<rect y="880" width="1600" height="320" fill="{M}" opacity=".35"/>
<g opacity=".9">{palm(180,880,2.6,M)}{palm(330,880,1.8,b.EXTRA['moss_light'])}{palm(1420,880,2.8,M)}{palm(1280,880,1.7,b.EXTRA['moss_light'])}</g>
<rect x="330" y="760" width="940" height="40" fill="{WD}"/>
<rect x="360" y="400" width="880" height="360" fill="{F}"/>
<rect x="320" y="370" width="960" height="40" fill="{FD}"/>
<rect x="400" y="450" width="330" height="250" fill="{GL}" opacity=".45" stroke="{O}" stroke-width="5"/>
<line x1="565" y1="450" x2="565" y2="700" stroke="{O}" stroke-width="4"/><line x1="400" y1="575" x2="730" y2="575" stroke="{O}" stroke-width="3" opacity=".6"/>
<rect x="870" y="450" width="330" height="250" fill="{GL}" opacity=".45" stroke="{O}" stroke-width="5"/>
<line x1="1035" y1="450" x2="1035" y2="700" stroke="{O}" stroke-width="4"/>
<path d="M760 760 L760 560 A40 40 0 0 1 840 560 L840 760Z" fill="{S}"/><path d="M780 760 L780 565 A20 20 0 0 1 820 565 L820 760Z" fill="{WD}"/>
<rect x="360" y="400" width="880" height="14" fill="{W}"/>
<rect x="540" y="800" width="520" height="14" fill="{WD}" opacity=".5"/>
<g opacity=".95">{bush(300,800,1.2,[M,FD])}{bush(1300,800,1.3,[M,FD])}{bush(700,820,.8,[M,b.EXTRA['moss_light']])}{bush(950,820,.8,[M,b.EXTRA['moss_light']])}</g>
</svg><div class=abs style="left:610px;top:260px">{L('positivo','h',False,380)}</div>""","Elevação esquemática · volumes, materiais e logotipo são ilustrativos"))
# 02 placa entrada
P.append(page(2,"placa-de-entrada","Placa de entrada","""<div class=tag>Conceito — projeto em desenvolvimento</div>"""+f"""
<svg class=abs width=1600 height=1200><rect y="900" width="1600" height="300" fill="{M}" opacity=".4"/>{palm(160,900,2.8,M)}{palm(1450,900,2.4,M)}{palm(1320,900,1.4,b.EXTRA['moss_light'])}</svg>
<div class=abs style="left:340px;top:620px;width:30px;height:330px;{WOODD}"></div><div class=abs style="left:1230px;top:620px;width:30px;height:330px;{WOODD}"></div>
<div class="abs c" style="left:260px;top:300px;width:1080px;height:420px;border-radius:6px;{WOOD}{SH}">
<div style="position:absolute;inset:18px;border:2px solid rgba(36,61,50,.25);border-radius:3px"></div>
<div style="text-shadow:0 1px 0 rgba(255,255,255,.25)">{L('positivo','h',False,640,'filter:drop-shadow(0 1px 0 rgba(255,255,255,.3))')}</div></div>
<svg class=abs width=1600 height=1200><g>{bush(300,920,1.4,[M,FD])}{bush(1280,920,1.4,[M,FD])}</g></svg>""","Placa em madeira com logotipo gravado · ilustrativo"))
# 03 recepcao
P.append(page(3,"recepcao","Recepção","""<div class=tag>Conceito — projeto em desenvolvimento</div>"""+f"""
<div class=abs style="left:0;top:0;width:1600px;height:820px;background:{S}"></div>
<div class=abs style="left:0;top:820px;width:1600px;height:380px;background:{WD};opacity:.9"></div>
<div class=abs style="left:230px;top:120px;width:1140px;height:640px;{WOOD}{SH}"></div>
<div class="abs c" style="left:560px;top:220px">{L('positivo','h',False,480,'filter:drop-shadow(0 1px 0 rgba(255,255,255,.3))')}</div>
<div class=abs style="left:300px;top:130px;width:6px;height:90px;background:{FD}"></div><div class=abs style="left:1294px;top:130px;width:6px;height:90px;background:{FD}"></div>
<div class="abs" style="left:240px;top:420px;width:200px;height:12px;background:{FD}"></div><div class=abs style="left:1160px;top:420px;width:200px;height:12px;background:{FD}"></div>
<div class=abs style="left:260px;top:360px;width:160px;height:56px;background:{O};border-radius:4px"></div><div class=abs style="left:270px;top:318px;width:140px;height:42px;background:{S};border-radius:4px"></div>
<div class=abs style="left:1180px;top:360px;width:160px;height:56px;background:{O};border-radius:4px"></div><div class=abs style="left:1190px;top:318px;width:140px;height:42px;background:{S};border-radius:4px"></div>
<svg class=abs width=1600 height=1200><g>{palm(210,900,1.8,M)}{palm(1410,900,1.9,M)}</g>
<circle cx="520" cy="80" r="0" /><line x1="520" y1="0" x2="520" y2="190" stroke="{FD}" stroke-width="3"/><ellipse cx="520" cy="205" rx="48" ry="30" fill="{O}"/><line x1="1080" y1="0" x2="1080" y2="190" stroke="{FD}" stroke-width="3"/><ellipse cx="1080" cy="205" rx="48" ry="30" fill="{O}"/></svg>
<div class=abs style="left:350px;top:640px;width:900px;height:260px;background:{F};{SH}border-radius:4px 4px 0 0"></div>
<div class=abs style="left:330px;top:620px;width:940px;height:34px;background:{S};{SH}border-radius:4px"></div>
<div class="abs c" style="left:700px;top:700px">{SY('negativo',70)}</div>
<div class=abs style="left:880px;top:560px;width:150px;height:62px;background:{O};border-radius:6px;{SH}"></div>
<div class="abs serif" style="left:905px;top:575px;font-size:26px;color:{F}">Bem-vindo</div>""","Cena esquemática de recepção · mobiliário e acabamentos ilustrativos"))
# 04 roupao
def robe(sc):
    return f"""<svg class=abs width=1600 height=1200 viewBox="0 0 1600 1200">
<defs><filter id=sh><feDropShadow dx="0" dy="26" stdDeviation="22" flood-color="#262B27" flood-opacity=".28"/></filter></defs>
<g filter="url(#sh)"><path d="M470 330 L640 270 L800 360 L960 270 L1130 330 L1230 720 L1100 750 L1070 560 L1090 1050 L510 1050 L530 560 L500 750 L370 720 Z" fill="{O}" stroke="#E2DCCB" stroke-width="3"/>
<path d="M640 270 L800 620 L960 270 L1010 290 L800 700 L590 290Z" fill="{SL}" stroke="#DCD3BE" stroke-width="3"/>
<rect x="515" y="700" width="570" height="46" fill="{S}"/><path d="M780 700 Q760 800 770 920 L830 920 Q830 800 820 700Z" fill="{S}"/>
<path d="M470 330 L640 270 L590 290 L420 360Z" fill="#E9E2D0"/></g></svg>"""
P.append(page(4,"roupao","Roupão","<div class=abs style='left:0;top:0;width:1600px;height:1200px;'></div>"+robe("")+f"<div class=abs style='left:880px;top:520px'>{SY('positivo',70)}</div><div class='abs eyebrow' style='left:850px;top:610px;color:{F};font-size:11px'>Zion Wellness Club</div>","Linho/algodão off white · bordado tom sobre tom no peito"))
# 05 toalhas
def tow(y,c,bandc,w=700,h=96,x=450):
    return f"""<div class=abs style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;background:{c};border-radius:6px;box-shadow:0 10px 16px -8px rgba(38,43,39,.35);overflow:hidden;
background-image:repeating-linear-gradient(90deg,rgba(0,0,0,.03) 0 2px,transparent 2px 6px)"><div style="position:absolute;left:0;right:0;bottom:14px;height:12px;background:{bandc}"></div></div>"""
P.append(page(5,"toalhas","Toalhas","".join([tow(760,O,W,720,100,440),tow(660,S,F,700,100,450),tow(560,O,M,720,100,440),tow(460,SL,W,700,100,450)])+
 f"<div class=abs style='left:1150px;top:480px;width:230px;height:260px;background:{F};border-radius:8px;{SH}transform:rotate(4deg)'></div>"+
 f"<div class='abs c' style='left:1150px;top:480px;width:230px;height:260px;transform:rotate(4deg)'>{SY('negativo',80)}</div>"+
 f"<div class='abs c' style='left:440px;top:560px;width:720px;height:100px'>{SY('positivo',46)}</div>"+f"<div class=abs style='left:440px;top:300px;width:720px;height:150px;background:{O};border-radius:8px 8px 0 0;{SH}'></div><div class='abs c' style='left:440px;top:300px;width:720px;height:150px'>{L('positivo','h',False,360)}</div>","Toalhas em tons naturais · faixa tecida e logotipo bordado"))
# 06 uniformes
P.append(page(6,"uniformes","Uniformes","".join([f"""
<svg class=abs width=1600 height=1200><defs><filter id=sh><feDropShadow dx="0" dy="22" stdDeviation="18" flood-color="#262B27" flood-opacity=".28"/></filter></defs>
<g filter="url(#sh)"><path d="M330 330 L470 270 Q520 330 580 270 L720 330 L810 520 L710 560 L670 470 L690 900 L360 900 L380 470 L340 560 L240 520Z" fill="{F}"/>
<path d="M470 270 Q520 340 580 270 L560 310 L520 360 L490 310Z" fill="{FD}"/><line x1="525" y1="360" x2="525" y2="470" stroke="{FD}" stroke-width="4"/>
<path d="M960 300 L1080 300 L1120 360 L1200 400 L1260 900 L780 900 L840 400 L920 360Z" fill="{S}"/>
<path d="M990 300 Q1020 240 1050 300 L1050 300 L1040 420 L1000 420Z" fill="none"/>
<path d="M960 300 Q1020 280 1080 300 L1090 340 Q1020 370 950 340Z" fill="{SL}"/>
<path d="M960 300 L930 130 M1080 300 L1110 130" stroke="{FD}" stroke-width="10" fill="none"/>
<rect x="940" y="640" width="160" height="110" rx="8" fill="{SL}" stroke="#D6CCB5" stroke-width="3"/></g></svg>
<div class=abs style="left:570px;top:430px;width:80px">{SY('negativo',60)}</div>
<div class=abs style="left:960px;top:560px">{SY('positivo',60)}</div>
<div class='abs eyebrow' style="left:430px;top:960px;color:{M}">Camisa polo · exemplo</div><div class='abs eyebrow' style="left:915px;top:960px;color:{M}">Avental · exemplo</div>"""]),"Peças em verde e areia · logotipo bordado discreto"))
# 07 garrafas
def bottle(x,col,sc,cap):
    return f"""<div class=abs style="left:{x}px;top:200px;width:130px;height:60px;background:{cap};border-radius:12px 12px 0 0"></div>
<div class=abs style="left:{x-10}px;top:250px;width:150px;height:760px;background:linear-gradient(90deg,rgba(255,255,255,.18),transparent 30%,rgba(0,0,0,.15)),{col};border-radius:30px 30px 40px 40px;{SH}"></div>
<div class='abs c' style="left:{x-10}px;top:520px;width:150px">{SY(sc,64)}</div>
<div class='abs serif' style="left:{x-10}px;top:620px;width:150px;text-align:center;font-size:20px;letter-spacing:.2em;color:{O if col==F else F}">ZION</div>"""
P.append(page(7,"garrafas","Garrafas de água","".join([bottle(380,F,'negativo',W),bottle(660,S,'positivo',F),bottle(940,O,'positivo',M)])+f"<div class=abs style='left:1130px;top:720px;width:200px;height:290px;'></div>","Garrafas reutilizáveis · acabamento fosco, logotipo em baixo-relevo/serigrafia"))
# 08 copos
P.append(page(8,"copos","Copos","".join([f"""
<div class=abs style="left:340px;top:560px;width:310px;height:300px;background:{O};border-radius:20px 20px 150px 150px;{SH}"></div>
<div class=abs style="left:630px;top:610px;width:90px;height:140px;border:26px solid {O};border-left:none;border-radius:0 80px 80px 0"></div>
<div class='abs c' style="left:340px;top:600px;width:310px">{SY('positivo',90)}</div>
<div class=abs style="left:290px;top:850px;width:410px;height:34px;background:{S};border-radius:50%;box-shadow:0 12px 14px -8px rgba(0,0,0,.3)"></div>
<div class=abs style="left:780px;top:480px;width:240px;height:400px;background:linear-gradient(90deg,rgba(255,255,255,.55),rgba(255,255,255,.15) 40%,rgba(180,200,200,.35));border:3px solid rgba(255,255,255,.7);border-radius:8px 8px 30px 30px;{SH}"></div>
<div class=abs style="left:786px;top:620px;width:228px;height:254px;background:{GL};opacity:.35;border-radius:0 0 26px 26px"></div>
<div class='abs c' style="left:780px;top:530px;width:240px">{SY('positivo',62,'opacity:.8')}</div>
<div class=abs style="left:1110px;top:470px;width:220px;height:410px;background:{S};clip-path:polygon(0 0,100% 0,88% 100%,12% 100%);{SH}"></div>
<div class='abs c' style="left:1110px;top:560px;width:220px">{L('positivo','v',False,100)}</div>"""]),"Cerâmica, vidro e copo de papel compostável (exemplo) · logotipo em uma cor"))
# 09 embalagens
P.append(page(9,"embalagens","Embalagens","""
"""+f"""<div class=abs style="left:300px;top:520px;width:620px;height:360px;background:{F};border-radius:6px;{SH}"></div>
<div class=abs style="left:280px;top:450px;width:660px;height:90px;background:{FD};border-radius:6px;{SH}"></div>
<div class="abs c" style="left:300px;top:560px;width:620px">{L('negativo','v',False,230)}</div>
<div class=abs style="left:1000px;top:420px;width:340px;height:480px;background:{S};clip-path:polygon(4% 8%,96% 8%,100% 100%,0 100%);{SH}"></div>
<div class=abs style="left:1000px;top:380px;width:340px;height:90px;background:{SL};clip-path:polygon(4% 0,96% 0,96% 100%,4% 100%);border-bottom:3px solid {WD}"></div>
<div class=abs style="left:1110px;top:350px;width:120px;height:90px;border:8px solid {WD};border-radius:50% 50% 0 0;border-bottom:none"></div>
<div class='abs c' style="left:1000px;top:580px;width:340px">{SY('positivo',100)}</div>
<div class=abs style="left:1060px;top:760px;width:220px;height:60px;background:{O};border-radius:30px;{SH}" ></div>
<div class='abs c eyebrow' style="left:1060px;top:760px;width:220px;height:60px;font-size:11px;color:{F}">Zion Wellness Club</div>""","Caixa rígida e sacola de papel · ilustrativo"))
# 10 chinelos
def slipper(x,y,rot):
    return f"""<div class=abs style="left:{x}px;top:{y}px;width:260px;height:640px;transform:rotate({rot}deg)">
<div style="position:absolute;inset:0;border-radius:130px 130px 110px 110px;background:{S};{SH}"></div>
<div style="position:absolute;left:12px;right:12px;top:12px;bottom:12px;border-radius:120px 120px 100px 100px;background:{SL}"></div>
<div style="position:absolute;left:0;right:0;top:120px;height:230px;background:{O};border-radius:120px 120px 24px 24px;box-shadow:inset 0 -8px 14px rgba(0,0,0,.08)"></div>
<div class=c style="position:absolute;left:0;right:0;top:395px">{SY('positivo',50,'opacity:.65')}</div></div>"""
P.append(page(10,"chinelos","Chinelos","".join([slipper(450,250,-8),slipper(790,270,6)])+f"<div class='abs eyebrow' style='left:1150px;top:560px;color:{M}'>Sola em borracha natural<br>Frente em algodão felpudo</div>","Par de chinelos descartáveis/reutilizáveis (exemplo) · logotipo na palmilha"))
# 11 bolsas
P.append(page(11,"bolsas","Bolsas","".join([f"""
<div class=abs style="left:300px;top:150px;width:300px;height:330px;border:22px solid {M};border-bottom:none;border-radius:150px 150px 0 0"></div>
<div class=abs style="left:260px;top:430px;width:380px;height:560px;{LINEN}background-color:{O};border-radius:6px;{SH}border-top:20px solid {S}"></div>
<div class='abs c' style="left:260px;top:560px;width:380px">{L('positivo','v',False,200)}</div>
<div class=abs style="left:760px;top:420px;width:620px;height:300px;background:{F};border-radius:140px;{SH}"></div>
<div class=abs style="left:910px;top:360px;width:320px;height:90px;border:18px solid {FD};border-bottom:none;border-radius:90px 90px 0 0"></div>
<div class=abs style="left:782px;top:560px;width:576px;height:8px;background:{FD};opacity:.7"></div>
<div class='abs c' style="left:760px;top:440px;width:620px">{SY('negativo',80)}</div>
<div class=abs style="left:830px;top:800px;width:360px;height:200px;background:{S};border-radius:22px;{SH}"></div>
<div class='abs c' style="left:830px;top:800px;width:360px;height:200px">{L('positivo','h',False,210)}</div>"""]),"Tote em algodão cru, bolsa esportiva e nécessaire · ilustrativo"))
# 12 cartao membro
card=lambda x,y,w,h,bg,inner,rot=0:f'<div class=abs style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;background:{bg};border-radius:26px;{SH}transform:rotate({rot}deg);overflow:hidden">{inner}</div>'
P.append(page(12,"cartao-de-membro","Cartão de membro","".join([
 card(250,260,640,400,F,f"<div style='position:absolute;left:44px;top:44px'>{SY('negativo',74)}</div><div class='serif' style='position:absolute;left:44px;bottom:90px;color:{O};font-size:44px'>Membro</div><div class=eyebrow style='position:absolute;left:44px;bottom:48px;color:{S};font-size:12px'>Nº 0000 0000 · exemplo</div><div style='position:absolute;right:-40px;bottom:-60px;width:260px;height:260px;border:2px solid rgba(231,221,203,.25);border-radius:50%'></div>",-4),
 card(700,540,640,400,S,f"<div style='position:absolute;left:44px;top:44px;'>{L('positivo','h',False,300)}</div><div class=eyebrow style='position:absolute;left:44px;bottom:48px;color:{F};font-size:12px'>Nome do membro · exemplo</div><div style='position:absolute;right:44px;bottom:44px;width:70px;height:70px;border:2px solid {F};opacity:.5;display:grid;place-items:center;font-size:10px'>QR</div>",5)]),
 "Cartão PVC fosco 85,6 × 54 mm · exemplo · sem benefícios ou valores definidos"))
# 13 gift card
P.append(page(13,"gift-card","Gift card","".join([
 card(260,240,720,440,W,f"<div style='position:absolute;inset:0;background:linear-gradient(135deg,rgba(255,255,255,.2),transparent 50%)'></div><div style='position:absolute;right:60px;bottom:-40px;opacity:.9'>{SY('positivo',280,'opacity:.15')}</div><div class=serif style='position:absolute;left:50px;top:60px;color:{FD};font-size:70px;font-weight:500'>Gift Card</div><div class=eyebrow style='position:absolute;left:52px;top:150px;color:{FD};font-size:12px'>O luxo de ter tempo para você</div><div style='position:absolute;left:50px;bottom:48px'>{L('negativo','h',False,250)}</div>",-3),
 card(700,560,640,400,F,f"<div style='position:absolute;left:44px;top:44px;'>{SY('negativo',60)}</div><div class=serif style='position:absolute;left:44px;bottom:110px;color:{O};font-size:36px'>Para: ______________</div><div class=eyebrow style='position:absolute;left:44px;bottom:60px;color:{S};font-size:11px'>Valor e validade: a definir · exemplo</div>",4)]),"Cartão de presente · dados em branco · exemplo"))
# 14 voucher
P.append(page(14,"voucher","Voucher","".join([
 card(240,300,1100,420,O,f"<div style='position:absolute;left:0;top:0;bottom:0;width:260px;background:{F}'></div><div class=c style='position:absolute;left:0;top:0;bottom:0;width:260px'>{L('negativo','v',False,170)}</div><div style='position:absolute;left:260px;top:0;bottom:0;border-left:3px dashed {W}'></div><div class=eyebrow style='position:absolute;left:310px;top:50px;color:{M}'>Voucher · exemplo</div><div class=serif style='position:absolute;left:310px;top:90px;font-size:62px;color:{F}'>Experiência Zion</div><div style='position:absolute;left:312px;top:190px;font-size:19px;line-height:1.7;color:{C}'>Experiência: __________________<br>Para: __________________ · Data: ___/___/___<br>Código: ZWC-0000 (exemplo)</div><div style='position:absolute;left:312px;bottom:36px;font-size:12px;color:{M}'>Sujeito às condições de uso a definir.</div>",-2)]),"Voucher de experiência · campos em branco · sem valores"))
# 15 sinalizacao
def plaque(x,y,label,sub,arrow,dark=False):
    bg,fg=(F,O) if dark else (W,FD)
    ar={"r":"M0 0H60M40 -16L60 0L40 16","l":"M60 0H0M20 -16L0 0L20 16","u":"M0 40V0M-16 20L0 0L16 20"}[arrow]
    return f"""<div class=abs style="left:{x}px;top:{y}px;width:640px;height:200px;border-radius:8px;{'' if dark else WOOD}{'background:'+F+';' if dark else ''}{SH}">
<div class=eyebrow style="position:absolute;left:36px;top:40px;color:{fg};opacity:.75;font-size:11px">{sub}</div>
<div class=serif style="position:absolute;left:36px;top:70px;font-size:60px;color:{fg};font-weight:600">{label}</div>
<svg style="position:absolute;right:50px;top:84px" width=80 height=60 viewBox="-10 -20 80 40"><path d="{ar}" stroke="{fg}" stroke-width="5" fill="none" stroke-linecap="round" transform="translate(0,0)"/></svg>
<div style="position:absolute;right:20px;top:14px">{SY('negativo' if dark else 'positivo',30,'opacity:.7')}</div></div>"""
P.append(page(15,"placas-de-sinalizacao","Placas de sinalização","".join([plaque(190,150,"Sauna","Circuito · 1","r"),plaque(830,150,"Imersão gelada","Circuito · 2","r",True),plaque(190,420,"Hidromassagem","Circuito · 3","r",True),plaque(830,420,"Ducha","Apoio","l"),plaque(190,690,"Descanso","Apoio","u"),plaque(830,690,"Massagem","Experiência","r",True)]),"Placas de orientação em madeira e verde · textos de exemplo"))
# 16 seguranca
def safety(x,y,pic,head,txt):
    pics={"drop":f'<path d="M0 -60 C40 -10 50 20 0 50 C-50 20 -40 -10 0 -60Z" fill="{O}"/>',
          "clock":f'<circle r="48" fill="none" stroke="{O}" stroke-width="8"/><path d="M0 -28V0L24 14" stroke="{O}" stroke-width="8" fill="none" stroke-linecap="round"/>',
          "info":f'<circle r="48" fill="none" stroke="{O}" stroke-width="8"/><circle cy="-22" r="6" fill="{O}"/><path d="M0 -6V28" stroke="{O}" stroke-width="9" stroke-linecap="round"/>',
          "warn":f'<path d="M0 -52L52 40H-52Z" fill="none" stroke="{O}" stroke-width="8" stroke-linejoin="round"/><path d="M0 -20V12" stroke="{O}" stroke-width="9" stroke-linecap="round"/><circle cy="28" r="5" fill="{O}"/>'}
    return f"""<div class=abs style="left:{x}px;top:{y}px;width:560px;height:360px;border-radius:14px;background:{F};{SH}">
<div style="position:absolute;inset:14px;border:2px solid rgba(231,221,203,.35);border-radius:8px"></div>
<svg style="position:absolute;left:46px;top:70px" width=140 height=140 viewBox="-70 -70 140 140">{pics[pic]}</svg>
<div class=eyebrow style="position:absolute;left:220px;top:80px;color:{W};font-size:12px">{head}</div>
<div class=serif style="position:absolute;left:220px;top:112px;width:300px;font-size:36px;line-height:1.1;color:{O}">{txt}</div>
<div style="position:absolute;left:46px;bottom:34px">{L('negativo','h',False,170)}</div></div>"""
P.append(page(16,"placas-de-seguranca","Placas de segurança","".join([safety(180,190,"info","Orientação","Siga as orientações da equipe"),safety(860,190,"drop","Cuidado","Hidrate-se"),safety(180,610,"clock","Atenção","Tempo máximo de exposição conforme orientação"),safety(860,610,"warn","Atenção","Textos de exemplo — a validar com o responsável técnico")]),"Textos de exemplo · conteúdo definitivo depende de validação técnica e normativa"))
# 17 cardapio
def li(n,d=""): return f"<div style='margin:0 0 22px'><div class=serif style='font-size:34px;color:{F}'>{n}</div><div style='font-size:14px;color:{M}'>{d}</div></div>"
P.append(page(17,"cardapio-wellness","Cardápio wellness","".join([card(330,100,940,1000,O,f"""<div style='position:absolute;inset:26px;border:1px solid {W}'></div><div style='position:absolute;left:0;right:0;top:64px;display:flex;justify-content:center'>{L('positivo','v',False,170)}</div>
<div class=eyebrow style='position:absolute;left:0;right:0;top:360px;text-align:center;color:{WD}'>Cardápio wellness · exemplo</div>
<div style='position:absolute;left:100px;top:420px;width:340px'><div class=eyebrow style='color:{M};margin-bottom:18px'>Para chegar</div>{li('Água de boas-vindas','com frutas da estação')}{li('Infusão de ervas','sabor a definir')}{li('Água de coco','gelada')}</div>
<div style='position:absolute;left:500px;top:420px;width:340px'><div class=eyebrow style='color:{M};margin-bottom:18px'>Para recuperar</div>{li('Frutas frescas','seleção do dia')}{li('Iogurte natural com granola','exemplo')}{li('Castanhas e sementes','exemplo')}</div>
<div style='position:absolute;left:0;right:0;bottom:56px;text-align:center;font-size:12px;color:{M}'>Itens e valores a definir · informe à equipe alergias e restrições alimentares</div>""")]),"Cardápio em papel texturizado · itens de exemplo, sem preços"))
# 18 certificado
P.append(page(18,"certificado-de-presente","Certificado de presente","".join([card(220,210,1160,780,O,f"""<div style='position:absolute;inset:26px;border:2px solid {W}'></div><div style='position:absolute;inset:40px;border:1px solid {W}'></div>
<div style='position:absolute;left:0;right:0;top:80px;display:flex;justify-content:center'>{SY('positivo',90)}</div>
<div class=eyebrow style='position:absolute;left:0;right:0;top:230px;text-align:center;color:{WD}'>Certificado de presente · exemplo</div>
<div class=serif style='position:absolute;left:0;right:0;top:280px;text-align:center;font-size:84px;color:{F};font-weight:500'>Um tempo para você</div>
<div style='position:absolute;left:0;right:0;top:420px;text-align:center;font-size:20px;line-height:2.1;color:{C}'>Presente para ________________________<br>De ________________________ · Data ___/___/___<br>Experiência: ________________________</div>
<div style='position:absolute;left:120px;right:120px;bottom:110px;border-top:1px solid {C};opacity:.5'></div>
<div style='position:absolute;left:0;right:0;bottom:72px;text-align:center;font-size:12px;color:{M}'>Condições de uso a definir · Zion Wellness Club · projeto em desenvolvimento</div>""")]),"Certificado impresso em papel algodão · exemplo"))
# 19 boas-vindas
P.append(page(19,"cartao-de-boas-vindas","Cartão de boas-vindas","".join([
 card(320,260,520,700,S,f"<div style='position:absolute;inset:0;display:flex;align-items:center;justify-content:center;flex-direction:column'>{SY('positivo',100)}</div>",-3),
 card(760,200,520,700,O,f"""<div style='position:absolute;left:50px;right:50px;top:60px'><div class=eyebrow style='color:{WD}'>Boas-vindas · exemplo</div><div class=serif style='font-size:62px;line-height:1;color:{F};margin:24px 0'>Que bom ter você aqui.</div><div style='font-size:17px;line-height:1.8;color:{C}'>Respire fundo. Desacelere. O circuito é seu — no seu ritmo.</div></div><div style='position:absolute;left:50px;bottom:50px'>{L('positivo','h',False,230)}</div>""",4)]),"Cartão dobrado com texto de exemplo"))

jobs=[{"html":str(SRC/f"{n}.html"),"out":str(OUT/f"{n}.png"),"w":1600,"h":1200,"scale":1} for n in P]
(pathlib.Path("/tmp/f1_jobs.json")).write_text(json.dumps(jobs))
subprocess.run(["node",str(pathlib.Path(__file__).parent/"shot.js"),"/tmp/f1_jobs.json"],check=True)
# overview 3x7
from PIL import Image
W_,H_=520,390;ov=Image.new("RGB",(3*W_,7*H_),"#F8F5EE")
for i,n in enumerate(P):
    im=Image.open(OUT/f"{n}.png").convert("RGB").resize((W_,H_));ov.paste(im,((i%3)*W_,(i//3)*H_))
ov.save(OUT/"_overview.png");print(len(P),"ok")
