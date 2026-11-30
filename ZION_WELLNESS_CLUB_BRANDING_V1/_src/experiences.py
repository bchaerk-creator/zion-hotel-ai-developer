"""Assinaturas visuais das experiências. Unidade: símbolo-portal + ZION + ornamento próprio + nome da experiência. Sauna Bubble em traço tracejado (conceito)."""
import brand as b
S=b.S
EXP=[("RESET","reset"),("RECOVERY","recovery"),("LONGEVITY","longevity"),("DUO","duo"),("SIGNATURE","signature"),("MEMBERSHIP","membership"),("SAUNA BUBBLE","sauna-bubble")]
def glyph(kind,cx,cy,r,col,sw=2.2):
    if kind=="reset":   # horizonte com sol que desce: linha + semicírculo
        return f'<path d="M{cx-r*1.3},{cy+r*0.35} L{cx+r*1.3},{cy+r*0.35}" stroke="{col}" stroke-width="{sw}" fill="none"/><path d="M{cx-r*0.7},{cy+r*0.35} A{r*0.7},{r*0.7} 0 0 1 {cx+r*0.7},{cy+r*0.35}" stroke="{col}" stroke-width="{sw}" fill="none"/>'
    if kind=="recovery": # degraus calor→frio
        return "".join(f'<rect x="{cx-r*1.2+i*r*0.85:.2f}" y="{cy+r*0.6-(i+1)*r*0.45:.2f}" width="{r*0.6:.2f}" height="{(i+1)*r*0.45:.2f}" fill="{col}"/>' for i in range(3))
    if kind=="longevity": # anéis de crescimento
        return "".join(f'<circle cx="{cx}" cy="{cy}" r="{r*k:.2f}" stroke="{col}" stroke-width="{sw}" fill="none"/>' for k in (0.35,0.7,1.05))
    if kind=="duo":
        return f'<path d="{b.arch_path(cx-r*0.95,cy-r*0.75,r*1.05,r*1.5)}" stroke="{col}" stroke-width="{sw}" fill="none"/><path d="{b.arch_path(cx-r*0.1,cy-r*0.75,r*1.05,r*1.5)}" stroke="{col}" stroke-width="{sw}" fill="none"/>'
    if kind=="signature":
        return f'<path d="{b.arch_path(cx-r*0.8,cy-r*0.95,r*1.6,r*1.9)}" stroke="{col}" stroke-width="{sw}" fill="none"/><path d="{b.arch_path(cx-r*0.5,cy-r*0.6,r*1.0,r*1.55)}" stroke="{col}" stroke-width="{sw}" fill="none"/>'
    if kind=="membership":
        return f'<circle cx="{cx}" cy="{cy}" r="{r}" stroke="{col}" stroke-width="{sw}" fill="none"/><path d="{b.arch_path(cx-r*0.45,cy-r*0.55,r*0.9,r*1.1)}" fill="{col}"/>'
    return f'<circle cx="{cx}" cy="{cy}" r="{r}" stroke="{col}" stroke-width="{sw}" stroke-dasharray="4 5" fill="none"/>'
def exp_svg(name,kind,sc="positivo",concept=False):
    c=b.SCHEMES[sc]; H=200; X=60; W=b.WORD_W+2*X
    parts=[b.word(c,X,X,1,c["txt"])]
    yg=X+H+0.42*H; r=0.16*H
    parts+=[f'<rect x="{X}" y="{yg:.1f}" width="{W/2-X-0.45*H:.1f}" height="2" fill="{c["line"]}"/>',f'<rect x="{W/2+0.45*H:.1f}" y="{yg:.1f}" width="{W/2-X-0.45*H:.1f}" height="2" fill="{c["line"]}"/>',glyph(kind,W/2,yg+1,r,c["line"],2.6)]
    t1,w1=b.tp(c,"txt","man500",name,0.20*H,W/2,yg+0.50*H+0.20*H,0.42,anchor="c")
    t2,w2=b.tp(c,"sub","man400","ZION WELLNESS CLUB",0.075*H,W/2,yg+0.50*H+0.20*H+0.28*H,0.5,wght=400,anchor="c")
    parts+=[t1,t2]; h=yg+0.50*H+0.20*H+0.28*H+X
    if concept:
        t3,w3=b.tp(c,"sub","man400","CONCEITO FUTURO · SUJEITO À VALIDAÇÃO TÉCNICA",0.06*H,W/2,h-X+0.20*H,0.25,wght=400,anchor="c"); parts.append(t3); h+=0.26*H
    return b.svg(W,h,"".join(parts),None)
