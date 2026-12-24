# python3 story_gagnant.py PSEUDO SORTIE.jpg   (PIL uniquement)
import sys,os,re
from PIL import Image,ImageDraw,ImageFont
p,o=sys.argv[1].lstrip('@'),sys.argv[2]
assert re.fullmatch(r'[A-Za-z0-9._]{1,30}',p),'pseudo refusé'
d=os.path.dirname(os.path.abspath(__file__)); im=Image.open(d+'/Story_fond_gagnant.jpg').convert('RGB'); g=ImageDraw.Draw(im); s=112
while True:
    f=ImageFont.truetype(d+'/Poppins-Bold.ttf',s)
    if g.textlength('@'+p,font=f)<=860 or s<34: break
    s-=2
g.text((540,1145),'@'+p,font=f,fill=(255,255,255),anchor='mm'); im.save(o,quality=92)
