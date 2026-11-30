"""CSS compartilhado: @font-face (arquivos locais) + tokens de cor. Use font_face('../04_TYPOGRAPHY/fonts') com o caminho relativo ao HTML."""
import brand as b
def font_face(rel):
    f=lambda fam,w,file,st="normal": f"@font-face{{font-family:'{fam}';font-weight:{w};font-style:{st};src:url('{rel}/{file}') format('woff2')}}"
    return "".join([f("Cormorant Garamond",400,"cormorant-garamond-latin-400-normal.woff2"),f("Cormorant Garamond",500,"cormorant-garamond-latin-500-normal.woff2"),
      f("Cormorant Garamond",600,"cormorant-garamond-latin-600-normal.woff2"),f("Cormorant Garamond",700,"cormorant-garamond-latin-700-normal.woff2"),
      f("Cormorant Garamond",400,"cormorant-garamond-latin-400-italic.woff2","italic"),f("Cormorant Garamond",500,"cormorant-garamond-latin-500-italic.woff2","italic"),
      f("Manrope",400,"manrope-latin-400-normal.woff2"),f("Manrope",500,"manrope-latin-500-normal.woff2"),f("Manrope",600,"manrope-latin-600-normal.woff2"),
      "@font-face{font-family:'Aventa';font-weight:100 900;src:url('%s/aventa.woff2') format('woff2')}"%rel])
def root_vars():
    v={**{f"--zwc-{k.replace('_','-')}":x for k,x in b.WC.items()},**{f"--zwc-{k.replace('_','-')}":x for k,x in b.EXTRA.items()},**{f"--zion-{k}":x for k,x in b.ZION.items()}}
    return ":root{"+";".join(f"{k}:{x}" for k,x in v.items())+"}"
