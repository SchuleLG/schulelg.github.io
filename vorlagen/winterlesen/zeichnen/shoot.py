import sys,math
from mal import SVG
from playwright.sync_api import sync_playwright
def shoot(items,outdir,q=84):
    """items: {name:(svg,w,h)} -> webp mit Transparenz"""
    import io,os
    from PIL import Image
    os.makedirs(outdir,exist_ok=True)
    with sync_playwright() as p:
        b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--disable-background-networking']);pg=b.new_page(viewport={'width':1700,'height':1100})
        for k,(s,w,h) in items.items():
            pg.set_content(f'<style>body{{margin:0;background:transparent}}svg{{display:block}}</style>{s}')
            im=Image.open(io.BytesIO(pg.screenshot(omit_background=True,clip=dict(x=0,y=0,width=w,height=h))))
            im.save(f'{outdir}/{k}.webp',quality=q,method=6,alpha_quality=90)
        b.close()
