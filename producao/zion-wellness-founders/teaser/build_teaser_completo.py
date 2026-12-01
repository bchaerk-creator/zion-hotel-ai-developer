# Teaser completo = teaser conceitual (sem números) + páginas de wellness em destaque. Gera teaser-completo.html.
import re, pathlib
here = pathlib.Path(__file__).resolve().parent
def secs(name):
    h = (here/name).read_text(encoding="utf-8")
    css = re.search(r"<style>(.*?)</style>", h, re.S).group(1)
    body = h.split("<body>")[1].split("</body>")[0]
    return css, ["<section"+s for s in body.split("<section")[1:]]
css_c, C = secs("teaser-conceitual.html")
css_w, W = secs("teaser-wellness.html")
extra = css_w.split(css_c)[-1] if css_c in css_w else css_w
extra = extra.replace(".ft{display:none}", "")
IMG = (here.parents[2] / "docs" / "wellness-founders" / "img").as_uri(); BR = (here.parents[2] / "docs" / "wellness-founders" / "brand").as_uri()
COVER = ('<section class="pg"><div class="ph" style="left:0;top:0;width:1080px;height:860px;background-image:url(' + IMG + '/operacao-aerea-bubbles.jpg);background-position:center 42%"></div>'
 '<img class="lg" src="' + BR + '/zwc-horizontal-creme.png" style="z-index:3">'
 '<div class="box" style="top:900px"><div class="ey">Apresentação reservada a investidores</div>'
 '<h1 style="margin:16px 0 14px;font-size:78px">Seja um <span class="it">sócio</span> investidor de glamping e wellness.</h1>'
 '<p style="font-size:28px">Zion Wellness Club · Florianópolis, Santa Catarina</p></div>'
 '<div class="lbl">Foto real da operação Zion · Projeto em desenvolvimento</div></section>')
order = [COVER, C[1], C[2], C[3], C[4], C[5], C[6], W[1], W[2], W[3], W[4], W[5], W[6], C[7], C[8], C[9], C[10]]
(here/"teaser-completo.html").write_text(f'<!doctype html><html lang="pt-BR"><meta charset="utf-8"><title>Zion Wellness Club · Teaser completo</title><style>{css_c}{extra}</style><body>{"".join(order)}</body></html>', encoding="utf-8")
print(len(order), "páginas")
