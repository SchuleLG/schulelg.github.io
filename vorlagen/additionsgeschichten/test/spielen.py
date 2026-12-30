"""Spielt alles durch und macht Bilder: python3 spielen.py t|b|p|m"""
import os,sys
from playwright.sync_api import sync_playwright
from PIL import Image
S='file://'+os.path.abspath(os.path.dirname(os.path.abspath(__file__))+'/../../../additionsgeschichten/index.html')
VP={'t':(1180,820),'b':(1920,1080),'p':(820,1180),'m':(390,780),'k':(1080,700)}
v=sys.argv[1];w,h=VP[v];ims=[]
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--disable-background-networking']);pg=b.new_page(viewport={'width':w,'height':h})
    pg.on('pageerror',lambda e:print('FEHLER',e))
    def shot(n):
        o=pg.evaluate("[app.scrollHeight-app.clientHeight,app.scrollWidth-app.clientWidth]")
        if o[0]>2 or o[1]>2:print('scrollt',n,o)
        pg.screenshot(path='/tmp/x.png');ims.append(Image.open('/tmp/x.png').convert('RGB'))
    W=pg.wait_for_timeout
    pg.goto(S);W(900);shot('start');pg.click('.qr') if v!='m' else 0;W(200);shot('qr');pg.keyboard.press('Escape');pg.evaluate("document.querySelector('.dlg')?.click()")
    pg.click('.link');W(500);shot('spiele');pg.click('.link');W(500)
    for i in range(6):
        pg.click('#weiter');W(3200 if i==3 else 2300 if i==1 else 900)
        if i in(1,3,4,5):shot(f't{i+1}')
    for s,a,c in ((1,1,9),(2,5,5),(0,1,9),(1,2,2),(2,1,3)):
        pg.click(f'.thumb >> nth={s}');pg.evaluate(f"T.g=gesch(SN[{s}],{a},{c});T.satz=true;tafel()");W(300)
        for i in range(5):pg.click('#weiter');W(4500 if i==3 else 2400 if i==1 else 250);(i in(1,) or (i==4 and c!=2)) and shot(f'{s}{i}')
    pg.click('[aria-label=Einstellungen]');W(200);shot('dlg');pg.click('.dlg .big')
    # Antippen an der Tafel
    pg.evaluate("T.g=gesch('bus',3,2);tafel()")
    for i in range(3):pg.click('#weiter');W(2200)
    for i in range(2):pg.click('.in>.obj');W(1300)
    print('Antippen:',pg.inner_text('#weiter'))
    pg.click('.link');W(300);pg.click('.wk >> nth=0');W(400);shot('erk0')
    for i in range(3):pg.click(f'.ra >> nth={i}');W(700)
    shot('erk3');W(3400);pg.click('.bub + .big')
    for n in range(6):
        W(500);shot(f'auf{n}')
        art,s,f=(pg.evaluate(f"PLAN[{n}]")+[None])[:3]
        # Falsch probieren, dann richtig (Ausprobieren aller Reihenfolgen)
        ok=False
        for versuch in range(4):
            if art=='ord' and versuch==0:
                L=pg.query_selector_all('.tray .karte')
            elif art=='ord':
                L=sorted(pg.query_selector_all('.tray .karte'),key=lambda e:e.evaluate("e=>e.querySelector('.in>.obj')?50:e.querySelectorAll('.obj').length*(e.querySelectorAll('.obj').length>window._mx?1:1)"))
                if len(L)==3:L=[L[0],L[2],L[1]]
                elif len(L)==2:
                    fr=pg.evaluate("[...document.querySelectorAll('.ra')].map((r,i)=>r.querySelector('.karte')?-1:i).filter(i=>i>=0)")
                    if fr==[0,2]or fr==[0,1]:pass
                    else:L=L[::-1]
            else:L=[pg.query_selector_all('.tray .karte')[versuch]]
            for e in L:e.click(force=True);W(80)
            W(1700)
            if pg.query_selector('.pad'):ok=True;break
        assert ok,n
        z=[len(x) for x in pg.evaluate("[...document.querySelectorAll('.ra')].map(r=>[...r.querySelectorAll('.obj')].map(x=>1))")]
        assert z[0]+z[1]==z[2],z
        if n==0:
            pg.click(f'.pad button >> nth={z[0]%10}');W(z[0]*430+700)
            shot('falsch')
        for q in z:pg.click(f'.pad button >> nth={q-1}');W(250)
        W(900);shot(f'fertig{n}') if n in(0,2,4) else 0
        pg.click('.elz .big')
    W(900);shot('ende');pg.click('.elz .big');W(500);shot('werk')
    for s in range(3):
        pg.evaluate("werkstatt()");pg.click(f'.wk >> nth={s}');W(300)
        if s==0:shot('leer')
        def zieh(k,x,y):
            r=pg.locator('.vorrat .obj').nth(k).bounding_box();t=pg.locator('.st').bounding_box()
            pg.mouse.move(r['x']+r['width']/2,r['y']+r['height']/2);pg.mouse.down();pg.mouse.move(t['x']+t['width']*x,t['y']+t['height']*y,steps=6);pg.mouse.up();W(120)
        for k in (0,3,5,8):zieh(k,.3,.5)
        W(400);shot('erst') if s!=1 else 0
        pg.click('.reihe .big');W(200)
        for k in (1,2,4):zieh(k,.8,.7)
        W(300);shot('dazu');pg.click('.reihe .big');W(300)
        pg.click('.reihe .big >> nth=0');W(5000);s==2 and shot('erz');W(7500)
        pg.click('.reihe .big >> nth=1');W(400);s==1 and shot('rate')
        for q in (4,3,7):pg.click(f'.pad button >> nth={q-1}');W(250)
        W(900);s==0 and shot('gesch');pg.click('.elz .big')
    pg.evaluate("location.hash='buch'");W(400);shot('buch');b.close()
c={'t':5,'b':5,'p':8,'m':12,'k':5}[v];sc=400/w if v in'tbk' else 240/w if v=='p' else 170/w;ww,hh=int(w*sc),int(h*sc)
im=Image.new('RGB',(c*(ww+5),-(-len(ims)//c)*(hh+5)),'#333')
for i,a in enumerate(ims):im.paste(a.resize((ww,hh),Image.LANCZOS),(i%c*(ww+5),i//c*(hh+5)));a.save(f'/tmp/{v}{i:02}.png')
im.save(f'/tmp/schau_{v}.png');print(len(ims),'Bilder')
