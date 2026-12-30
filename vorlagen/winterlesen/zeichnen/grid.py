from bilder import D
from mal import SVG
from shoot import shoot
from PIL import Image
import os
if __name__=='__main__':
    shoot({k:(SVG(v,w=340,h=340),340,340) for k,v in D.items()},'../bilder')
    n=len(D);W=8;im=Image.new('RGB',(W*240,-(-n//W)*240),'white')
    for i,k in enumerate(D):
        a=Image.open(f'../bilder/{k}.webp').convert('RGBA').resize((224,224));im.paste(a,(i%W*240+8,i//W*240+8),a)
    im.save('/tmp/grid.png');print(n,sum(os.path.getsize(f'../bilder/{k}.webp') for k in D)//1024,'KB')
