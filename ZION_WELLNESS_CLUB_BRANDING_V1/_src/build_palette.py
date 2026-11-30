import sys,pathlib,json,colorsys;sys.path.insert(0,str(pathlib.Path(__file__).parent))
import brand as b
O=b.ROOT/"03_COLOR_PALETTE";O.mkdir(exist_ok=True)
def hsl(h):
    h=h.lstrip('#');r,g,bl=[int(h[i:i+2],16)/255 for i in(0,2,4)];hh,l,s=colorsys.rgb_to_hls(r,g,bl);return round(hh*360),round(s*100),round(l*100)
def rgb(h):h=h.lstrip('#');return tuple(int(h[i:i+2],16) for i in(0,2,4))
names={"forest":"Forest Green","moss":"Moss Green","sand":"Natural Sand","wood":"Warm Wood","offwhite":"Off White","charcoal":"Charcoal"}
roles={"forest":"Primária · cor-âncora, fundos escuros, logotipo","offwhite":"Primária · fundo claro e respiro","sand":"Primária · superfícies, cartões, papelaria",
       "moss":"Secundária · apoio, ícones, estados","wood":"Secundária · detalhes, filetes, madeira (nunca texto pequeno sobre claro)","charcoal":"Secundária · texto longo e sobreposições"}
pal={"marca":"Zion Wellness Club","versao":"V1 (proposta para aprovação)","cores":[{"id":k,"nome":names[k],"hex":v,"rgb":rgb(v),"hsl":hsl(v),"papel":roles[k]} for k,v in b.WC.items()],
     "complementares_derivadas":[{"id":k,"hex":v,"rgb":rgb(v),"uso":u} for (k,v),u in zip(b.EXTRA.items(),["fundo ainda mais profundo (rodapés, cinema)","apoio em fundo escuro","superfície elevada em fundo claro","madeira com contraste p/ texto grande sobre claro","texto terciário e linhas","água/gelo: só ilustrações e estados 'frio'; nunca como cor de marca"])],
     "zion_oficiais_referencia":[{"id":k,"hex":v,"hsl":hsl(v)} for k,v in b.ZION.items()]}
(O/"paleta.json").write_text(json.dumps(pal,ensure_ascii=False,indent=1))
# tokens
css=[":root{","  /* Zion Wellness Club · design tokens V1 */"]+[f"  --zwc-{k.replace('_','-')}: {v};" for k,v in {**b.WC,**b.EXTRA}.items()]
css+=["  /* Cores oficiais Zion (referência de endosso) */"]+[f"  --zion-{k}: {v};" for k,v in b.ZION.items()]
css+=["  --zwc-bg: var(--zwc-offwhite);","  --zwc-fg: var(--zwc-charcoal);","  --zwc-brand: var(--zwc-forest);","  --zwc-accent: var(--zwc-wood);",
      "  --zwc-font-display: 'Cormorant Garamond', 'Playfair Display', Georgia, serif;","  --zwc-font-text: 'Manrope', 'DM Sans', system-ui, sans-serif;","  --zwc-font-editorial: 'Cormorant Garamond', Georgia, serif;",
      "  --zwc-radius-arch: 999px 999px 0 0;","  --zwc-space-1: 4px; --zwc-space-2: 8px; --zwc-space-3: 16px; --zwc-space-4: 24px; --zwc-space-5: 40px; --zwc-space-6: 64px; --zwc-space-7: 104px;","  --zwc-line: 1px solid rgba(36,61,50,.18);","}",
      "@media (prefers-color-scheme: dark){:root{--zwc-bg: var(--zwc-forest);--zwc-fg: var(--zwc-offwhite);--zwc-brand: var(--zwc-sand);}}"]
(O/"tokens.css").write_text("\n".join(css)+"\n")
tok={"color":{k:{"value":v,"type":"color"} for k,v in b.WC.items()},"colorExtra":{k:{"value":v,"type":"color"} for k,v in b.EXTRA.items()},"zionReference":{k:{"value":v,"type":"color"} for k,v in b.ZION.items()},
 "font":{"display":{"value":"Cormorant Garamond"},"text":{"value":"Manrope"},"editorial":{"value":"Cormorant Garamond Italic"},"fallbackDisplay":{"value":"Playfair Display"},"fallbackText":{"value":"DM Sans"}},
 "space":{str(i+1):{"value":f"{v}px"} for i,v in enumerate([4,8,16,24,40,64,104])},
 "type":{"d1":"72/76 Cormorant 500","h1":"48/52 Cormorant 500","h2":"32/38 Cormorant 600","h3":"22/30 Manrope 600","body":"16/26 Manrope 400","caption":"12/18 Manrope 500 +8% tracking","eyebrow":"11/14 Manrope 600 +24% tracking caps"}}
(O/"design-tokens.json").write_text(json.dumps(tok,ensure_ascii=False,indent=1))
# matriz de contraste
ids=list(b.WC)+["forest_deep"];allc={**b.WC,**b.EXTRA}
rows=[]
for fg in ids:
    for bg in ids:
        if fg==bg: continue
        c=b.contrast(allc[fg],allc[bg]);rows.append({"texto":fg,"fundo":bg,"razao":round(c,2),"texto_normal_AA":c>=4.5,"texto_grande_AA":c>=3,"AAA":c>=7})
(O/"contraste_wcag.json").write_text(json.dumps(rows,indent=1))
# harmonia com Zion
harm=[]
for k,v in b.WC.items():
    best=min(b.ZION.items(),key=lambda z:(abs(hsl(v)[0]-hsl(z[1])[0])%360)*0.5+abs(hsl(v)[2]-hsl(z[1])[2]))
    harm.append({"wellness":k,"hex":v,"hsl":hsl(v),"zion_mais_proximo":best[0],"zion_hex":best[1],"zion_hsl":hsl(best[1]),"contraste_entre_si":round(b.contrast(v,best[1]),2)})
(O/"harmonia_com_zion.json").write_text(json.dumps(harm,ensure_ascii=False,indent=1))
for h in harm:print(h)
for r in rows:
    if (r["texto"],r["fundo"]) in [("forest","offwhite"),("moss","offwhite"),("wood","offwhite"),("wood","forest"),("sand","forest"),("moss","forest"),("charcoal","sand"),("charcoal","offwhite"),("offwhite","forest"),("wood","charcoal"),("moss","sand"),("wood","sand")]:print(r["texto"],r["fundo"],r["razao"])
