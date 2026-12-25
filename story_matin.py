# python3 story_matin.py SORTIE.jpg PSEUDO1 [PSEUDO2 ...]   (PIL uniquement, ordre d'arrivée)
import sys,os,re,math
from PIL import Image,ImageDraw,ImageFont
o=sys.argv[1]; ps=[p.lstrip('@') for p in sys.argv[2:]]
assert o.endswith('.jpg') and ps and all(re.fullmatch(r'[A-Za-z0-9._]{1,30}',p) for p in ps),'argument refusé'
d=os.path.dirname(os.path.abspath(__file__)); im=Image.open(d+'/Story_fond_gagnant.jpg').convert('RGB'); g=ImageDraw.Draw(im)
F=lambda s:ImageFont.truetype(d+'/Poppins-Bold.ttf',s)
OR,NUIT,ROUGE=(232,184,74),(8,11,26),(228,57,64)
def fit(t,w,s):
    while s>22 and g.textlength(t,font=F(s))>w: s-=2
    return s
g.rounded_rectangle((330,282,750,378),48,fill=(16,18,34)); g.text((540,330),"L'ŒIL DU MATIN",font=F(44),fill=OR,anchor='mm')
g.rectangle((505,440,575,550),fill=OR)
g.polygon([(540+(62 if i%2==0 else 26)*math.sin(i*math.pi/5),500-(62 if i%2==0 else 26)*math.cos(i*math.pi/5)) for i in range(10)],fill=NUIT)
g.rounded_rectangle((66,1036,1014,1390),46,fill=NUIT,outline=OR,width=8)
L=['@'+p for p in ps]
if len(L)>10: L=L[:9]+['+ %d autres'%(len(ps)-9)]
c=1 if len(L)<=4 else 2; r=math.ceil(len(L)/c); w=860 if c==1 else 420; h=300/r
s=min([fit(t,w,min(96,int(h*.72))) for t in L])
for i,t in enumerate(L):
    x=540 if c==1 or (len(L)%2 and i==len(L)-1) else (305 if i%2==0 else 775)
    g.text((x,1063+h*(i//c+.5)),t,font=F(s),fill=(255,255,255),anchor='mm')
g.rounded_rectangle((110,1422,970,1518),48,fill=ROUGE); g.text((540,1470),'DÉFI DU MATIN RÉUSSI',font=F(48),fill=(255,255,255),anchor='mm')
g.text((540,1590),'NOUVEAU DÉFI DEMAIN, 8 H',font=F(44),fill=OR,anchor='mm',stroke_width=8,stroke_fill=NUIT)
im.save(o,quality=92)
