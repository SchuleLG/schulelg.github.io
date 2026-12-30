import os
SEITE=os.path.abspath(os.path.dirname(os.path.abspath(__file__))+'/../../../winter/index.html')
import sys
from playwright.sync_api import sync_playwright
from PIL import Image
G=['','s1','s3','s1/anlaut','s1/fangen1','s1/geschenke','s1/finden','s2/silbebild','s2/memory','s3/bauen','s3/angeln','s3/blitz','s3/zaehlen','s4/satzbild','s4/ordnen','s5/g1','album']
VP={'t':(1180,820),'m':(390,780),'p':(820,1180)}
sel=sys.argv[2].split(',') if len(sys.argv)>2 else G
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    v=sys.argv[1];w,h=VP[v];pg=b.new_page(viewport={'width':w,'height':h});pg.on('pageerror',lambda e:print('ERR',e))
    pg.goto('file://'+SEITE+'');pg.evaluate("localStorage.setItem('winterlesen-v1',JSON.stringify({anlaut:1,fangen1:1,geschenke:1,bauen:1,angeln:1,memory:1,g2:1,satzbild:1}))");pg.reload()
    ims=[]
    for g in sel:
        pg.evaluate(f"location.hash='{g}'");pg.wait_for_timeout(5000 if 'fangen' in g else 700)
        if 'memory' in g:
            for c in pg.query_selector_all('.card')[:2]:c.click()
        sh=pg.evaluate("document.documentElement.scrollHeight");
        if sh>h+4:print(g,'scroll',sh)
        pg.screenshot(path='tmp.png');ims.append(Image.open('tmp.png').convert('RGB').copy())
    b.close()
n=len(ims);cols={'t':3,'m':6,'p':4}[v];sc={'t':.55,'m':.75,'p':.5}[v];W,H=int(w*sc),int(h*sc)
im=Image.new('RGB',(cols*(W+6),-(-n//cols)*(H+6)),'#444')
for i,a in enumerate(ims):im.paste(a.resize((W,H),Image.LANCZOS),(i%cols*(W+6),i//cols*(H+6)))
im.save(f'schau_{v}.png')
