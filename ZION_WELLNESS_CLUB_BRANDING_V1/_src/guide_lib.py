import sys,pathlib,glob,html
sys.path.insert(0,str(pathlib.Path(__file__).parent))
import brand as b, theme
from PIL import Image
G=b.ROOT/"12_BRAND_GUIDELINE"; A=G/"_assets"; A.mkdir(exist_ok=True)
PH="../05_PHOTOGRAPHY/assets/"
def esc(x): return html.escape(str(x))
CSS=theme.font_face("../04_TYPOGRAPHY/fonts")+theme.root_vars()+"""
*{box-sizing:border-box}html,body{margin:0}body{background:#d9d4c8;font-family:Manrope,sans-serif;color:var(--zwc-charcoal)}
.pg{width:1280px;height:800px;position:relative;overflow:hidden;padding:0;background:var(--zwc-offwhite);page-break-after:always;break-after:page;margin:0 auto 24px}
.pg.dk{background:var(--zwc-forest);color:var(--zwc-offwhite)}.pg.sd{background:var(--zwc-sand)}.pg.bk{background:#040605;color:#FCF7F1}
.hd{position:absolute;left:56px;right:56px;top:34px;display:flex;justify-content:space-between;font:600 10px Manrope;letter-spacing:.28em;text-transform:uppercase;opacity:.75}
.ft{position:absolute;left:56px;right:56px;bottom:30px;display:flex;justify-content:space-between;font:500 10px Manrope;letter-spacing:.22em;text-transform:uppercase;opacity:.65}
.in{position:absolute;left:56px;right:56px;top:84px;bottom:70px}
.eb{font:600 11px Manrope;letter-spacing:.3em;text-transform:uppercase;color:var(--zwc-moss);margin:0 0 14px}.dk .eb,.bk .eb{color:var(--zwc-sand)}.sd .eb{color:#4E5C42}
h1{font:500 76px/.98 'Cormorant Garamond';margin:0 0 18px;letter-spacing:-.01em}h2{font:500 50px/1.02 'Cormorant Garamond';margin:0 0 16px}h3{font:600 26px/1.15 'Cormorant Garamond';margin:0 0 7px}
p{font-size:17px;line-height:1.55;margin:0 0 11px}.sm{font-size:14.5px;line-height:1.5}.it{font-family:'Cormorant Garamond';font-style:italic}
.g2{display:grid;grid-template-columns:1fr 1fr;gap:36px}.g3{display:grid;grid-template-columns:repeat(3,1fr);gap:26px}.g4{display:grid;grid-template-columns:repeat(4,1fr);gap:20px}.g5{display:grid;grid-template-columns:repeat(5,1fr);gap:16px}.g6{display:grid;grid-template-columns:repeat(6,1fr);gap:14px}
.rule{height:1px;background:currentColor;opacity:.25;margin:14px 0}.card{border:1px solid rgba(36,61,50,.2);padding:18px 20px}.dk .card,.bk .card{border-color:rgba(248,245,238,.25)}
table{border-collapse:collapse;width:100%;font-size:14px;line-height:1.42}td,th{border-top:1px solid rgba(36,61,50,.22);padding:7px 9px;text-align:left;vertical-align:top}th{font:600 10px Manrope;letter-spacing:.16em;text-transform:uppercase}.dk td,.dk th{border-color:rgba(248,245,238,.25)}
.chip{display:inline-block;font:600 9.5px Manrope;letter-spacing:.18em;text-transform:uppercase;padding:4px 8px;border:1px solid currentColor}
.pn{display:flex;align-items:center;justify-content:center;padding:26px;min-height:150px}.pn svg{max-width:100%;max-height:100%;width:auto;height:auto}
.ph{position:relative;overflow:hidden}.ph img{width:100%;height:100%;object-fit:cover;display:block}.lb{position:absolute;left:0;bottom:0;background:var(--zwc-offwhite);color:var(--zwc-charcoal);font:600 9px Manrope;letter-spacing:.18em;text-transform:uppercase;padding:4px 8px}
.sw{height:150px;display:flex;flex-direction:column;justify-content:flex-end;padding:12px;font:500 11px/1.45 Manrope}.ok{color:#2f6b3d}.no{color:#9b2d2d}
.t1 p,.t1 .sm{font-size:15px}.t1 table{font-size:12.5px}.t1 h3{font-size:22px}.t2 p,.t2 .sm{font-size:13px}.t2 table{font-size:11px}.t2 h3{font-size:19px}.t2 h2{font-size:40px}
@page{size:1280px 800px;margin:0}@media print{body{background:none}.pg{margin:0}}
"""
PAGES=[]; SECS={}
def pg(sec,eb,inner,theme_="",title=None,head=True):
    PAGES.append(dict(sec=sec,eb=eb,inner=inner,theme=theme_,title=title or eb,head=head))
def logo(alt,sc,o="h",slogan=False,style=""):
    s=b.logo_svg(alt,sc,o,slogan); return s.replace("<svg ",f'<svg style="{style}" ',1)
def sym(alt,sc,style=""):
    return b.symbol_svg(alt,sc).replace("<svg ",f'<svg style="{style}" ',1)
def img(rel,cls="",lab=None,style=""):
    l=f'<span class="lb">{esc(lab)}</span>' if lab else ""
    return f'<div class="ph {cls}" style="{style}"><img src="{rel}" alt="">{l}</div>'
def sheet(files,out,cols,w,h,bg="#e8e1d2",gap=8):
    rows=(len(files)+cols-1)//cols; S=Image.new('RGB',(cols*w+(cols+1)*gap,rows*h+(rows+1)*gap),bg)
    for i,f in enumerate(files):
        im=Image.open(f).convert('RGB'); im.thumbnail((w,h)); x=gap+(i%cols)*(w+gap)+(w-im.width)//2; y=gap+(i//cols)*(h+gap)+(h-im.height)//2; S.paste(im,(x,y))
    S.save(A/out,quality=86); return "_assets/"+out
def build_html(web=False):
    out=[]
    for i,p in enumerate(PAGES,1):
        hd=f'<div class="hd"><span>Zion Wellness Club</span><span>{esc(p["eb"])}</span></div>' if p["head"] else ""
        ft=f'<div class="ft"><span>Natural Retreat · Brand Guideline V1 · proposta</span><span>{i:02d}</span></div>' if p["head"] else ""
        out.append(f'<section class="pg {p["theme"]}" id="p{i}">{hd}<div class="in">{p["inner"]}</div>{ft}</section>')
    return "\n".join(out)
