"""Bilder der Additionsgeschichten: python3 teile.py -> ../bilder/*.webp (Malstil aus ../../winterlesen/zeichnen)"""
import sys,os,random,math
HIER=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,HIER+'/../../winterlesen/zeichnen')
from mal import *
T={}
def add(n,body,vb,w,h):T[n]=(SVG(body,vb,w,h),w,h)
Y='#f5bf3f';R='#d9584c';B='#5b97cf';G='#5a9e62'
# ---------- Kinder (Vorderansicht, 160 x 280)
def kind(haut,haar,stil,hemd,hose,ruck,wink=0):
    h=hi(haar);o=shadow(80,270,46,6)
    if ruck:o+=P(RR(38,116,84,74,22),ruck,2.8)
    if stil=='lang':o+=P('M38 60C30 100 32 130 40 148Q80 160 120 148C128 130 130 100 122 60Z',haar,3)
    if stil=='zopf':
        for s in (1,-1):o+=f'<g transform="translate({80} 0) scale({s} 1)">'+P('M34 66C58 62 66 86 58 112C54 122 46 122 44 114C46 98 42 88 32 84Z',haar,2.8)+P(E(40,72,6,7),R if hemd!=R else Y,2)+'</g>'
    if stil=='dutt':o+=P(E(80,20,19,16),haar,2.8)
    if stil=='afro':
        pts=[(80+51*math.cos(math.radians(a)),58+46*math.sin(math.radians(a))) for a in range(150,392,22)]
        o+=''.join(P(E(x,y,15),haar,2.6) for x,y in pts)+F(E(80,56,50,44),haar)
    for x in (54,84):o+=P(RR(x,192,23,66,8),hose,2.8)
    o+=P('M46 262C46 252 60 250 76 254L77 270H48Q44 268 46 262Z','#7a4a3a',2.6)+P('M114 262C114 252 100 250 84 254L83 270H112Q116 268 114 262Z','#7a4a3a',2.6)
    o+=P(E(37,188,9,10),haut,2.4)
    if wink:o+=P(E(136,102,9.5,10.5),haut,2.4)
    else:o+=P(E(123,188,9,10),haut,2.4)
    o+=P('M56 118C40 124 32 150 28 178Q36 188 48 184C52 164 56 150 62 142Z',hemd,2.8)
    o+=P('M104 118C116 126 122 122 128 108L144 114C140 142 122 156 104 148Z',hemd,2.8) if wink else P('M104 118C120 124 128 150 132 178Q124 188 112 184C108 164 104 150 98 142Z',hemd,2.8)
    o+=P('M54 116Q80 106 106 116C112 142 114 172 114 202Q80 212 46 202C46 172 48 142 54 116Z',hemd,3,inner=S('M40 188Q80 200 120 188',hi(hemd),7,.75))
    if ruck:o+=S('M62 114C58 134 58 150 60 170M98 114C102 134 102 150 100 170',ln(ruck),9)+S('M62 114C58 134 58 150 60 170M98 114C102 134 102 150 100 170',ruck,5.5)
    o+=P(E(39,72,8,10),haut,2.4)+P(E(121,72,8,10),haut,2.4)+P(E(80,68,41,40),haut,3)
    if stil=='kurz':o+=P('M38 66C32 28 58 16 82 18C112 18 128 38 122 66C118 56 112 48 104 44C92 54 66 54 52 46C46 52 42 58 38 66Z',haar,2.8,inner=S('M60 26Q70 38 64 48M92 22Q88 34 98 44',lo(haar),2.4,.6))
    if stil=='igel':o+=P('M38 64C34 50 38 38 44 34L42 22L56 26L60 12L72 20L82 8L92 20L106 14L106 28L120 28L116 40C122 48 124 56 122 64C114 48 100 46 80 46C60 46 46 48 38 64Z',haar,2.8)
    if stil in('lang','zopf','dutt'):o+=P('M37 72C30 30 58 20 80 20C104 20 130 30 123 72C120 56 108 46 88 36C76 50 52 54 37 72Z',haar,2.8,inner=S('M84 24Q68 42 48 54M92 28Q108 40 116 54',lo(haar),2.4,.55))
    if stil=='afro':o+=P('M40 62C40 36 58 26 80 26C102 26 120 36 120 62C112 50 98 44 80 44C62 44 48 50 40 62Z',haar,0)
    if stil=='muetze':o+=S('M40 66Q42 58 50 56M120 66Q118 58 110 56',haar,8)+P('M40 54C38 20 60 8 80 8C100 8 122 20 120 54Z',B if hemd!=B else R,2.8)+P(RR(34,44,92,16,8),'#fff1d2',2.6,line='#a5702a')+P(E(80,8,10,9),'#fff1d2',2.4,line='#a5702a')
    o+=eye(65,74,5.4)+eye(95,74,5.4)+cheek(55,87,8)+cheek(105,87,8)+S('M77 82Q80 85 83 82',lo(haut),2.4)
    return o+(P('M68 91Q80 95 92 91Q90 103 80 103Q70 103 68 91Z','#a8423d',2.2) if wink else S('M69 92Q80 102 91 92','#8d3f33',3))
H=('#fbd3b0','#e9b083','#b87a50','#8a5638')
KI=[(H[0],'#8f5a34','kurz',G,'#4a6ea3',R,1),(H[3],'#3a2a2c','afro',Y,'#7a5aa0',B,0),(H[0],'#eeb84e','zopf',R,'#4a6ea3',Y,0),(H[1],'#3a2a2c','lang','#9a78c4','#5b7a52',G,1),(H[2],'#2f2326','kurz',B,'#a8713f',Y,0),
 (H[0],'#c9602e','igel','#6fb7b0','#5a5570',B,1),(H[1],'#6b4028','dutt','#ee8fa0','#4a6ea3',G,0),(H[0],'#8f5a34','muetze',R,'#5b7a52',G,0),(H[3],'#2f2326','zopf',G,'#c0694c',Y,1),(H[2],'#4a3028','lang',Y,'#4a6ea3',R,0)]
for i,k in enumerate(KI):add(f'kind{i}',kind(*k),'0 -10 160 290',240,435)
# ---------- Zählbiene, fliegt nach links (nicht Elke!)
def biene():
    fl=lambda t:f'<g transform="{t}">'+P('M0 0C-10 -34 2 -58 22 -60C42 -60 44 -30 26 -10C16 0 6 4 0 0Z','#e6f1fb',2.6,line='#8ea3c6',h='#fff',l='#bcd2ec',inner=S('M4 -4Q14 -30 26 -48M8 -4Q24 -20 34 -34','#9fb4d8',2,.8))+'</g>'
    st=''.join(F(f'M{x} 40Q{x+13} 100 {x} 160H{x+17}Q{x+31} 100 {x+17} 40Z','#5a3a2a') for x in (92,124,154))
    return (fl('translate(118 72) rotate(26)')+P('M176 104L194 110L176 116Z','#5a3a2a',2)+P('M60 104C62 72 96 62 126 64C160 66 182 88 182 108C180 130 154 146 122 146C88 146 60 134 60 104Z',Y,3.2,inner=st)
     +fl('translate(98 76) rotate(-8)')+S('M96 144L92 156M118 146L116 158M140 143L140 155','#5a3a2a',3.6)+S('M42 72C38 56 28 50 20 52M58 68C58 52 50 44 42 44','#5a3a2a',3.4)+F(E(19,52,4.5),'#5a3a2a')+F(E(41,44,4.5),'#5a3a2a')
     +P(E(56,100,35,33),'#f8cf62',3.2)+eye(40,97,5.6)+eye(64,97,5.6)+cheek(34,110,7)+cheek(74,110,7)+S('M42 110Q51 119 61 110','#8d3f33',3))
add('biene',biene(),'8 0 192 170',288,255)
# ---------- Eichel
eichel=(shadow(60,150,30,5)+P('M60 40C92 44 100 70 94 98C88 124 72 138 60 148C48 138 32 124 26 98C20 70 28 44 60 40Z','#c98a45',3,h='#f3c987',l='#8a5426')+shine(44,82,5,16,8,.55)
 +S('M60 22Q60 10 70 6','#6b4a30',7)+P('M16 58C14 32 38 20 60 20C82 20 106 32 104 58C94 68 76 64 60 64C44 64 26 68 16 58Z','#8f6a48',3,inner=''.join(S(f'M{x} {y}q7 7 14 0','#5b3f2a',2.2,.65) for k,y in enumerate((30,40,50)) for x in range(12+(k%2)*7,104,14))))
add('eichel',eichel,'8 0 104 158',156,237)
# ---------- Eichhörnchen, schaut nach links, leere Pfoten
F1='#cf6f3a'
eich=(shadow(96,196,66)+P('M126 184C176 190 204 150 190 106C184 84 196 66 184 46C172 24 136 22 126 48C120 66 138 76 146 66C154 90 140 104 130 122C120 142 116 164 126 184Z',F1,3.4,h='#f0a868',l='#8a3c22',inner=S('M152 44C174 66 170 96 162 118C154 140 146 158 142 178','#f7c48e',8,.5,'filter="url(#bs)"')+S('M184 70Q178 92 178 112M176 140Q166 160 152 172','#8a3c22',2.4,.5))
 +P('M92 104C126 104 142 142 138 168C134 190 116 194 92 194C68 194 50 190 48 168C46 142 60 104 92 104Z',F1,3.2,inner=F(E(84,160,25,34),'#fff1dc',.95))
 +P(E(66,190,23,9),'#dd8850',2.8)+P(E(116,190,23,9),'#dd8850',2.8)
 +P('M52 48C44 26 46 8 50 2C62 10 72 24 74 40Z',F1,2.8,inner=F('M56 44C52 28 52 18 53 14C62 22 66 32 68 42Z','#f3b3a6'))+P('M108 40C110 24 120 10 132 2C136 8 138 26 130 48Z',F1,2.8,inner=F('M114 42C118 30 122 22 128 16C130 26 128 36 125 46Z','#f3b3a6'))
 +P('M90 34C122 34 138 56 136 80C134 104 114 114 90 114C66 114 46 104 44 80C42 56 58 34 90 34Z',F1,3.2,h='#f0a868',inner=F(E(86,102,34,22),'#fff1dc',.95))+eye(70,74,7)+eye(108,74,7)+cheek(58,90,9)+cheek(122,90,9)
 +P('M81 85Q88 81 95 85Q93 93 88 93Q83 93 81 85Z','#7a3d33',2)+S('M88 93V97M88 97Q80 105 74 98M88 97Q96 105 102 98','#7a3a2a',2.8)
 +P('M56 122C44 120 34 126 30 136C36 146 50 146 62 140Z','#dd8850',2.8)+P('M116 124C104 124 96 132 94 142C102 150 116 148 124 140Z','#dd8850',2.8))
add('eichhorn',eich,'20 -6 184 212',322,371)
# ---------- Bus (690 x 460), Fenster 5 + 5 wie im Zehnerfeld
FX=[52+k*106 for k in range(5)];FY=(62,214);FW,FH=94,104
def fenster(x,y):return P(RR(x-6,y-6,FW+12,FH+12,16),'#8a5a2a',2.6,l='#5e3b1c')+P(RR(x,y,FW,FH,11),'#bfe2f2',2.2,line='#5e3b1c',h='#e9f8ff',l='#8fc3de',inner=F(f'M{x+18} {y-4}H{x+40}L{x+8} {y+FH+4}H{x-16}Z','#fff',.35))
def rad(x):return P(E(x,414,43),'#4d434f',3.2,h='#83788a',l='#2a2130')+P(E(x,414,25),'#e8dcc4',2.8,line='#6b5a4a')+P(E(x,414,8),Y,2.2)+''.join(F(E(x+16*math.cos(a),414+16*math.sin(a),2.6),'#6b5a4a') for a in [k*math.pi/3 for k in range(6)])
bus=(F(E(345,452,330,9),'#4c5a78',.35,'filter="url(#bl)"')+P('M46 22Q50 10 70 10H630Q664 10 668 44L672 386Q672 412 648 412H36Q14 412 14 388L18 250Q20 100 46 22Z',Y,4.2,h='#ffe28c',l='#d08a26',edge=.6)
 +P('M18 180Q345 172 670 180L670 200Q345 192 17 200Z','#fff4d8',2.6,line='#a5702a')+P('M14 338H672V360H14Z','#fff4d8',2.6,line='#a5702a')
 +''.join(fenster(x,y) for y in FY for x in FX)
 +P(RR(584,212,72,186,12),'#8a5a2a',3)+P(RR(591,220,27,168,7),'#bfe2f2',2.2,line='#5e3b1c',h='#e9f8ff',l='#8fc3de')+P(RR(622,220,27,168,7),'#bfe2f2',2.2,line='#5e3b1c',h='#e9f8ff',l='#8fc3de')+S('M616 300V326M624 300V326','#fff4d8',4)
 +''.join(P(poly([(x+19*math.cos(math.radians(60*a+30)),y+19*math.sin(math.radians(60*a+30))) for a in range(6)],3),c,2.4) for x,y,c in ((620,82,'#fff0b8'),(603,113,'#f8a93a'),(637,113,'#fff0b8'),(620,143,'#f8a93a')))
 +P(E(34,378,13,11),'#fffbe0',2.8,line='#8f5f1e',l='#ffd867')+P(RR(4,396,40,14,6),'#9aa0ae',2.6)+P(RR(646,396,38,14,6),'#9aa0ae',2.6)
 +P('M106 414C106 356 214 356 214 414Z','#7d5426',2.6)+P('M476 414C476 356 584 356 584 414Z','#7d5426',2.6)+rad(160)+rad(530))
add('bus',bus,'0 0 690 460',1104,736)
# ---------- Szenen 1180 x 560
W,HH=1180,560
def grad(i,*st):return f'<linearGradient id="{i}" x1="0" y1="0" x2="0" y2="1">'+''.join(f'<stop offset="{o}" stop-color="{c}"/>' for o,c in st)+'</linearGradient>'
def hill(d,a,b):
    i=nid();return f'<defs>{grad(i,(0,a),(1,b))}</defs><path d="{d}" fill="url(#{i})"/>'
def sky(a,b,c):
    i=nid();return f'<defs>{grad(i,(0,a),(.6,b),(1,c))}</defs><rect width="{W}" height="{HH}" fill="url(#{i})"/>'
def wolke(x,y,s,o=.9):return f'<g transform="translate({x} {y}) scale({s})" opacity="{o}">'+P('M-70 20C-92 18 -92 -12 -66 -12C-62 -38 -26 -44 -14 -26C0 -50 44 -44 44 -14C74 -18 84 18 58 20Z','#ffffff',2,line='#a9c3de',h='#fff',l='#cfe0f0',edge=.4)+'</g>'
def baum(x,y,s,c='#6fae58',seed=1):
    r=random.Random(seed);b=P('M-10 0C-6 -30 -8 -50 -14 -66L14 -66C8 -50 8 -30 14 0Q0 6 -10 0Z','#8a5f42',3)
    b+=P('M-46 -58C-78 -62 -78 -102 -52 -108C-54 -142 -14 -156 4 -138C30 -152 58 -130 50 -106C78 -98 74 -60 44 -58C28 -44 -28 -44 -46 -58Z',c,3.2,inner=''.join(S(f'M{r.uniform(-60,46):.0f} {r.uniform(-134,-66):.0f}q7 8 14 0',lo(c),2.6,.45) for _ in range(20)))
    return f'<g transform="translate({x} {y}) scale({s})">{b}</g>'
def busch(x,y,s,c='#7fb861'):return f'<g transform="translate({x} {y}) scale({s})">'+P('M-60 0C-74 -26 -46 -42 -34 -32C-26 -56 12 -54 16 -34C34 -46 62 -26 54 0Z',c,3)+'</g>'
def gras(n,y0,y1,seed,c='#4f8a45',w=W):
    r=random.Random(seed);return ''.join(S(f'M{x:.0f} {y:.0f}q-3 -8 -6 -11M{x:.0f} {y:.0f}q1 -10 1 -14M{x:.0f} {y:.0f}q4 -7 8 -9',c,2.2,.6) for x,y in ((r.uniform(0,w),r.uniform(y0,y1)) for _ in range(n)))
def haus(x,y,s,w='#f3dcb4',d='#c5614c'):
    return f'<g transform="translate({x} {y}) scale({s})">'+P(RR(-44,-62,88,64,3),w,2.8,line='#8a6040')+P(poly([(-58,-58),(0,-108),(58,-58)],6),d,3)+''.join(P(RR(a,-46,20,20,3),'#bfe2f2',2.2,line='#8a6040') for a in (-32,12))+P(RR(-9,-32,18,34,4),'#8a5a3c',2.4)+'</g>'
def scene(n,body):T[n]=(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {HH}" width="1770" height="840">{DEFS}{body}</svg>',1770,840)
pf='<g filter="url(#paint)">'
schild=S('M1142 470V214','#6b7280',9)+S('M1141 470V214','#b8bfcc',4)+P(E(1142,190,30),'#f7d34a',4,line='#3f7d4e')+S('M1133 176V204M1151 176V204M1133 190H1151','#3f7d4e',5.5)
scene('strasse',sky('#8fcbee','#cfeaf6','#fdf0d8')+pf+wolke(180,60,.8)+wolke(820,70,1)+wolke(1060,110,.6)
 +hill('M0 330Q220 240 480 300T1180 270V560H0Z','#b5d68c','#94c072')+haus(790,318,.9)+haus(900,312,.75,'#e8e0ee','#7a6aa8')+baum(980,322,.8)+baum(716,326,.7,'#86bb5e',3)+baum(1096,330,1,'#6fae58',4)+baum(40,330,.9,'#86bb5e',5)
 +hill('M0 372Q300 330 640 356T1180 340V560H0Z','#9ccb74','#79b05c')+busch(1040,382,.8)+busch(740,384,.6)+gras(26,372,404,3)
 +P('M-10 408H1190V494H-10Z','#d9cdbd',2.6,line='#8f8272',h='#ece2d4',l='#c2b5a4',edge=.25,inner=''.join(S(f'M{x} 408L{x-24} 494','#a99c8c',2,.55) for x in range(20,1240,74)))
 +P('M-10 494H1190V506H-10Z','#b7ab9d',2.2)+P('M-10 506H1190V570H-10Z','#7d8290',0,h='#969ba8',l='#666b7a',edge=.2)+S('M20 540H1180','#f7f2e4',5,.8,'stroke-dasharray="52 40"')+schild+'</g>')
# Blumen: 5 + 5
BX=[86+k*132 for k in range(5)];BY=(262,428)
def blume(x,y,c,s=1.0):
    o=S(f'M0 6Q-6 46 0 84','#4f8a45',7)+P('M-2 62C-26 58 -36 40 -34 32C-16 32 -2 44 -2 62Z','#6fae58',2.4)+P('M2 72C26 70 38 54 36 44C18 44 4 54 2 72Z','#6fae58',2.4)
    o+=''.join(f'<g transform="rotate({a})">'+P('M0 0C-20 -16 -18 -46 0 -50C18 -46 20 -16 0 0Z',c,2.6)+'</g>' for a in range(0,360,45))+P(E(0,0,19),'#f2b23c',2.6)
    return f'<g transform="translate({x} {y}) scale({s})">'+f'<g transform="scale(1 .82)">{o}</g></g>'
bc=['#f6a5b6','#fdfaf2','#a99be0','#f7d65c','#f08d74']
scene('wiese',sky('#7ec3ee','#c5e8f7','#fef4da')+glow(1090,70,150,'#fff0b0',.8)+pf+F(E(1090,70,34),'#fff3bd')+wolke(130,66,.9)+wolke(560,54,.7)+wolke(930,150,.8,.7)
 +hill('M0 210Q260 130 560 190T1180 210V560H0Z','#bcdc94','#9ccb74')+baum(1130,440,1.5)+baum(700,214,.6,'#86bb5e',3)+baum(24,214,.7,'#86bb5e',6)
 +hill('M0 262Q340 180 700 246T1180 380V560H0Z','#a5d27b','#74ad57')+busch(990,470,1)+gras(90,268,550,8)
 +''.join(blume(x,y+(k%2)*12-6,bc[(k+j*2)%5]) for j,y in enumerate(BY) for k,x in enumerate(BX))+'</g>')
# Wald mit Korb: 5 + 5
rnd=random.Random(5)
def blatt(x,y,a,c,s=1):return f'<g transform="translate({x:.0f} {y:.0f}) rotate({a:.0f}) scale({s:.2f})">'+P('M0 -16C8 -14 6 -8 12 -6C10 0 14 4 8 8C4 12 2 14 0 18C-2 14 -4 12 -8 8C-14 4 -10 0 -12 -6C-6 -8 -8 -14 0 -16Z',c,1.8)+'</g>'
stamm=lambda x,w,c:P(f'M{x} -10H{x+w}L{x+w+6} 300Q{x+w+20} 320 {x+w+34} 326H{x-30}Q{x-12} 318 {x-4} 300Z',c,3.2,inner=''.join(S(f'M{x+k} {rnd.uniform(-10,60):.0f}Q{x+k+6} 160 {x+k-2} {rnd.uniform(200,300):.0f}',lo(c),3,.5) for k in range(10,w,13)))
weave=''.join(S(f'M{x} 380V500','#7a4e22',7,.8) for x in range(36,700,33))+''.join(P(RR(x+(j%2)*33-28,382+j*16,57,15,7.5),'#d9a35c',1.8,line='#7a4e22') for j in range(8) for x in range(-20,720,66))
korb=(F(E(352,494,320,16),'#3f4a30',.4,'filter="url(#bl)"')+P('M34 330H672L640 478Q636 494 610 494H96Q70 494 66 478Z','#c08443',3.6,inner=weave)
 +P(RR(18,132,670,250,86),'#d9a35c',4,line='#7a4e22',inner=''.join(S(f'M{x} 120L{x+26} 400','#8a5a2a',3,.4) for x in range(0,720,26)))+P(RR(46,156,614,200,64),'#fbeccb',3.4,line='#8a5a2a',h='#fffaf0',l='#dcbf8c',edge=.6,inner=''.join(S(f'M{x} 140V370','#e88f7c',5,.22) for x in range(60,680,28))+''.join(S(f'M30 {y}H680','#e88f7c',5,.22) for y in range(168,370,28))))
scene('wald',sky('#bfe3cf','#dcefd0','#f7efc8')+'<g filter="url(#bs)" opacity=".5">'+''.join(F(f'M{x} 0H{x+w}V330H{x}Z','#8fb296') for x,w in ((170,24),(330,34),(500,22),(790,30),(1010,24)))+'</g>'+pf
 +hill('M0 300Q300 250 640 282T1180 262V560H0Z','#a8bf74','#88a55c')+stamm(60,46,'#8f6a4c')+stamm(1096,56,'#8f6a4c')+stamm(716,34,'#a07a58')+busch(210,306,.9,'#8bb564')+busch(1010,300,1,'#7fae5c')+busch(900,296,.7,'#93bb68')
 +P('M-20 -20H1200V34C1150 66 1120 40 1080 58C1030 84 990 50 940 60C890 78 850 48 800 58C750 82 700 46 650 56C590 78 550 44 500 54C450 78 400 46 350 56C300 82 250 48 200 60C150 82 110 50 60 64C30 74 0 60 -20 50Z','#7fae52',3.2)
 +hill('M0 360Q300 316 660 340T1180 330V560H0Z','#b9b06a','#9a8a4e')+gras(40,350,550,4,'#6f7a3a')
 +''.join(blatt(x,y,rnd.uniform(0,360),rnd.choice(['#e39a3c','#d8703a','#e8bf4a','#b8632f']),rnd.uniform(.7,1)) for x,y in [(rnd.uniform(0,1180),rnd.uniform(500,550)) for _ in range(26)]+[(rnd.uniform(720,1170),rnd.uniform(350,372)) for _ in range(9)])+korb+'</g>')
if __name__=='__main__':
    from shoot import shoot
    from PIL import Image
    out=HIER+'/../bilder'
    sz={k:v for k,v in T.items() if v[1]==1770};import shoot as sh
    from playwright.sync_api import sync_playwright
    shoot({k:v for k,v in T.items() if k not in sz},out,q=84)
    # Szenen brauchen ein größeres Fenster
    import io
    with sync_playwright() as p:
        b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--disable-background-networking']);pg=b.new_page(viewport={'width':1800,'height':900})
        for k,(s,w,h) in sz.items():
            pg.set_content(f'<style>body{{margin:0}}svg{{display:block}}</style>{s}');Image.open(io.BytesIO(pg.screenshot(clip=dict(x=0,y=0,width=w,height=h)))).convert('RGB').save(f'{out}/{k}.webp',quality=80,method=6)
        b.close()
    print({k:os.path.getsize(f'{out}/{k}.webp')//1024 for k in T})
