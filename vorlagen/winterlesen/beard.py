import cairocffi as cairo, math
from PIL import Image
W,H=337,500
base=Image.open('elke_mütze.png').convert('RGBA')
surf=cairo.ImageSurface(cairo.FORMAT_ARGB32,W,H);c=cairo.Context(surf)
OUT=(0.36,0.22,0.10)
# Rauschebart: wolkige Form unter dem Lächeln, über Kinn und Brust
cx=190
c.move_to(112,196)
# obere Kante folgt der Wangenlinie, lässt den Mund frei
c.curve_to(135,206,160,214,190,214);c.curve_to(220,214,245,206,268,196)
# rechte Seite runter mit Locken
pts=[(278,214),(276,236),(262,256),(244,274),(222,288),(200,298),(178,294),(156,286),(134,272),(116,254),(104,234),(104,214)]
prev=(268,196)
for p in pts:
    mx,my=(prev[0]+p[0])/2,(prev[1]+p[1])/2
    # Bogen nach außen
    dx,dy=mx-cx,my-240;l=math.hypot(dx,dy) or 1
    c.curve_to(mx+dx/l*12,my+dy/l*12,mx+dx/l*12,my+dy/l*12,p[0],p[1]);prev=p
c.curve_to(104,204,108,198,112,196);c.close_path()
c.set_source_rgb(0.98,0.97,0.93);c.fill_preserve();c.set_source_rgb(*OUT);c.set_line_width(3.2);c.set_line_join(1);c.stroke()
# Lockenstriche
c.set_source_rgba(0.72,0.69,0.62,0.8);c.set_line_width(2.4);c.set_line_cap(1)
for x,y in [(140,236),(170,252),(205,256),(236,240),(158,272),(192,280),(224,268),(128,252),(252,228)]:
    c.arc(x,y,7,math.pi*0.15,math.pi*0.95);c.stroke();c.new_path()
surf.flush()
b=Image.frombuffer('RGBA',(W,H),bytes(surf.get_data()),'raw','BGRA',0,1)
out=Image.alpha_composite(base,b);out.save('elke_weihnacht.png')
bg=Image.new('RGBA',(W,H),(238,245,251,255));Image.alpha_composite(bg,out).save('preview2.png')
