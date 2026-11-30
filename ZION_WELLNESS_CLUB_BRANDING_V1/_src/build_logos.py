import sys,pathlib,json;sys.path.insert(0,str(pathlib.Path(__file__).parent))
import brand as b
OUT=b.ROOT/"02_LOGOTYPES"; NAMES=b.NAMES
n=0
for a,nm in NAMES.items():
    d=OUT/nm/"svg"; d.mkdir(parents=True,exist_ok=True)
    for sc in ["positivo","negativo","mono-escuro","mono-claro"]:
        bg = sc in("positivo","negativo")  # versões com fundo só para positivo/negativo (peças "de assinatura"); mono sempre transparente
        for o,on in (("h","horizontal"),("v","vertical")):
            (d/f"zwc_{a}_{on}_{sc}.svg").write_text(b.logo_svg(a,sc,o,False,False)); n+=1
        (d/f"zwc_{a}_horizontal_com-slogan_{sc}.svg").write_text(b.logo_svg(a,sc,"h",True)); n+=1
        (d/f"zwc_{a}_vertical_com-slogan_{sc}.svg").write_text(b.logo_svg(a,sc,"v",True)); n+=1
        (d/f"zwc_{a}_simbolo_{sc}.svg").write_text(b.symbol_svg(a,sc)); n+=1
    # favicon e avatar (com fundo)
    (d/f"zwc_{a}_favicon_512.svg").write_text(b.avatar_svg(a,"negativo",512)); n+=1
    (d/f"zwc_{a}_avatar-instagram_1080.svg").write_text(b.avatar_svg(a,"negativo",1080)); n+=1
    (d/f"zwc_{a}_avatar-instagram_1080_claro.svg").write_text(b.avatar_svg(a,"positivo",1080)); n+=1
print(n,"svgs")
