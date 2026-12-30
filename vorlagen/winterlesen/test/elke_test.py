import os
SEITE=os.path.abspath(os.path.dirname(os.path.abspath(__file__))+'/../../../winter/index.html')
from playwright.sync_api import sync_playwright
from PIL import Image
o=[]
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for vw,vh in((1180,820),(820,1180),(390,780)):
        c=b.new_context(viewport={'width':vw,'height':vh},has_touch=True);g=c.new_page();g.on('pageerror',lambda e:print('ERR',e))
        if vw==820:g.clock.set_fixed_time('2027-01-02T10:00:00')
        g.goto('file://'+SEITE+'');g.wait_for_timeout(400);print(g.inner_text('#gruss'))
        seen=[];texts=[];print([round(e.bounding_box()['height']) for e in g.query_selector_all('.step')],g.evaluate('document.documentElement.scrollHeight'))
        def shot():g.screenshot(path='tmp.png');o.append(Image.open('tmp.png').convert('RGB').copy())
        for n in range(1,33):
            g.click('#elke')
            if n%10==0:
                if n==10:g.wait_for_timeout(1300);shot()
                g.wait_for_function("!document.querySelector('.flug')");g.wait_for_timeout(300);t=g.inner_text('.sagt')
                assert 'Hui' in t,t
                if n==10:shot()
                continue
            t=' '.join(g.inner_text('.sagt').split());seen.append(t)
            q=g.evaluate("(()=>{const r=document.querySelector('.sagt').getBoundingClientRect();return [r.left,r.top,r.right]})()")
            if q[0]<0 or q[1]<0 or q[2]>vw:print('raus',vw,t,q)
            if 'Mütze' in t and not texts:g.wait_for_timeout(350);shot();texts=[1]
        print(sorted(set(x[:14] for x in seen)) if len(set(seen))>15 else '',len(set(seen)),'Sprüche',any(a==b for a,b in zip(seen,seen[1:])))
        g.mouse.click(5,5);g.wait_for_timeout(300);assert not g.query_selector('.sagt.on')
        g.click('.step >> nth=0');g.wait_for_timeout(200);print(g.evaluate('location.hash'))
    b.close()
im=Image.new('RGB',(3*620,430+890+0),'#444')
for i,a in enumerate(o):
    if i<3:a=a.resize((612,425));im.paste(a,(i*620,0))
    elif i<6:a=a.resize((420,604));im.paste(a,((i-3)*310 if 0 else (i-3)*425,440))
    else:a=a.resize((190,380));im.paste(a,(1280+(i-6)*194,440))
im.save('elke_test.png')
