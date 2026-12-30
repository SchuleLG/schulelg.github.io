"""Winterlesen bauen: zuerst zeichnen (cd zeichnen; python3 grid.py; python3 teile.py), dann python3 build.py -> ../../winter/index.html"""
import sys,base64,json,glob,os
os.chdir(os.path.dirname(os.path.abspath(__file__)));sys.path.insert(0,'../deutsch')
import common
u=lambda f:'data:image/webp;base64,'+base64.b64encode(open(f,'rb').read()).decode()
common.PICS={os.path.basename(f)[:-5]:u(f) for f in sorted(glob.glob('bilder/*.webp'))}
common.ELKE=u('elke_hat.webp')
teile={os.path.basename(f)[:-5]:u(f) for f in glob.glob('szenen/*.webp')}
CSSB=['see','gleis','feld','tag','waggon','rad','haube','ball','karte']
bild=';'.join(f'--b-{k}:url({teile[k]})' for k in CSSB)
js={k:v for k,v in teile.items() if k not in CSSB or k in('ball','karte')}
HOME='<svg viewBox="0 0 24 24"><path d="M3 11l9-8 9 8M6 9v11h12V9" fill="none" stroke="#3b2a14" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/></svg>'
s=open('winter_src.html').read().replace('__HOMEICON__',HOME).replace('__BILDER__',bild).replace('__TEILE__',json.dumps(js))
open('_tmp.html','w').write(s);common.build('_tmp.html','../../winter/index.html');os.remove('_tmp.html')
