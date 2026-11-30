import sys,pathlib,re,html;sys.path.insert(0,str(pathlib.Path(__file__).parent))
from pptx import Presentation
from pptx.util import Inches,Pt
from pptx.dml.color import RGBColor
import brand as b
O=b.ROOT/"11_INVESTOR_PRESENTATION/02_pitch-deck";src=(O/"deck.html").read_text()
P=Presentation();P.slide_width=Inches(13.333);P.slide_height=Inches(7.5)
C=lambda h:RGBColor.from_string(h.lstrip('#'))
def txt(sl,x,y,w,h,t,size,font,color,bold=False):
    tb=sl.shapes.add_textbox(Inches(x),Inches(y),Inches(w),Inches(h));tf=tb.text_frame;tf.word_wrap=True;r=tf.paragraphs[0].add_run();r.text=t;r.font.size=Pt(size);r.font.name=font;r.font.bold=bold;r.font.color.rgb=C(color);return tb
for sec in re.findall(r'<section class="slide ([^"]*)">(.*?)</section>',src,re.S):
    cls,h=sec;dark="dark" in cls;bg="#243D32" if dark else "#F8F5EE";fg="#F8F5EE" if dark else "#243D32";mut="#E7DDCB" if dark else "#4A4F4A"
    sl=P.slides.add_slide(P.slide_layouts[6]);sl.background.fill.solid();sl.background.fill.fore_color.rgb=C(bg)
    g=lambda p:[html.unescape(re.sub('<[^>]+>','',x)) for x in re.findall(p,h,re.S)]
    eb=g(r'<p class="eb"[^>]*>(.*?)</p>');tt=g(r'<h[12]>(.*?)</h[12]>');ld=g(r'<p class="lead"[^>]*>(.*?)</p>')
    if eb:txt(sl,0.8,0.7,10,0.4,eb[0].upper(),11,"Manrope",mut,True)
    if tt:txt(sl,0.8,1.1,11.5,1.6,tt[0],44 if "Zion Wellness Club"!=tt[0] else 54,"Cormorant Garamond",fg)
    if ld:txt(sl,0.8,2.5,11,1,ld[0],16,"Manrope",mut)
    blks=re.findall(r'<div class="blk"><h3>(.*?)</h3><div class="ph">(.*?)</div></div>',h,re.S)+[(k,v) for k,v in re.findall(r'<b>(.*?)</b><span>(.*?)</span>',h,re.S)]
    n=max(1,len(blks))
    for i,(a,p) in enumerate(blks):
        x=0.8+i*(11.7/n);w=11.7/n-0.25
        txt(sl,x,3.5,w,0.5,html.unescape(re.sub('<[^>]+>',' ',a)),20,"Cormorant Garamond",fg,True)
        txt(sl,x,4.1,w,2,html.unescape(re.sub('<[^>]+>',' ',p)),13,"Manrope",mut)
    txt(sl,0.8,6.9,11.7,0.4,"Material informativo. Não constitui oferta, promessa de retorno ou garantia de rentabilidade. Projeto em desenvolvimento; premissas sujeitas a validação.",8,"Manrope",mut)
P.save(str(O/"pitch-deck_editavel.pptx"));print(len(P.slides))
