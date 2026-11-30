# Regera landing/img/ a partir das fotos locais (fora do git: origem/licença a confirmar). Uso: python3 -I prep_imagens.py
from PIL import Image
import os
R=os.path.abspath(os.path.join(os.path.dirname(__file__),'../../..'))+'/'
FN=R+'producao/zion-wellness-founders/v01/fotos-novas/'; FL=R+'producao/venda-operacao-floripa/fotos/'
src={'hero-aerea':FN+'aerea-bolhas-piscina.jpg','luxo-palmeiras':FL+'IMG_1914.jpg','mercado-yoga':FN+'yoga-floresta.jpg','mercado-imersao':FN+'imersao-fria.jpg',
'glamping-aerea':FN+'glamping-aerea-floresta.jpg','glamping-bolha':FN+'glamping-bolha-ofuro.jpg','cred-arco':FL+'IMG_1907.jpg','cred-piscina':FL+'IMG_1916.jpg',
'futuro-sauna':FN+'sauna.jpg','futuro-ofuro':FN+'ofuro.jpg','futuro-massagem':FN+'massagem-spa.jpg','socio-poente':R+'docs/assets/store/noturna.webp','cta-piscina':FN+'piscina-circular-floresta.jpg'}
os.makedirs(os.path.join(os.path.dirname(__file__),'img'),exist_ok=True)
for k,v in src.items():
    im=Image.open(v).convert('RGB');im.thumbnail((1400,1400));im.save(os.path.join(os.path.dirname(__file__),'img',k+'.jpg'),quality=82)
