"""Additionsgeschichten bauen: python3 build.py -> ../../additionsgeschichten/index.html (Bilder vorher: cd zeichnen; python3 teile.py)"""
import base64,json,glob,os,segno  # pip install segno
os.chdir(os.path.dirname(os.path.abspath(__file__)))
b=lambda f:base64.b64encode(open(f,'rb').read()).decode()
img={os.path.basename(f)[:-5]:'data:image/webp;base64,'+b(f) for f in sorted(glob.glob('bilder/*.webp'))}
s=open('additionsgeschichten_src.html').read()
ZIEL='https://schulelg.github.io/additionsgeschichten/#spiele'
qr=segno.make(ZIEL,error='m',micro=False).svg_inline(border=2,dark='#000',light='#fff',omitsize=True)
s=s.replace('__QR__',qr).replace('__FONT__',b('../deutsch/grund.woff2')).replace('__ELKE__','data:image/png;base64,'+b('../elke/elke.png')).replace('__IMG__',json.dumps(img))
os.makedirs('../../additionsgeschichten',exist_ok=True)
open('../../additionsgeschichten/index.html','w').write(s);print(len(s)//1024,'KB')
