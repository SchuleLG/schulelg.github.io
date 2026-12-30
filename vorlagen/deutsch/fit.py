"""Macht eine Tafelseite bildschirmfest: feste 1600x900-Bühne, die auf jedes Display skaliert wird.
Aufruf: python3 fit.py datei.html [weitere ...]"""
import re, sys

W, H = 1600, 900

HEAD = f'''<style id="fit-css">
html,body{{margin:0!important;padding:0!important;width:100%!important;height:100%!important;overflow:hidden!important}}
#fit{{position:fixed!important;left:50%;top:50%;width:{W}px;height:{H}px;transform-origin:50% 50%;overflow:hidden;box-sizing:border-box}}
</style>
<script id="fit-js">
(function(){{
  var W={W},H={H},g=Element.prototype.getBoundingClientRect;
  // Koordinaten innerhalb der Bühne in Bühnen-Pixeln liefern (unabhängig von der Skalierung)
  Element.prototype.getBoundingClientRect=function(){{
    var r=g.call(this),f=document.getElementById('fit');
    if(!f||this===f||!f.contains(this))return r;
    var fr=g.call(f),s=fr.width/W||1;
    return new DOMRect((r.left-fr.left)/s,(r.top-fr.top)/s,r.width/s,r.height/s);
  }};
  function fit(){{
    var f=document.getElementById('fit');if(!f)return;
    var vw=window.innerWidth,vh=window.innerHeight;
    if(window.visualViewport){{vw=visualViewport.width;vh=visualViewport.height;}}
    var s=Math.min(vw/W,vh/H);
    f.style.transform='translate(-50%,-50%) scale('+s+')';
  }}
  window.addEventListener('resize',fit);
  if(window.visualViewport)visualViewport.addEventListener('resize',fit);
  document.addEventListener('DOMContentLoaded',fit);
  window.__fit=fit;
}})();
</script>
'''


def convert(html, extra_css=''):
    if 'id="fit-js"' in html:
        return html, False
    # base64-Daten (Schriften, Bilder) schützen
    store = []
    def keep(m):
        store.append(m.group(0)); return f'\x00{len(store)-1}\x00'
    html = re.sub(r'base64,[A-Za-z0-9+/=]+', keep, html)
    # Viewport-Einheiten -> feste Bühnen-Pixel
    def unit(m):
        v = float(m.group(1)); u = m.group(2)
        base = {'vw': W, 'vh': H, 'vmin': min(W, H), 'vmax': max(W, H)}[u]
        px = v * base / 100
        return f'{px:g}px'
    html = re.sub(r'(?<![\w#.\-])(\d*\.?\d+)(vw|vh|vmin|vmax)\b', unit, html)
    html = re.sub(r'\bsvh\b|\bdvh\b', 'vh', html)
    # Fenstergröße in Skripten -> Bühnengröße
    html = re.sub(r'\b(window\.)?innerWidth\b', str(W), html)
    html = re.sub(r'\b(window\.)?innerHeight\b', str(H), html)
    # Bühne einbauen
    html = html.replace('</head>', HEAD + (f'<style>{extra_css}</style>' if extra_css else '') + '</head>', 1)
    html = re.sub(r'(<body[^>]*>)', r'\1\n<div id="fit">', html, count=1)
    html = html.replace('</body>', '</div>\n<script>window.__fit&&window.__fit();</script>\n</body>', 1)
    html = re.sub(r'\x00(\d+)\x00', lambda m: store[int(m.group(1))], html)
    return html, True


if __name__ == '__main__':
    extra = {'spiegeln': '#fit{padding:0 16px}', 'schlagwortsuche': ''}
    for p in sys.argv[1:]:
        css = next((v for k, v in extra.items() if k in p), '')
        s = open(p, encoding='utf-8').read()
        out, changed = convert(s, css)
        open(p, 'w', encoding='utf-8').write(out)
        print(p, 'umgebaut' if changed else 'schon angepasst')
