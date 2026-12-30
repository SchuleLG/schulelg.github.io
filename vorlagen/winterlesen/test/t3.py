import os
SEITE=os.path.abspath(os.path.dirname(os.path.abspath(__file__))+'/../../../winter/index.html')
import asyncio,re
from playwright.async_api import async_playwright
SEL='#stage .opt:not(.used):not(.sel), #stage .letters button:not(.lit), #stage .sent:not(.sel), #stage .picopts button:not(.sel), #stage .txtopts button:not(.sel), #stage .fish'
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
        pg=await b.new_page(viewport={'width':1180,'height':860})
        errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
        await pg.goto('file://'+SEITE+'');await pg.wait_for_timeout(300)
        lv={1:['anlaut','fangen1','leuchter','geschenke','finden'],2:['anfang','silbebild','fangen2','memory'],3:['bauen','angeln','blitz','wortbild','zaehlen'],4:['satzbild','stimmt','ordnen'],5:['g1','g2','g3','g4']}
        bad=[]
        for n,games in lv.items():
            for g in games:
                await pg.evaluate("location.hash=''");await pg.wait_for_timeout(50)
                await pg.evaluate(f"location.hash='s{n}/{g}'");await pg.wait_for_timeout(250)
                shot=False
                for r in range(8):
                    if await pg.evaluate("!document.getElementById('end').hidden"): break
                    for _ in range(200):
                        if await pg.query_selector('#nx'): break
                        if not shot and g in ('geschenke','memory','bauen','angeln','blitz'):
                            await pg.wait_for_timeout(300);await pg.screenshot(path=f'n_{g}.png');shot=True
                        if g.startswith('fangen'):
                            for bl in await pg.query_selector_all('.ball[data-ok="1"]:not(.hit)'): await bl.dispatch_event('pointerdown')
                            await pg.wait_for_timeout(300);continue
                        if g=='geschenke':
                            for gf in await pg.query_selector_all('.gift'):
                                if await pg.query_selector('#nx'): break
                                await gf.click();await pg.wait_for_timeout(500)
                            continue
                        if g=='memory':
                            # Karten auslesen über interne Zuordnung: alle Paare per Bruteforce mit Wartezeit
                            cards=await pg.query_selector_all('.card:not(.done)')
                            if not cards: await pg.wait_for_timeout(500);continue
                            await cards[0].click();await pg.wait_for_timeout(50)
                            for c in cards[1:]:
                                await c.click();await pg.wait_for_timeout(80)
                                if 'done' in (await cards[0].get_attribute('class')): break
                                await pg.wait_for_timeout(1150);await cards[0].click();await pg.wait_for_timeout(50)
                            continue
                        btns=await pg.query_selector_all(SEL)
                        if not btns: await pg.wait_for_timeout(300);continue
                        for bt in btns:
                            if await pg.query_selector('#nx'): break
                            try: await (bt.dispatch_event('click') if g=='angeln' else bt.click(timeout=800))
                            except: pass
                        await pg.wait_for_timeout(100)
                    nx=await pg.query_selector('#nx')
                    if not nx: bad.append((g,r,'stuck'));await pg.screenshot(path=f'stuck_{g}.png');break
                    if g=='bauen' and r==0: await pg.screenshot(path='n_zug_win.png')
                    await nx.click();await pg.wait_for_timeout(80)
                if not await pg.evaluate("!document.getElementById('end').hidden"): bad.append((g,'noend'))
        await pg.evaluate("location.hash='album'");await pg.wait_for_timeout(300);await pg.screenshot(path='n_album.png')
        print('bad',bad,'errs',errs);await b.close()
asyncio.run(main())
