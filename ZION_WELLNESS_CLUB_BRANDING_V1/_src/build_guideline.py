import sys,pathlib,json,subprocess
sys.path.insert(0,str(pathlib.Path(__file__).parent))
import guide_lib as L
import guide_p1,guide_p2,guide_p3
G=L.G
import re,subprocess,json
G=L.G
chk=open("/dev/null").read()
CHK=r"""const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1280,height:800}});await p.goto('file://'+process.argv[2]);await p.evaluate(()=>document.fonts.ready);
const r=await p.evaluate(()=>[...document.querySelectorAll('.pg')].map((s,i)=>{const n=s.querySelector('.in');if(!n)return 0;const lim=n.getBoundingClientRect().bottom;let m=0;n.querySelectorAll('*').forEach(e=>{if(e.closest('svg'))return;const r=e.getBoundingClientRect();if(r.height>0)m=Math.max(m,r.bottom)});return m>lim+4?i+1:0}).filter(x=>x));console.log(JSON.stringify(r));await b.close()})()"""
open("/tmp/chk.js","w").write(CHK)
def write_print():
    body=L.build_html()
    (G/"_print.html").write_text(f'<!doctype html><html lang="pt-BR"><meta charset="utf-8"><title>Zion Wellness Club · Brand Guideline V1</title><style>{L.CSS}</style><body>{body}</body></html>')
    return body
for rnd in range(3):
    body=write_print()
    bad=json.loads(subprocess.run(["node","/tmp/chk.js",str(G/"_print.html")],capture_output=True,text=True,cwd=str(G.parent)).stdout.strip() or "[]")
    print("transbordo rodada",rnd,bad)
    if not bad: break
    for i in bad:
        t=L.PAGES[i-1]["theme"]
        L.PAGES[i-1]["theme"]=(t+" t1") if "t1" not in t and "t2" not in t else (t.replace("t1","t2") if "t1" in t else t)
body=write_print()
secs={}
for i,p in enumerate(L.PAGES,1): secs.setdefault(p["sec"],[]).append((i,p["title"]))
nav="".join(f'<div class="ns">{L.esc(s)}</div>'+"".join(f'<a href="#p{i}">{i:02d} · {L.esc(t)}</a>' for i,t in v) for s,v in secs.items())
web=f'''<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Zion Wellness Club · Brand Guideline V1</title><style>{L.CSS}
body{{background:#cfc9ba}}#nav{{position:fixed;left:0;top:0;bottom:0;width:260px;background:#17271F;color:#F8F5EE;overflow:auto;padding:22px 18px;z-index:5;font:500 12px Manrope}}
#nav a{{display:block;color:#E7DDCB;text-decoration:none;padding:4px 0;opacity:.85}}#nav a:hover{{opacity:1;color:#fff}}.ns{{font:600 9.5px Manrope;letter-spacing:.24em;text-transform:uppercase;color:#B79A70;margin:16px 0 4px}}
#wrap{{margin-left:260px;padding:24px 0}}#bt{{display:none;position:fixed;right:12px;top:10px;z-index:6;background:#17271F;color:#fff;border:0;padding:10px 14px;font:600 12px Manrope}}
@media(max-width:900px){{#nav{{transform:translateX(-100%);transition:.2s}}#nav.open{{transform:none}}#wrap{{margin-left:0}}#bt{{display:block}}}}
@media print{{#nav,#bt{{display:none}}#wrap{{margin:0}}}}</style></head><body><button id="bt" onclick="document.getElementById('nav').classList.toggle('open')">Índice</button><nav id="nav"><div style="font:500 22px Cormorant Garamond;margin-bottom:6px">Zion Wellness Club</div><div style="opacity:.7;font-size:12px">Brand Guideline V1 · proposta</div>{nav}</nav><div id="wrap"><div id="stage">{body}</div></div>
<script>function fit(){{var w=document.getElementById('wrap').clientWidth-24,s=Math.min(1,w/1280);document.getElementById('stage').style.zoom=s;}}fit();addEventListener('resize',fit);document.querySelectorAll('#nav a').forEach(function(a){{a.addEventListener('click',function(){{document.getElementById('nav').classList.remove('open')}})}});</script></body></html>'''
(G/"index.html").write_text(web)
jobs=[{"html":str(G/"_print.html"),"out":str(G/"Zion_Wellness_Club_Brand_Guideline_V1.pdf"),"w":1280,"h":800,"pdf":True}]
json.dump(jobs,open("/tmp/gl.json","w")); subprocess.run(["node",str(pathlib.Path(__file__).parent/"shot.js"),"/tmp/gl.json"],check=True)
print(len(L.PAGES),"páginas")

# ---- Brand Book institucional e Manual resumido (subconjuntos do mesmo conteúdo) ----
def subset(titles,out,name):
    keep=[p for p in L.PAGES if p["title"] in titles]
    old=L.PAGES; L.PAGES=keep
    body=L.build_html(); L.PAGES=old
    f=G/f"_{name}.html"; f.write_text(f'<!doctype html><html lang="pt-BR"><meta charset="utf-8"><title>{name}</title><style>{L.CSS}</style><body>{body}</body></html>')
    json.dump([{"html":str(f),"out":str(G/out),"w":1280,"h":800,"pdf":True}],open(f"/tmp/{name}.json","w"))
    subprocess.run(["node",str(pathlib.Path(__file__).parent/"shot.js"),f"/tmp/{name}.json"],check=True); f.unlink(); return len(keep)
n1=subset(["Capa","Nome oficial","Posicionamento","Cinco pilares","Natural Luxury Wellness","Assinatura institucional","Manifesto","Manifesto · versões","Paleta","Seis alternativas","Sistema recomendado (A)","Famílias","Direção fotográfica","Família de experiências","Personalidade verbal","Próximos passos"],"Brand_Book_Institucional_ZWC_V1.pdf","book")
n2=subset(["Paleta","Contraste e acessibilidade","Combinações","Sistema recomendado (A)","Versões de cor","Símbolo, favicon e avatar","Área de proteção e tamanho mínimo","Uso incorreto","Famílias","Hierarquia por aplicação"],"Manual_Resumido_Identidade_Visual_ZWC_V1.pdf","manual")
print("book",n1,"manual",n2)
