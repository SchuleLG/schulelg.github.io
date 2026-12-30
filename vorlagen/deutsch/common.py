import base64, json, re, os
HIER=os.path.dirname(os.path.abspath(__file__))+'/'
from pics import svg, IGEL, ANANAS, ESEL, OMA, UHU
from pics2 import NASE, SOFA, LAMA, MELONE, INSEL, LIMO, UFO, OFEN, SALAMI
from pics3 import SONNE, BANANE, TOMATE, KAMEL
PICS={k:svg(v) for k,v in dict(Nase=NASE,Sonne=SONNE,Banane=BANANE,Sofa=SOFA,Lama=LAMA,Igel=IGEL,Ananas=ANANAS,Melone=MELONE,Insel=INSEL,
 Oma=OMA,Esel=ESEL,Uhu=UHU,Ofen=OFEN,Ufo=UFO,Limo=LIMO,Salami=SALAMI,Tomate=TOMATE,Kamel=KAMEL).items()}
FONT=base64.b64encode(open(HIER+'grund.woff2','rb').read()).decode()
ELKE='data:image/webp;base64,'+base64.b64encode(open(HIER+'elke.webp','rb').read()).decode()
CSS=re.search(r'<style>\n(.*?)</style>',open(HIER+'uebung_src.html').read(),re.S).group(1)
def build(src,dst):
    s=open(src).read().replace('__CSS__',CSS)
    s=s.replace('__FONT__',FONT).replace('__ELKE__',ELKE).replace('__PICS__',json.dumps(PICS,ensure_ascii=False))
    assert '__' not in re.sub(r'base64,[^"\)]+','',s).replace('__proto__',''), 'placeholder left'
    open(dst,'w').write(s); print(dst,len(s))
