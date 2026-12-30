"""Malstil A: Flächen mit weichem Volumen, farbiger Kontur, Papierkorn. viewBox 0 0 200 200"""
import math,colorsys
_n=0
def nid():
    global _n;_n+=1;return f'i{_n}'
def _rgb(h):
    h=h.lstrip('#');h=h if len(h)>3 else ''.join(x*2 for x in h)
    return [int(h[i:i+2],16)/255 for i in (0,2,4)]
def _hex(c):return '#'+''.join(f'{max(0,min(255,round(v*255))):02x}' for v in c)
def mixc(a,b,t):A,B=_rgb(a),_rgb(b);return _hex([x+(y-x)*t for x,y in zip(A,B)])
def hi(c):return mixc(c,'#fff4d8',.5)
def lo(c):return mixc(c,'#4a1f3a',.38)
def ln(c):return mixc(c,'#2e1620',.68)
def P(d,c,w=3,line=None,h=None,l=None,inner='',edge=.5,t=''):
    """Fläche mit Verlauf, Randschatten und Kontur; inner = Muster, das beschnitten wird"""
    a,b=nid(),nid();h=h or hi(c);l=l or lo(c);line=line or ln(c)
    s=f'stroke="{line}" stroke-width="{w}" stroke-linejoin="round" stroke-linecap="round"' if w else ''
    return (f'<g {t}><defs><radialGradient id="{a}" cx=".36" cy=".26" r=".9"><stop offset="0" stop-color="{h}"/><stop offset=".45" stop-color="{c}"/><stop offset="1" stop-color="{l}"/></radialGradient><clipPath id="{b}"><path d="{d}"/></clipPath></defs>'
     f'<path d="{d}" fill="url(#{a})"/><g clip-path="url(#{b})">{inner}<path d="{d}" fill="none" stroke="{l}" stroke-width="13" opacity="{edge}" filter="url(#bl)"/></g><path d="{d}" fill="none" {s}/></g>')
def E(cx,cy,rx,ry=None,rot=0):
    ry=ry or rx;a=math.radians(rot);x,y=rx*math.cos(a),rx*math.sin(a)
    return f'M{cx-x:.1f} {cy-y:.1f}A{rx} {ry} {rot} 1 1 {cx+x:.1f} {cy+y:.1f}A{rx} {ry} {rot} 1 1 {cx-x:.1f} {cy-y:.1f}Z'
def RR(x,y,w,h,r):return f'M{x+r} {y}H{x+w-r}Q{x+w} {y} {x+w} {y+r}V{y+h-r}Q{x+w} {y+h} {x+w-r} {y+h}H{x+r}Q{x} {y+h} {x} {y+h-r}V{y+r}Q{x} {y} {x+r} {y}Z'
def poly(p,r):
    o='';n=len(p)
    for i in range(n):
        a,b,c=p[i-1],p[i],p[(i+1)%n]
        def tow(q):
            L=math.dist(b,q);k=min(r/L,.5);return b[0]+(q[0]-b[0])*k,b[1]+(q[1]-b[1])*k
        s,e=tow(a),tow(c);o+=f'{"L" if i else "M"}{s[0]:.1f} {s[1]:.1f}Q{b[0]:.1f} {b[1]:.1f} {e[0]:.1f} {e[1]:.1f}'
    return o+'Z'
def star(cx,cy,R,r,n=5,rd=8,rot=-90):
    return poly([(cx+(R if i%2==0 else r)*math.cos(math.radians(rot+i*180/n)),cy+(R if i%2==0 else r)*math.sin(math.radians(rot+i*180/n))) for i in range(2*n)],rd)
def S(d,c='#4a2b26',w=3,o=1,x=''):return f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" opacity="{o}" {x}/>'
def F(d,c,o=1,x=''):return f'<path d="{d}" fill="{c}" opacity="{o}" {x}/>'
def eye(x,y,r=6):return F(E(x,y,r*.88,r),'#33201d')+F(E(x-r*.3,y-r*.36,r*.36),'#fff')+F(E(x+r*.3,y+r*.4,r*.16),'#fff',.8)
def cheek(x,y,r=8,c='#ee6f62'):return F(E(x,y,r,r*.72),c,.5,'filter="url(#bs)"')
def shadow(cx,cy,rx,ry=7):return F(E(cx,cy,rx,ry),'#6d83a8',.3,'filter="url(#bs)"')
def shine(cx,cy,rx,ry,rot=-30,o=.6):return F(E(cx,cy,rx,ry,rot),'#fff',o,'filter="url(#b1)"')
def glow(cx,cy,r,c='#ffd867',o=.6):
    a=nid();return f'<radialGradient id="{a}"><stop offset="0" stop-color="{c}" stop-opacity="{o}"/><stop offset="1" stop-color="{c}" stop-opacity="0"/></radialGradient><circle cx="{cx}" cy="{cy}" r="{r}" fill="url(#{a})"/>'
def snowcap(d):return P(d,'#f4f9ff',2.5,line='#9db4d2',h='#ffffff',l='#b9cfe9',edge=.35)
DEFS='''<defs><filter id="paint" x="-5%" y="-5%" width="110%" height="110%"><feTurbulence type="fractalNoise" baseFrequency=".035" numOctaves="2" seed="4" result="w"/><feDisplacementMap in="SourceGraphic" in2="w" scale="2.6" result="d"/><feTurbulence type="fractalNoise" baseFrequency=".8 .55" numOctaves="2" seed="8" result="g"/><feColorMatrix in="g" type="matrix" values="0 0 0 0 .3  0 0 0 0 .15  0 0 0 0 .15  0 0 0 -1.6 .95" result="gr"/><feComposite in="gr" in2="d" operator="in" result="gg"/><feComponentTransfer in="gg" result="g2"><feFuncA type="linear" slope=".22"/></feComponentTransfer><feMerge><feMergeNode in="d"/><feMergeNode in="g2"/></feMerge></filter>
<filter id="bl" x="-30%" y="-30%" width="160%" height="160%"><feGaussianBlur stdDeviation="5"/></filter><filter id="bs" x="-60%" y="-60%" width="220%" height="220%"><feGaussianBlur stdDeviation="2.6"/></filter><filter id="b1" x="-60%" y="-60%" width="220%" height="220%"><feGaussianBlur stdDeviation="1.3"/></filter></defs>'''
def SVG(body,vb='0 0 200 200',w=400,h=400):return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb}" width="{w}" height="{h}">{DEFS}<g filter="url(#paint)">{body}</g></svg>'
def twig(x,y,L,rot,c='#3f7d5a'):
    n=''.join(S(f'M{i} 0L{i+9} {-11 if k else 11}',mixc(c,'#1d4a3a',.35 if (i//6)%2 else 0),3.4) for i in range(2,L,6) for k in (0,1))
    return f'<g transform="translate({x} {y}) rotate({rot})">{n}{S(f"M0 0H{L+6}","#6b4a38",2.6)}</g>'
def bow(x,y,s,c='#d4463d'):
    return f'<g transform="translate({x} {y}) scale({s})">'+P('M-4 4C-14 20 -24 30 -34 38L-20 40L-16 50C-6 36 2 20 4 6Z',c)+P('M4 4C14 20 24 30 34 38L20 40L16 50C6 36 -2 20 -4 6Z',c)+P('M0 0C-14 -26 -44 -30 -46 -8C-47 14 -20 16 0 2Z',c,inner=F('M-6 0C-18 -14 -34 -14 -36 -4C-34 6 -18 6 -6 0Z',lo(c),.7))+P('M0 0C14 -26 44 -30 46 -8C47 14 20 16 0 2Z',c,inner=F('M6 0C18 -14 34 -14 36 -4C34 6 18 6 6 0Z',lo(c),.7))+P(RR(-10,-10,20,20,8),c)+'</g>'
