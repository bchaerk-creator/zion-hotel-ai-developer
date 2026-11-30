"""Zion Wellness Club · núcleo compartilhado: tokens, logotipos (texto em curvas), utilitários de render.
Símbolo: Z oficial da Zion Hotel Group International, vetorizado de docs/brand/zion-logo-escuro.png (mesma grade do kit ZAIOS).
Nada aqui altera arquivos existentes do repositório."""
import pathlib, json
from fontTools.ttLib import TTFont
from fontTools.varLib import instancer
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen

ROOT = pathlib.Path(__file__).resolve().parents[1]          # ZION_WELLNESS_CLUB_BRANDING_V1
REPO = ROOT.parent
FONTS = ROOT / "04_TYPOGRAPHY/fonts"

# ---- Paleta (referência do briefing) + cores oficiais Zion + derivados ----
WC = {"forest":"#243D32","moss":"#68775B","sand":"#E7DDCB","wood":"#B79A70","offwhite":"#F8F5EE","charcoal":"#262B27"}
ZION = {"tan":"#9A805B","creme_novo":"#FCF7F1","preto":"#040605","musgo":"#1B2117","creme":"#FEF5F0","areia":"#DED6BF","terra":"#8B714E","champanhe":"#C9B37E"}
# derivados (apenas para estados de interface e gelo/água; sempre rotulados como complementares)
EXTRA = {"forest_deep":"#17271F","moss_light":"#9AA68E","sand_light":"#F1EBDD","wood_deep":"#8E744F","stone":"#8A8D86","glacier":"#A9BFC0"}

def lum(h):
    h=h.lstrip('#'); c=[int(h[i:i+2],16)/255 for i in (0,2,4)]
    c=[x/12.92 if x<=0.03928 else ((x+0.055)/1.055)**2.4 for x in c]
    return 0.2126*c[0]+0.7152*c[1]+0.0722*c[2]
def contrast(a,b):
    la,lb=lum(a),lum(b); hi,lo=max(la,lb),min(la,lb); return (hi+0.05)/(lo+0.05)

# ---- Símbolo Z oficial (grade 240) ----
S=240
Z_PECAS=[[(0,0),(240,0),(240,30),(224,30),(180,60),(0,60)],
         [(180,60),(240,60),(240,150),(119,150),(74,180),(0,180)],
         [(240,165),(240,240),(0,240),(0,210),(180,210)]]
def z_path(x,y,s):
    k=s/S
    return " ".join("M"+" L".join(f"{x+px*k:.3f},{y+py*k:.3f}" for px,py in p)+" Z" for p in Z_PECAS)

# ---- Texto em curvas ----
_cache={}
def _font(kind,wght):
    k=(kind,wght)
    if k in _cache: return _cache[k]
    if kind=="aventa":
        f=instancer.instantiateVariableFont(TTFont(str(FONTS/"aventa.woff2")),{"wght":wght})
    else:
        f=TTFont(str(FONTS/kind))
    _cache[k]=f; return f
FONTMAP={"aventa":("aventa",None),
         "corm500":("cormorant-garamond-latin-500-normal.woff2",None),"corm600":("cormorant-garamond-latin-600-normal.woff2",None),
         "corm700":("cormorant-garamond-latin-700-normal.woff2",None),"corm400i":("cormorant-garamond-latin-400-italic.woff2",None),
         "man500":("manrope-latin-500-normal.woff2",None),"man600":("manrope-latin-600-normal.woff2",None),"man400":("manrope-latin-400-normal.woff2",None)}
def text_path(face,t,cap,track=0.0,wght=500):
    """Devolve (d, largura). Linha de base em y=0. cap=altura de maiúsculas (px). track em fração do em."""
    kind,_=FONTMAP[face]; f=_font(kind,wght); gs=f.getGlyphSet(); cm=f.getBestCmap(); upm=f["head"].unitsPerEm
    caph=getattr(f["OS/2"],"sCapHeight",0) or 0.7*upm; esc=cap/caph; x=0.0; out=[]
    for i,ch in enumerate(t):
        g=cm.get(ord(ch))
        if g is None: raise ValueError(f"Glifo ausente {ch!r} em {face}")
        pen=SVGPathPen(gs); gs[g].draw(TransformPen(pen,(esc,0,0,-esc,x,0))); d=pen.getCommands()
        if d: out.append(d)
        x+=gs[g].width*esc+(track*upm*esc if i<len(t)-1 else 0)
    return " ".join(out),x

def svg(w,h,body,bg=None):
    r=f'<rect width="{w:.0f}" height="{h:.0f}" fill="{bg}"/>' if bg else ""
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w:.0f} {h:.0f}" width="{w:.0f}" height="{h:.0f}">{r}{body}</svg>\n'

# ---- Esquemas de cor do logotipo ----
SCHEMES={
 "positivo": dict(sym=WC["forest"],txt=WC["forest"],sub=WC["forest"],line=WC["wood"],bg=WC["offwhite"],arch=WC["forest"],archz=WC["sand"]),
 "negativo": dict(sym=WC["sand"],txt=WC["offwhite"],sub=WC["sand"],line=WC["wood"],bg=WC["forest"],arch=WC["sand"],archz=WC["forest"]),
 "mono-escuro": dict(sym="#000000",txt="#000000",sub="#000000",line="#000000",bg="#FFFFFF",arch="#000000",archz="#FFFFFF"),
 "mono-claro": dict(sym="#FFFFFF",txt="#FFFFFF",sub="#FFFFFF",line="#FFFFFF",bg="#000000",arch="#FFFFFF",archz="#000000"),
}

SLOGAN="RESET. RECOVER. LIVE."
NAME2="WELLNESS CLUB"; SUB="NATURAL RETREAT"
def arch_path(x,y,w,h,r=None):
    r=r or w/2
    return f"M{x:.2f},{y+h:.2f} L{x:.2f},{y+r:.2f} A{r:.2f},{r:.2f} 0 0 1 {x+w:.2f},{y+r:.2f} L{x+w:.2f},{y+h:.2f} Z"
def arch_symbol(c,x,y,s):
    w=s; h=s*1.25; zs=s*0.54
    return (f'<path fill="{c["arch"]}" d="{arch_path(x,y,w,h)}"/><path fill="{c["archz"]}" d="{z_path(x+(w-zs)/2,y+h-zs-s*0.17,zs)}"/>'),w,h

# ---- Wordmark ZION (novo logotipo Zion Hotel Group International), vetorizado do PNG oficial 1080×1080 (precisão ≈ ±0,5 px em 200 px de altura de caixa) ----
WORD_CAP=200.0; WORD_W=819.5
_Z=[(66,0),(241.5,0),(241.5,30.7),(47,168),(238.5,168),(238.5,199.7),(0,199.7),(0,164.5),(189.5,32),(66,32)]
_I=[(273,0),(307.3,0),(307.3,200),(273,200)]
_N=[(562.8,0),(620.2,0),(786.5,171.5),(786.5,57.5),(819.5,57.5),(819.5,199.7),(763.2,199.7),(596,23.8),(596,199.7),(562.8,199.7)]
_O=dict(cx=435.7,cy=100.0,ro=(101.25,102.0),ri=(67.5,70.4))
def word_d(x,y,k=1.0):
    """Caminho do ZION; (x,y)=canto superior esquerdo da caixa-alta; k=escala (altura de caixa = 200·k)."""
    d=[]
    for poly in (_Z,_I,_N): d.append("M"+" L".join(f"{x+px*k:.2f},{y+py*k:.2f}" for px,py in poly)+" Z")
    cx,cy=x+_O["cx"]*k,y+_O["cy"]*k
    for rx,ry in (_O["ro"],_O["ri"]):
        rx*=k;ry*=k;d.append(f"M{cx-rx:.2f},{cy:.2f} A{rx:.2f},{ry:.2f} 0 1 0 {cx+rx:.2f},{cy:.2f} A{rx:.2f},{ry:.2f} 0 1 0 {cx-rx:.2f},{cy:.2f} Z")
    return " ".join(d)
def word(c,x,y,k,col): return f'<path fill="{col}" fill-rule="evenodd" d="{word_d(x,y,k)}"/>'

def fit(face,t,cap,target,wght=500):
    """texto justificado à largura 'target' (ajusta o tracking)."""
    d0,w0=text_path(face,t,cap,0,wght); d1,w1=text_path(face,t,cap,1,wght); per=w1-w0
    tr=(target-w0)/per; return text_path(face,t,cap,tr,wght)
def tp(c,key,face,t,cap,x,y,track=0.2,wght=500,anchor="l",target=None):
    d,w=(fit(face,t,cap,target,wght) if target else text_path(face,t,cap,track,wght))
    if anchor=="c": x=x-w/2
    elif anchor=="r": x=x-w
    return f'<path fill="{c[key]}" transform="translate({x:.2f},{y:.2f})" d="{d}"/>',w

# ============ A · FAMÍLIA (espelha o logotipo horizontal da Zion Hotel Group: ZION | descrição) ============
def logo_A(sc,orient="h",slogan=False):
    c=SCHEMES[sc]; H=200; X=60; parts=[]
    if orient=="h":
        wx=X; y0=X
        parts.append(word(c,wx,y0,1,c["txt"]))
        xl=wx+WORD_W+0.17*H*1.0+40; lh=H*1.25; ly=y0+H/2-lh/2
        parts.append(f'<rect x="{xl-1.5:.2f}" y="{ly:.2f}" width="3" height="{lh:.2f}" fill="{c["line"]}"/>')
        xt=xl+40; cap1=0.36*H; cap2=0.15*H
        t1,w1=tp(c,"txt","man500",NAME2,cap1,xt,y0+H/2-0.06*H,0.14)
        t2,w2=tp(c,"sub","man400",SUB,cap2,xt,y0+H/2-0.06*H+cap2+0.30*H,0.42,wght=400)
        parts+=[t1,t2]; w=xt+max(w1,w2)+X; h=y0+H+X
        # centraliza o bloco de texto na vertical
    else:
        W=WORD_W+2*X; parts.append(word(c,X,X,1,c["txt"]))
        t1,w1=tp(c,"txt","man500",NAME2,0.30*H,X,X+H+0.36*H+0.30*H,target=WORD_W)
        t2,w2=tp(c,"sub","man400",SUB,0.13*H,W/2,X+H+0.36*H+0.30*H+0.30*H+0.13*H,0.5,wght=400,anchor="c")
        parts+=[t1.replace('translate(','translate('),t2]; w=W; h=X+H+0.36*H+0.30*H+0.30*H+0.13*H+X
        parts[1]=t1.replace(f'translate({X:.2f}',f'translate({X:.2f}')
    if slogan:
        d,sw=text_path("man500",SLOGAN,0.10*H,0.4); yd=h+0.05*H+0.10*H; parts.append(f'<path fill="{c["sub"]}" transform="translate({(w-sw)/2:.2f},{yd:.2f})" d="{d}"/>'); h=yd+X
    return w,h,"".join(parts)

# ============ B · ALINHADO (ZION + régua; WELLNESS CLUB à esquerda e NATURAL RETREAT à direita, na largura do ZION) ============
def logo_B(sc,orient="h",slogan=False):
    c=SCHEMES[sc]; H=200; X=60; W=WORD_W+2*X; parts=[word(c,X,X,1,c["txt"])]
    yr=X+H+0.30*H; parts.append(f'<rect x="{X}" y="{yr:.2f}" width="{WORD_W}" height="1.8" fill="{c["line"]}"/>')
    cap=0.115*H; yt=yr+0.22*H+cap
    t1,w1=tp(c,"txt","man500",NAME2,cap,X,yt,0.22)
    t2,w2=tp(c,"sub","man400",SUB,cap*0.72,X+WORD_W,yt,0.30,wght=400,anchor="r")
    parts+=[t1,t2]; h=yt+X
    if slogan:
        d,sw=text_path("man500",SLOGAN,0.10*H,0.4); yd=h+0.10*H; parts.append(f'<path fill="{c["sub"]}" transform="translate({(W-sw)/2:.2f},{yd:.2f})" d="{d}"/>'); h=yd+X
    return W,h,"".join(parts)

# ============ C · SÍMBOLO + BLOCO (Z de três barras ao lado de ZION, WELLNESS CLUB e NATURAL RETREAT) ============
def logo_C(sc,orient="h",slogan=False):
    c=SCHEMES[sc]; H=200; X=60; parts=[]
    if orient=="h":
        zs=1.5*H; y0=X; parts.append(f'<path fill="{c["sym"]}" d="{z_path(X,y0,zs)}"/>')
        xl=X+zs+0.28*H; parts.append(f'<rect x="{xl-1.5:.2f}" y="{y0}" width="3" height="{zs}" fill="{c["line"]}"/>')
        xt=xl+0.28*H; k=0.78; ytop=y0+zs/2-0.62*H
        parts.append(word(c,xt,ytop,k,c["txt"])); ww=WORD_W*k
        t1,w1=tp(c,"txt","man500",NAME2,0.075*H*1.6,xt,ytop+H*k+0.22*H+0.12*H,target=ww)
        t2,w2=tp(c,"sub","man400",SUB,0.09*H,xt,ytop+H*k+0.22*H+0.12*H+0.22*H+0.09*H,0.5,wght=400)
        parts+=[t1,t2]; w=xt+ww+X; h=y0+zs+X
    else:
        W=WORD_W+2*X; zs=0.9*H; parts.append(f'<path fill="{c["sym"]}" d="{z_path((W-zs)/2,X,zs)}"/>')
        y1=X+zs+0.4*H; parts.append(word(c,X,y1,1,c["txt"]))
        t1,w1=tp(c,"txt","man500",NAME2,0.30*H,X,y1+H+0.36*H+0.30*H,target=WORD_W)
        t2,w2=tp(c,"sub","man400",SUB,0.13*H,W/2,y1+H+0.36*H+0.30*H+0.30*H+0.13*H,0.5,wght=400,anchor="c")
        parts+=[t1,t2]; w=W; h=y1+H+0.36*H+0.30*H+0.30*H+0.13*H+X
    if slogan:
        d,sw=text_path("man500",SLOGAN,0.10*H,0.4); yd=h+0.10*H; parts.append(f'<path fill="{c["sub"]}" transform="translate({(w-sw)/2:.2f},{yd:.2f})" d="{d}"/>'); h=yd+X
    return w,h,"".join(parts)

# ============ D · PORTAL (ZION dentro de um arco de traço fino; selo vertical) ============
def logo_D(sc,orient="h",slogan=False):
    c=SCHEMES[sc]; H=200; X=60; aw=WORD_W+2*0.30*H; ah=aw*1.02
    ax,ay=X,X; parts=[f'<path fill="none" stroke="{c["line"]}" stroke-width="4" d="{arch_path(ax,ay,aw,ah)}"/>']
    zs=0.62*H; parts.append(f'<path fill="{c["sym"]}" d="{z_path(ax+(aw-zs)/2,ay+0.95*H,zs)}"/>')
    wy=ay+0.95*H+zs+0.38*H; parts.append(word(c,ax+(aw-WORD_W)/2,wy,1,c["txt"]))
    yt=wy+H+0.38*H+0.15*H
    t1,w1=tp(c,"txt","man500",NAME2,0.15*H,ax+aw/2,yt,0.28,anchor="c")
    t2,w2=tp(c,"sub","man400",SUB,0.095*H,ax+aw/2,yt+0.34*H,0.50,wght=400,anchor="c")
    parts+=[t1,t2]; w=aw+2*X; h=ah+2*X
    if slogan:
        d,sw=text_path("man500",SLOGAN,0.08*H,0.4); yd=h+0.08*H; parts.append(f'<path fill="{c["sub"]}" transform="translate({(w-sw)/2:.2f},{yd:.2f})" d="{d}"/>'); h=yd+X
    return w,h,"".join(parts)

# ============ E · HORIZONTE (ZION ———— WELLNESS CLUB, como a linha longa das aberturas da Zion) ============
def logo_E(sc,orient="h",slogan=False):
    c=SCHEMES[sc]; H=200; X=60; parts=[]
    if orient=="h":
        cap=0.30*H; gap=0.30*H; line=1.0*H
        y0=X; parts.append(word(c,X,y0,1,c["txt"]))
        xl=X+WORD_W+gap; parts.append(f'<rect x="{xl:.2f}" y="{y0+H/2-1:.2f}" width="{line:.2f}" height="2" fill="{c["line"]}"/>')
        xt=xl+line+gap; t1,w1=tp(c,"txt","man500",NAME2,cap,xt,y0+H/2+cap/2,0.5)
        t2,w2=tp(c,"sub","man400",SUB,0.13*H,xt+w1,y0+H/2+cap/2+0.42*H,0.55,wght=400,anchor="r")
        parts+=[t1,t2]; w=xt+w1+X; h=y0+H+X
    else:
        W=WORD_W+2*X; parts.append(word(c,X,X,1,c["txt"]))
        yl=X+H+0.35*H; parts.append(f'<rect x="{X}" y="{yl:.2f}" width="{WORD_W}" height="2" fill="{c["line"]}"/>')
        t1,w1=tp(c,"txt","man500",NAME2,0.22*H,W/2,yl+0.30*H+0.22*H,0.5,anchor="c")
        t2,w2=tp(c,"sub","man400",SUB,0.095*H,W/2,yl+0.30*H+0.22*H+0.30*H,0.55,wght=400,anchor="c")
        parts+=[t1,t2]; w=W; h=yl+0.30*H+0.22*H+0.30*H+X
    if slogan:
        d,sw=text_path("man500",SLOGAN,0.10*H,0.4); yd=h+0.10*H; parts.append(f'<path fill="{c["sub"]}" transform="translate({(w-sw)/2:.2f},{yd:.2f})" d="{d}"/>'); h=yd+X
    return w,h,"".join(parts)

# ============ F · SELO (anel com texto circular + Z de três barras; para avatar, carimbo, etiqueta) ============
import math
def ring_text(face,t,cap,R,start_deg,span_deg,col,wght=500,bottom=False):
    """Texto ao longo de um círculo (sentido horário, topo = -90°). Retorna <g> com um path por letra."""
    f=_font(FONTMAP[face][0],wght); gs=f.getGlyphSet(); cm=f.getBestCmap(); upm=f["head"].unitsPerEm
    caph=getattr(f["OS/2"],"sCapHeight",0) or 0.7*upm; esc=cap/caph
    adv=[gs[cm[ord(ch)]].width*esc for ch in t]; tot=sum(adv); out=[]
    ang=math.radians(start_deg); k=math.radians(span_deg)/tot  # radianos por unidade de largura (aprox. no raio R)
    pos=0.0
    for ch,a in zip(t,adv):
        mid=(ang-(pos+a/2)*k) if bottom else (ang+(pos+a/2)*k); pos+=a
        g=cm.get(ord(ch)); 
        if ch==" ": continue
        pen=SVGPathPen(gs); gs[g].draw(TransformPen(pen,(esc,0,0,-esc,-a/2,cap/2))); d=pen.getCommands()
        deg=math.degrees(mid)+(-90 if bottom else 90)
        out.append(f'<path fill="{col}" transform="translate({R*math.cos(mid):.2f},{R*math.sin(mid):.2f}) rotate({deg:.2f})" d="{d}"/>')
    return "".join(out)
def logo_F(sc,orient="h",slogan=False):
    c=SCHEMES[sc]; R=300; X=40; cx=cy=R+X; parts=[f'<circle cx="{cx}" cy="{cy}" r="{R}" fill="none" stroke="{c["line"]}" stroke-width="3"/><circle cx="{cx}" cy="{cy}" r="{R*0.62:.1f}" fill="none" stroke="{c["line"]}" stroke-width="1.5"/>']
    rt=R*0.81; cap=R*0.085
    parts.append(f'<g transform="translate({cx},{cy})">'+ring_text("man500",NAME2,cap,rt,-90-78,156,c["txt"])+ring_text("man400",SUB,cap*0.92,rt+cap*0.35,90+70,140,c["sub"],400,bottom=True)+f'<circle cx="{-rt}" cy="0" r="3.5" fill="{c["line"]}"/><circle cx="{rt}" cy="0" r="3.5" fill="{c["line"]}"/></g>')
    zs=R*0.58; parts.append(f'<path fill="{c["sym"]}" d="{z_path(cx-zs/2,cy-zs/2,zs)}"/>')
    return 2*(R+X),2*(R+X),"".join(parts)

LOGOS={"A":logo_A,"B":logo_B,"C":logo_C,"D":logo_D,"E":logo_E,"F":logo_F}
NAMES={"A":"A_familia","B":"B_alinhado","C":"C_simbolo-e-bloco","D":"D_portal","E":"E_horizonte","F":"F_selo"}
def logo_svg(alt,sc,orient="h",slogan=False,bg=False):
    w,h,b_=LOGOS[alt](sc,orient,slogan); return svg(w,h,b_,SCHEMES[sc]["bg"] if bg else None)
def symbol_svg(alt,sc,bg=False,size=240,pad=0.0):
    c=SCHEMES[sc]; p=size*pad
    if alt=="D":
        body,w,h=arch_symbol(c,p,p,size*0.8); W=w+2*p; H=h+2*p
    elif alt=="F":
        w,h,body=logo_F(sc); return svg(w,h,body,c["bg"] if bg else None)
    else:
        body=f'<path fill="{c["sym"]}" d="{z_path(p,p,size)}"/>'; W=H=size+2*p
    return svg(W,H,body,c["bg"] if bg else None)
def avatar_svg(alt,sc="negativo",size=1080):
    c=SCHEMES[sc]
    if alt=="D":
        asz=size*0.36; body,w,h=arch_symbol(c,(size-asz)/2,(size-asz*1.25)/2,asz)
    elif alt=="F":
        w,h,b_=logo_F(sc); k=size*0.80/w; body=f'<g transform="translate({size*0.10:.1f},{size*0.10:.1f}) scale({k:.4f})">{b_}</g>'
    else:
        zs=size*0.40; body=f'<path fill="{c["sym"]}" d="{z_path((size-zs)/2,(size-zs)/2,zs)}"/>'
    return svg(size,size,body,c["bg"])
