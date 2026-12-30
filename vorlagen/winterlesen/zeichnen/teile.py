from bilder import *
from mal import DEFS
import random
T={}
def add(n,body,vb,w,h):T[n]=(SVG(body,vb,w,h),w,h)
# ---- Fische: Kopf links
def fish(c,kind):
    body='M20 112C30 62 104 26 196 28C286 30 350 72 388 104C350 150 288 184 196 186C102 188 34 160 20 112Z'
    sc=''.join(S(f'M{a} {b}q11 10 0 21',lo(c),2.6,.55) for k,a in enumerate(range(330,392,14)) for b in range(40-(k%2)*10,180,21))+''.join(S(f'M{a} {b}q8 8 0 16',lo(c),2.4,.4) for k,a in enumerate(range(130,330,20)) for b in (44+(k%2)*5,))
    if kind==1:sc+=''.join(F(f'M{x} 10Q{x+16} 100 {x} 200L{x+14} 200Q{x+30} 100 {x+14} 10Z',lo(c),.28) for x in (330,356))
    if kind==2:sc+=''.join(F(E(x,y,r),lo(c),.35) for x,y,r in ((150,46,7),(190,40,5),(232,44,8),(274,54,5),(340,84,7),(352,116,6),(330,136,5)))
    top={0:'M140 36C156 -4 226 -18 290 8C278 24 294 42 326 58C262 34 206 28 140 36Z',1:'M130 40C140 18 156 6 168 4L176 18L196 -4L206 14L230 -4L238 16L264 2L270 26L300 24L312 52C250 28 190 26 130 40Z',2:'M150 34C170 -10 250 -14 262 -8C250 8 252 26 268 38C230 28 190 28 150 34Z'}[kind]
    rays=S('M176 24Q186 4 204 -2M214 24Q226 4 242 0M250 30Q260 14 276 12',ln(c),2.4,.45)
    tail='M372 104C398 78 420 36 468 22C458 56 446 80 450 104C446 128 460 158 470 190C420 176 398 132 372 104Z' if kind!=2 else 'M372 104C392 60 440 30 470 44C480 66 462 92 440 104C464 116 482 144 470 166C438 180 392 148 372 104Z'
    return (P(tail,c,3.6,h=lo(c),l=hi(c),inner=S('M394 98Q426 70 452 42M396 104H440M394 111Q428 140 454 172',ln(c),2.6,.45))+P(top,c,3.6,inner=rays)
     +P('M172 180C172 210 204 226 238 224C232 208 240 194 256 178Z',c,3.6)+P(body,c,4,h=mixc(c,'#fff6d8',.62),l=lo(c),inner=F(E(180,192,180,40),'#fff6df',.55,'filter="url(#bl)"')+sc)
     +S('M96 56C114 86 114 138 94 166',ln(c),3.4,.55)+P('M128 158C150 150 172 160 178 178C156 184 136 178 128 158Z',c,3,inner=S('M136 162L164 174M144 160L170 168',ln(c),2,.5))
     +F(E(64,90,19,20),'#fffdf4')+S(E(64,90,19,20),ln(c),3)+F(E(60,92,12.5,14),'#33201d')+F(E(55,86,5),'#fff')+F(E(65,98,2.4),'#fff',.85)+cheek(74,132,15)+S('M28 134Q42 148 60 138',ln(c),4))
for i,(c,k) in enumerate((('#f29a4c',0),('#5fb39a',1),('#e8808f',2),('#6d9fe0',0))):add(f'fisch{i}',fish(c,k),'-2 -22 490 256',490,256)
# ---- Lok (ohne Räder), Blick nach links
loco=P('M40 238L-4 268L34 274L84 268V238Z',Y,3)+P(RR(26,214,284,30,5),R,3.4)+P('M56 66L46 24Q72 14 98 24L88 66L90 122H54Z','#544650',3.4)+P('M43 27Q72 14 101 27L98 42Q72 32 46 42Z',Y,2.8)+P('M42 116Q28 166 42 218H200V112H56Q46 112 42 116Z','#43865f',3.8,h='#a9d8ac',l='#1c4637',inner=F('M62 100H72V230H62ZM138 100H148V230H138Z','#edb84c')+S('M50 134H196','#e3f6df',7,.45,'filter="url(#b1)"'))+P('M106 112Q108 78 130 78Q152 78 154 112Z',Y,3)+P(E(34,152,17),'#ffefb0',3.2,line='#8f5f1e',h='#fffbe2',l='#f0b545')+P('M194 60H306L300 236H194Z',R,3.8)+P(RR(214,78,68,62,9),'#ffe7a0',3.4,line='#a5702a',h='#fffbe0',l='#f0a848')+S('M248 78V140M214 108H282','#a5702a',3.4)+S('M206 156H290V206H206Z','#f0bd55',3,.9)+P('M176 64Q182 40 210 38H298Q322 40 326 64Z','#6a4640',3.6)+snowcap('M170 50C176 26 200 34 212 26C226 14 248 22 256 20C274 14 290 20 300 28C318 26 334 40 328 52C318 62 308 50 298 54C286 66 272 52 260 56C246 66 232 52 220 58C206 66 194 54 186 60C176 62 168 58 170 50Z')+twig(68,132,58,24)+twig(196,138,58,152)+''.join(P(E(x,y,6.5),q,2) for x,y,q in ((78,140,Y),(100,150,R),(166,152,Y),(186,144,B)))+bow(132,146,.62)
add('lok',loco,'-10 6 346 280',519,420)
def wheel(c=R):
    r=46
    return P(E(50,50,r),'#5a4a52',3,h='#94838c',l='#2c2229')+P(E(50,50,34),'#3a2b32',2)+''.join(f'<g transform="rotate({a} 50 50)">'+S('M50 50V18','#f3c25a',5.5)+'</g>' for a in range(0,360,45))+S(E(50,50,35),'#d64a41',5)+P(E(50,50,11),Y,2.5)
add('lokganz',loco+''.join(f'<g transform="translate({x-r} {286-2*r}) scale({r/50})">{wheel()}</g>' for x,r in ((78,26),(164,34),(252,34))),'-10 6 346 284',346,284)
add('rad',wheel(),'0 0 100 100',130,130)
wag=P('M8 34H192L184 158H16Z',R,3.6)+P(poly([(24,50),(176,50),(170,144),(30,144)],10),'#fff1d2',3.4,line='#a5702a',h='#fffaf0',l='#ecd2a2')+P(RR(8,150,184,13,5),Y,2.8)+snowcap('M2 34C4 14 28 20 40 14C56 2 74 12 88 10C104 2 122 6 134 12C150 4 164 14 172 16C190 14 202 26 197 38C188 50 178 38 166 42C152 52 140 40 128 44C112 54 98 40 84 46C68 52 56 40 42 46C28 54 8 48 2 34Z')
add('waggon',wag,'-2 0 204 168',408,336)
add('ball',P(E(50,50,45),'#eef5ff',2.4,line='#8fabd2',h='#fff',l='#a9c4e8',edge=.4,inner=S('M14 66Q30 84 54 88','#c2d6f0',5,.7))+''.join(F(E(x,y,1.8),'#b3cbea',.8) for x,y in ((24,30),(76,34),(80,62),(20,56),(62,16),(38,82))),'0 0 100 100',210,210)
for i,(c,r) in enumerate(((R,Y),(B,'#fff0cf'),('#4f9c6a',R),('#9a78c4',Y))):add(f'geschenk{i}',geschenk(c,r,P(E(100,132,36,35),'#fff8e8',3,line=ln(c),l='#ecd6ae')),'14 0 172 192',344,384)
add('karte',P(RR(4,4,192,192,26),'#3d5f96',3.5,h='#7f9fd0',l='#22355f',inner=''.join(F(E(random.Random(k).uniform(10,190),random.Random(k+99).uniform(10,190),2.2),'#fff',.6) for k in range(26)))+S(RR(16,16,168,168,18),'#cfe0f7',2.5,.7)+f'<g transform="translate(40 40) scale(.6)">{flocke()}</g>','0 0 200 200',260,260)
add('haube',snowcap('M4 30C4 8 40 14 60 10C90 0 130 8 160 8C200 0 240 6 270 8C300 2 330 6 350 10C380 8 398 14 396 32C394 52 376 54 366 44C352 38 344 62 326 58C312 54 308 42 290 44C272 48 268 66 246 62C230 58 228 44 208 44C190 44 186 60 166 58C148 56 146 42 128 44C108 48 104 68 82 62C66 58 64 42 48 46C36 60 6 54 4 30Z'),'0 0 400 72',500,90)
for k in range(5):add(f'sm{k}',SM[k],'10 -8 180 208',180,208)
# ---- Szenen
G='''<linearGradient id="{0}" x1="0" y1="0" x2="0" y2="1">{1}</linearGradient>'''
def grad(i,*st):return G.format(i,''.join(f'<stop offset="{o}" stop-color="{c}"/>' for o,c in st))
def tr(x,y,s,o=1,dark=0):
    b=P(RR(-9,-8,18,26,4),'#7a5240')
    for yy,w,h in ((-62,58,54),(-94,45,50),(-124,31,46)):
        b+=P(f'M0 {yy}Q{w*.45} {yy+h*.62} {w} {yy+h}Q{w*.6} {yy+h+12} {w*.3} {yy+h+5}Q0 {yy+h+15} {-w*.3} {yy+h+5}Q{-w*.6} {yy+h+12} {-w} {yy+h}Q{-w*.45} {yy+h*.62} 0 {yy}Z',mixc('#4b8f73','#7f9cc0',dark),2.6)
        b+=snowcap(f'M0 {yy-3}Q{w*.36} {yy+h*.5} {w*.74} {yy+h*.74}Q{w*.5} {yy+h*.86} {w*.34} {yy+h*.66}Q{w*.16} {yy+h*.9} 0 {yy+h*.62}Q{-w*.2} {yy+h*.92} {-w*.36} {yy+h*.66}Q{-w*.54} {yy+h*.86} {-w*.76} {yy+h*.74}Q{-w*.36} {yy+h*.5} 0 {yy-3}Z')
    return f'<g transform="translate({x} {y}) scale({s})" opacity="{o}">{b}</g>'
def hut(x,y,s):
    return f'<g transform="translate({x} {y}) scale({s})">'+glow(0,-20,70,'#ffcf6a',.5)+P(RR(-42,-46,84,54,4),'#a8714a',3,inner=S('M-42 -32H42M-42 -18H42M-42 -4H42','#6b4030',2.2,.6))+P(RR(-28,-34,22,22,3),'#ffe08a',2.6,line='#6b4030',h='#fffbd8',l='#f5a843')+S('M-17 -34V-12M-28 -23H-6','#6b4030',2.2)+P(RR(8,-34,20,42,4),'#7d4a38',2.6)+P(RR(18,-88,14,26,3),'#a35a4a',2.6)+snowcap('M-58 -44C-40 -58 -18 -80 0 -88C18 -80 40 -58 58 -44C50 -34 42 -40 34 -46C22 -36 12 -50 0 -46C-14 -36 -22 -50 -34 -44C-42 -38 -52 -34 -58 -44Z')+snowcap(E(25,-90,10,5))+'</g>'
def flakes(n,w,h,seed,o=.9):
    r=random.Random(seed);return ''.join(F(E(r.uniform(0,w),r.uniform(0,h),r.uniform(1.5,4)),'#fff',o) for _ in range(n))
def hill(d,a,b,i):return f'<defs>{grad(i,(0,a),(1,b))}</defs><path d="{d}" fill="url(#{i})"/>'
def scene(n,body,w,h):T[n]=(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">{DEFS}{body}</svg>',w,h)
W=1180
pf='<g filter="url(#paint)">'
scene('see',f'<defs>{grad("wa",(0,"#9bdbe6"),(.45,"#4ba6c4"),(1,"#1f5f86"))}<filter id="sf" x="-30%" y="-30%" width="160%" height="160%"><feGaussianBlur stdDeviation="16"/></filter></defs><rect width="{W}" height="480" fill="url(#wa)"/><g filter="url(#sf)" fill="#fff" opacity=".24"><path d="M200 0H330L180 480H-20Z"/><path d="M560 0H640L560 480H400Z"/><path d="M900 0H1040L980 480H760Z"/></g>'
 +''.join(f'<g opacity=".32" transform="translate({x} {y}) scale({s} .16)">{F(E(0,0,120,60),"#1c5677")}{F("M90 0L150 -56V56Z","#1c5677")}</g>' for x,y,s in ((330,300,.2),(400,330,.16),(860,250,-.2)))
 +pf+hill('M0 480V428Q120 400 260 432T560 434T860 424T1180 436V480Z','#dcc596','#b39461','h1')+hill('M0 480V456Q200 438 420 460T900 452T1180 464V480Z','#b99c6c','#8d7048','h2')
 +''.join(P(d,c,3) for d,c in (('M60 452C30 400 84 370 56 310C50 290 60 270 66 262C70 290 92 310 84 340C76 380 92 400 82 452Z','#3a8f74'),('M96 456C84 420 122 396 104 350C100 336 108 320 114 314C116 340 134 350 128 378C122 410 130 430 116 456Z','#5fae83'),('M1100 456C1130 404 1078 372 1104 306C1108 290 1100 270 1094 258C1090 290 1068 310 1076 344C1084 380 1070 404 1080 456Z','#3a8f74'),('M1132 460C1146 420 1112 400 1128 356C1132 340 1126 326 1120 320C1116 344 1100 352 1106 380C1112 412 1104 434 1118 460Z','#5fae83')))
 +P(E(890,452,54,27),'#8794a0')+P(E(950,460,34,18),'#a5b1b8')+P(E(246,458,42,19),'#97a3ab')+P(star(700,452,20,9,5,6),'#ee8a5a',2.6)+P('M440 462C430 440 450 428 464 432C480 428 496 444 486 462Q462 470 440 462Z','#f6c6b8',2.6,inner=S('M463 464V434M463 464L450 436M463 464L476 436','#b5705e',2.2,.7))
 +S('M150 452Q140 420 156 400M150 430Q136 424 134 410M152 420Q168 412 168 398','#e2737a',7)
 +snowcap('M0 -10H1180V40C1130 66 1100 40 1060 44C1020 52 1000 72 950 60C910 48 890 40 840 46C790 56 770 74 720 60C680 48 650 38 600 44C550 52 530 70 480 60C430 48 410 40 360 46C310 54 290 74 240 60C200 46 180 40 130 46C90 54 50 70 0 44Z')+'</g>'
 +''.join(S(E(x,y,r),'#eafaff',2.5,.8)+shine(x-r*.3,y-r*.3,r*.25,r*.25) for x,y,r in ((130,190,10),(146,160,6),(620,300,9),(606,270,5),(1010,170,8),(1024,146,5))),W,480)
def night(h,hor):
    return f'<defs>{grad("ni",(0,"#243c6e"),(.55,"#6f86bf"),(1,"#f0c9c3"))}</defs><rect width="{W}" height="{h}" fill="url(#ni)"/>'+glow(990,64,110,'#fff0c0',.7)+F(E(990,64,28),'#fff6dc')+flakes(70,W,hor,5)+pf+hill(f'M0 {hor}Q200 {hor-100} 420 {hor-26}T820 {hor-50}T1180 {hor-10}V{h}H0Z','#c9d5ee','#a7b8df','n1')+tr(560,hor-14,.42,1,.5)+tr(600,hor-10,.5,1,.45)+tr(330,hor-16,.4,1,.5)+hill(f'M0 {hor+30}Q260 {hor-40} 560 {hor+18}T1180 {hor}V{h}H0Z','#eef4ff','#c6d5ef','n2')+hut(720,hor+18,.85)+tr(800,hor+22,.6)+tr(70,hor+34,.95)+tr(150,hor+36,.65)+tr(1110,hor+34,1)+tr(1030,hor+30,.62)
scene('gleis',night(340,190)+hill('M0 262Q300 244 600 258T1180 254V340H0Z','#fbfdff','#dbe6f6','n3')+''.join(P(RR(x,312,30,13,4),'#8a6048',2.2) for x in range(-10,1190,46))+S('M-10 310H1190','#4f5568',7)+S('M-10 308H1190','#aab2c8',2.4)+'</g>',W,340)
scene('feld',night(560,330)+hill('M0 420Q300 380 620 414T1180 400V560H0Z','#fcfdff','#d5e2f5','n3')+tr(30,520,1.3)+tr(1150,530,1.45)+f'<g transform="translate(860 360) scale(.75)">{D["Schneemann"]}</g>'+'</g>',W,560)
def tag():
    w,h=1600,1000;hor=700
    r=random.Random(2)
    return f'<defs>{grad("tg",(0,"#b9d6f2"),(.55,"#dfeaf8"),(1,"#fbe9e2"))}</defs><rect width="{w}" height="{h}" fill="url(#tg)"/>'+pf+hill(f'M0 {hor}Q260 {hor-170} 560 {hor-40}T1130 {hor-90}T1600 {hor-60}V{h}H0Z','#d9e5f6','#c5d6ee','t1')+''.join(tr(x,hor-y,s,1,.6) for x,y,s in ((330,70,.6),(1110,74,.6)))+hill(f'M0 {hor+60}Q360 {hor-60} 800 {hor+50}T1600 {hor+10}V{h}H0Z','#f1f6fe','#dbe6f6','t2')+hut(1290,hor+36,1.25)+tr(1400,hor+50,1.1)+tr(1190,hor+44,.8)+tr(100,hor+70,1.5)+tr(230,hor+60,1.05)+tr(1540,hor+80,1.6)+hill(f'M0 {hor+170}Q420 {hor+90} 860 {hor+150}T1600 {hor+120}V{h}H0Z','#ffffff','#e9f0fa','t3')+'</g>'
scene('tag',tag(),1600,1000)
if __name__=='__main__':
    from shoot import shoot
    import os
    shoot({k:v for k,v in T.items()},'../szenen',q=80)
    print({k:os.path.getsize(f'../szenen/{k}.webp')//1024 for k in T})
    from PIL import Image
    im=Image.new('RGB',(1800,1500),'#cfe0ee');x=y=0;rowh=0
    for k,(s,w,h) in T.items():
        a=Image.open(f'../szenen/{k}.webp').convert('RGBA');f=.5 if w>1000 else .55;a=a.resize((int(w*f),int(h*f)))
        if x+a.width>1800:x=0;y+=rowh+8;rowh=0
        im.paste(a,(x,y),a);x+=a.width+8;rowh=max(rowh,a.height)
    im.save('/tmp/teile.png')
