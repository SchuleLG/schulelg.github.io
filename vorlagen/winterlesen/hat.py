import cairocffi as cairo, math
from PIL import Image
W,H=337,500
base=Image.open('../elke/elke.png').convert('RGBA')
surf=cairo.ImageSurface(cairo.FORMAT_ARGB32,W,H);c=cairo.Context(surf)
OUT=(0.36,0.22,0.10)
def stroke_fill(fill,lw=3.2):
    c.set_source_rgb(*fill);c.fill_preserve();c.set_source_rgb(*OUT);c.set_line_width(lw);c.set_line_join(1);c.stroke()
# Mützenkörper
c.move_to(92,112);c.curve_to(110,40,175,8,238,22);c.curve_to(285,32,312,58,318,92)
c.curve_to(304,84,288,74,270,72);c.curve_to(282,90,290,104,292,114);c.close_path()
stroke_fill((0.80,0.17,0.20))
# Schattierung
c.move_to(240,30);c.curve_to(270,40,295,60,310,84);c.curve_to(290,72,275,68,262,68);c.close_path()
c.set_source_rgba(0.55,0.08,0.12,0.45);c.fill()
# Bommel
c.arc(320,100,19,0,2*math.pi);stroke_fill((0.98,0.97,0.93))
# Fellrand
c.move_to(78,118);c.curve_to(120,80,250,78,302,112);c.curve_to(306,122,304,134,298,140)
c.curve_to(250,112,130,112,84,146);c.curve_to(74,138,72,126,78,118);c.close_path()
stroke_fill((0.98,0.97,0.93))
# Fell-Tupfer
c.set_source_rgba(0.75,0.72,0.66,0.6)
for x,y in [(110,120),(140,110),(175,106),(210,106),(245,110),(275,118),(324,94),(314,106)]:
    c.arc(x,y,3,0,2*math.pi);c.fill()
surf.flush()
hat=Image.frombuffer('RGBA',(W,H),bytes(surf.get_data()),'raw','BGRA',0,1)
out=Image.alpha_composite(base,hat);out.save('elke_mütze.png')
bg=Image.new('RGBA',(W,H),(238,245,251,255));Image.alpha_composite(bg,out).save('preview.png')
