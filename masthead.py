"""Opening-price edition. Three original brush forms in a 100-unit square."""
from stage import *
from functools import lru_cache
from math import cos, sin, pi, radians
from random import Random
import aunt,hall,produce as pr
DRY='#0c0812';PULP='#fffef1';RUBY='#ee1025';SUN='#ffe733';FIRE='#ff6229'
# Individual pen paths, not outlines generated from a font.
CAI=[
'M-6 15L12 11L8 10L76 6L101 1L96 5L101 8L100 14L66 13L8 22L4 20L-13 22Z',
'M19 0L34 1L32 4L38 22L29 26L23 19L24 15L22 6L17 2Z',
'M62 2L79 -4L76 3L59 24L54 23L60 9L58 13Z',
'M10 31L67 19L79 17L89 23L86 26L37 32L43 31L3 35Z',
'M9 36L19 35L33 46L27 53L19 51L16 45L17 48Z',
'M37 35L48 31L58 43L47 49L42 46L44 44Z',
'M73 30L83 28L88 33L64 49L58 48L71 35L65 39Z',
'M0 58L43 53L36 56L89 48L101 48L99 53L105 56L39 64L44 62L4 70L-4 67L-11 67Z',
'M40 49L54 47L59 54L55 63L53 90L43 106L41 96L39 99L41 70L39 60Z',
'M31 62L47 61L42 69Q21 92 -10 98L-4 93L-18 98L13 79L4 83L26 68Z',
'M52 61L64 59Q77 75 112 80L104 83L108 85L87 96L81 95Q59 79 52 61Z']
SHI=[
'M31 -3L48 -5L51 0L65 14L55 16L52 22L29 9L35 9L27 2Z',
'M-9 27L57 18L56 20L108 11L104 19L109 24L75 26L79 24L45 30L0 41L-5 38L1 35L-13 36Z',
'M5 49L23 47L49 45L83 40L88 37L97 44L94 49L91 71L87 79L72 89L57 69L72 71L77 51L16 60Z',
'M6 49L20 53L23 58L19 77L11 87L8 82L4 88L5 61L3 54Z',
'M39 31L56 26L58 35L54 70L51 94L46 92L39 108L37 97L34 101L39 58L36 61Z']
CHANG=[
'M12 11L25 4L29 7L26 58L19 68L10 68L15 32L12 42Z',
'M-2 34L31 27L38 31L35 39L-2 46L1 44L-7 43Z',
'M-8 70L0 65L30 54L41 52L34 61L19 73L0 84L-4 79L-11 80Z',
'M34 11L79 3L92 -2L99 7L63 33L84 29L95 28L101 36L95 45Q90 80 84 89L67 100L53 79L71 82Q76 70 79 43L51 50L43 53L34 46L43 39L69 15L37 24L31 20L38 17Z',
'M43 47L55 44Q46 63 27 75L16 81L24 73L15 78L29 66L21 70Z',
'M64 43L76 39Q68 77 30 96L16 101L21 95L12 98Q50 75 64 43Z']
def lettering(j,c,stroke,width):
 paths=[CAI,SHI,CHANG][j]
 a=''.join(P(d,c,stroke,width) for d in paths)
 x,y,w,h,ang=[(-405,5,3.61,3.67,-4),(-9,-3,3.49,3.85,1.5),(396,0,3.71,3.75,-3)][j]
 return G('<g transform="skewX(-10)">'+G(a,-46,-50)+'</g>',x,y,w,h,ang)
def bristle(j):
 strokes=[[(8,16,45,12),(34,60,91,53),(49,73,46,97),(25,76,2,90),(65,69,94,87),(38,28,77,22)],[(51,14,42,3),(22,30,85,20),(22,50,51,46),(13,59,10,79),(84,50,81,66),(48,57,44,90)],[(20,14,17,57),(4,73,29,61),(47,14,82,8),(56,36,76,20),(86,46,81,75),(62,61,46,81)]][j]
 r=Random(101+j)
 a=''
 for x,y,X,Y in strokes:
  s=r.uniform(.56,1.18)
  a+=blade(x,y,X,Y,s,DRY,.81)
  a+=blade(x+2,y+2,X+(x-X)*.39,Y+(y-Y)*.39,s*.48,DRY)
  for i in range(6):
   p=r.random();u=(1-p)*x+p*X;v=(1-p)*y+p*Y
   a+=O(u+r.uniform(-4,4),v+r.uniform(-3,3),r.uniform(.18,.75),DRY)
 x,y,w,h,ang=[(-405,5,3.61,3.67,-4),(-9,-3,3.49,3.85,1.5),(396,0,3.71,3.75,-3)][j]
 return G('<g transform="skewX(-10)">'+G(a,-46,-50)+'</g>',x,y,w,h,ang)
@lru_cache(1)
def title():
 """The inked mark. No backing plate. Nominal width 1360, height 460."""
 r=Random(179)
 a=''
 for s in [-1,1]:
  for j in range(20):
   y=r.uniform(-137,154)
   u=s*r.uniform(334,557);v=s*r.uniform(566,684)
   a+=blade(u,y,v,y-17*s,r.uniform(3,30),[RUBY,DRY,DRY,DRY,SUN][j%5],.27)
 for j in range(112):
  x=r.uniform(-631,631);y=r.uniform(-206,206)
  if abs(x)<529 and abs(y)<146:continue
  v=r.uniform(.29,6.7);co=[DRY,RUBY,DRY,PULP][j%4]
  a+=G(O(0,0,v,co,v*.62),x,y,1,1,-34)
  if v>4:a+=O(x-13,y+6,v*.37,co)
 def group(c,w):
  return ''.join(lettering(j,c,c,w) for j in range(3))
 a+=G(group(DRY,8.41),-14,16)
 a+=G(group(RUBY,7.36),-12,15)
 a+=group(DRY,6.85)
 a+=group(PULP,.21)
 a+=''.join(bristle(j) for j in range(3))
 return G(a,0,-2,.989,.949)


def sticker():
 # The one-jiao offer in red lithographic ink.
 a=P('M-170 -53L-124 -97L173 -82L160 97L-112 85L-172 28Z','#b1122e',DRY,6)
 a+=P('M-180 -55L-129 -103L169 -94L151 83L-124 79L-179 25Z','#ffe728',DRY,7)
 a+=P('M-158 -62L-125 -89L151 -85L137 68L-115 66L-160 27Z','none','#ed2224',5)
 a+=P('M-114 -79L137 -77L118 -63L81 -67L-94 -72L-110 7Z','#fff6a8')
 a+=O(-143,-12,12,DRY,12,DRY,3)+O(-143,-12,7,'#361017')
 one='M-105 -26L-63 -66L-31 -62L-46 46L-88 51L-66 -26L-94 -4Z'
 mao='M-11 -36L72 -65L100 -53L95 -47L46 -37L42 -18L90 -24L89 -8L44 0L42 9L111 -1L111 15L43 22L42 37L75 35L94 19L105 48L91 58L24 55L16 42L18 22L-15 30L-19 11L19 10L20 0L-4 3L-5 -14L20 -18L21 -30L-7 -22Z'
 for v in (one,mao):
  a+=G(P(v,DRY,DRY,6),-2,2)+P(v,'#ed1b1a',DRY,3.9)
 return a+blade(-93,-29,-66,-54,3.7,PULP)+blade(30,-25,29,17,2.6,PULP)
def market(W,H,F,tall):
 import re
 a=rect(0,0,W,H,'#2a9a8e')
 q=hall.street(.69 if tall else 1.15,.74)
 q=re.sub(r'<use xlink:href="#mktag[^>]*/>','',q)
 a+=G(G(q,-960,-540),W*.5,H*.5,1.02 if tall else 1.06,1.64 if tall else 1.25,-4)
 x,y=F
 a+=glaze('citron',(x,y,942),'#fff679',(-80,-80,W+160,H+160),1)
 r=Random(180)
 for j in range(120):
  q=pi*j/60+r.uniform(-.015,.015)
  w=r.uniform(118,538)
  dx=cos(q);dy=sin(q)
  z=r.uniform(14,143)
  c=r.choice(['#ffcf26','#ffed71','#ff6029','#ff3631','#fff7bf','#ffc32c'])
  a+=alpha(blade(x+1144*dx,y+1144*dy,x+w*dx,y+w*dy,z,c,k=.15),.68 if j%2 else .3)
 a+=glaze('headline',(W*.49,143,818),RUBY,(-50,-70,W+160,1010),.79)
 for j in range(73):
  x0=r.uniform(-20,W+20);y0=r.uniform(-20,H+20)
  t=r.uniform(0,.7)
  x1=x0+(x-x0)*t;y1=y0+(y-y0)*t
  a+=blade(x0,y0,x1,y1,r.uniform(1.14,10),[PULP,DRY,SUN][j%3],.42)
 return a
def half(n,k,mood,x,y,z,ang,look):
 # The torso tilts from the far shoulder while the nape leads the lunge.
 d=1-2*k
 a=G(aunt.jacket(k),-84,279,1.4,1.16,18)
 a+=G(aunt.face(n,k,mood,look),0,0,1.04,1.03,0)
 return G(a,x,y,z*d,z,ang)
def reach(n,k,X,Y,z,angle):
 d=1-2*k
 col,shade,hi=(aunt.TURQ,'#046075','#59ffbf') if k else (aunt.RED,'#9d122f','#ff9476')
 a=aunt.limb((-257,-9),(-99,14),(0,0),(34,32,30),(col,shade,hi),d,k,True)
 a+=aunt.reach(n,k)
 if not k:
  a+=G(O(0,0,11,aunt.A,34,DRY,12)+O(0,0,11,'none',34,aunt.JADE,8)+L('M8 -24Q17 3 5 29',2,'#9cf3bb'),-4,0,1,1,6)
 return G(a,X,Y,d*z,z,angle)
def astonish(x,y,z):
 r=Random(5);a=''
 for i in range(67):
  q=2*pi*i/67+r.uniform(-.015,.015)
  r1=r.uniform(59,208)
  r2=r.uniform(211,491)
  a+=blade(r1*cos(q),r1*sin(q),r2*cos(q),r2*sin(q),r.uniform(3,26),[PULP,SUN,'#ff6e1f'][i%3])
 return G(a,x,y,z)
def deal(x,y,z,r):
 a=L('M-4 -11Q23 65 110 65',14,DRY)+L('M-4 -11Q23 65 110 65',7,'#efd08b')
 a+=G(sticker(),235,72,1,1,7)
 a+=L('M89 45Q43 -5 -4 -5',14,DRY)+L('M89 45Q43 -5 -4 -5',7,'#efd08b')
 return G(a,x,y,z,z,r)
def dots(W,H,seed):
 r=Random(seed);a=''
 for i in range(73):
  x=r.randrange(-50,W+50);y=r.randrange(-50,H+50)
  if .035<x/W<.965 and .25<y/H<.91:continue
  z=.24+1.5*r.random()**3
  a+=G(pr.flake() if not i%6 else drop(i+4),x,y,z,z,r.randint(7,311))
 for i in range(13):
  x=r.randrange(-50,W+50);y=r.randrange(-50,H+50)
  if .035<x/W<.965 and .25<y/H<.91:continue
  a+=glint(x,y,.52+r.random()*1.4)
 return a
def wide():
 W,H=1600,1200
 a=market(W,H,(812,610),False)
 a+=G(pr.yuan(),170,187,1.03,1.03,-38)
 a+=G(pr.egg(),1532,268,1.81,1.81,27)+G(pr.egg(),659,327,1.26,1.26,54)
 a+=half(45,1,'fury',1304,561,2.14,-17,.77)
 a+=half(18,0,'yell',275,590,2.04,14,.81)
 a+=astonish(795,718,.82)
 a+=G(pr.bunch(56),798,925,1.65,1.62,13)
 a+=pr.wash(12,830,685,397)
 a+=reach(11,0,299,1024,2.27,-14)
 a+=reach(13,1,1302,851,2.21,5)
 a+=deal(763,931,1.08,-1)
 a+=G(pr.fish(33),179,1165,1.08,1.,-9)
 a+=G(pr.egg(),1446,1092,1.41,1.51,12)
 a+=dots(W,H,786)
 a+=G(title(),802,252,.91,.84,-3.7)
 return W,H,a
def tall():
 W,H=1200,1600
 a=market(W,H,(632,815),True)
 a+=G(pr.yuan(),921,273,.99,1.11,29)
 a+=G(pr.egg(),143,259,1.46,1.46,26)
 a+=half(47,1,'yell',909,541,2.1,-22,.88)
 a+=half(14,0,'fury',263,621,2.18,11,.91)
 a+=G(pr.egg(),70,1009,1.28,1.38,53)
 a+=astonish(661,1055,.96)
 a+=G(pr.bunch(13),567,1280,1.79,1.88,21)
 a+=pr.wash(14,569,1005,462)
 a+=reach(22,1,1099,986,2.45,-14)
 a+=reach(26,0,142,1327,2.72,-19)
 a+=G(pr.fish(7),1140,1239,-.93,1.14,33)
 a+=G(pr.yuan(),78,1500,1,.99,-37)
 a+=deal(589,1284,1.09,11)
 a+=dots(W,H,103)
 a+=G(title(),610,224,.81,.79,-2.5)
 return W,H,a


def print_run(is_tall,scale=2):
 # Native-resolution ink separations. Fine scattered nib edges and letterpress screen.
 import numpy as np,cv2,resvg_py
 w,h,art=tall() if is_tall else wide()
 svg=(f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" '
      f'viewBox="0 0 {w} {h}" width="{w*scale}" height="{h*scale}" stroke-linecap="round" stroke-linejoin="round">'+art+'</svg>')
 im=cv2.imdecode(np.frombuffer(resvg_py.svg_to_bytes(svg_string=svg,skip_system_fonts=True),'u1'),1)
 height,width=im.shape[:2]
 rng=np.random.default_rng(183)
 field=np.zeros((height,width,2),'f4')
 for pitch,ink in ((2,.32),(6,.35),(23,.42)):
  spacing=pitch*scale
  noise=rng.normal(0,scale*ink,(height//spacing,width//spacing,2)).astype('f4')
  field+=cv2.resize(noise,(width,height),interpolation=cv2.INTER_CUBIC)
 field[:,:,0]+=np.arange(width,dtype='f4')
 field[:,:,1]+=np.arange(height,dtype='f4')[:,None]
 im=cv2.remap(im,field,None,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
 del field
 im[:,:,0]=np.roll(im[:,:,0],scale,axis=1)
 im[:,:,2]=np.roll(im[:,:,2],-scale,axis=1)
 for y0 in range(0,height,160):
  rows=im[y0:y0+160]
  y,x=np.mgrid[y0:y0+len(rows),0:width].astype('f4')/scale
  screen=np.cos(1.4*x-.66*y)*np.sin(1.4*y+.66*x)
  luma=cv2.cvtColor(rows,cv2.COLOR_BGR2GRAY).astype('f4')
  dots=np.maximum(0,screen-.52)*np.minimum(1,np.sin(luma*.01232)*1.2)
  pigment=rng.normal(0,4.15,(len(rows),width)).astype('f4')-dots*66
  rows[:]=np.clip(rows.astype('f4')+pigment[:,:,None],0,255)
 return im
def export(directory):
 import cv2
 from pathlib import Path
 cv2.setNumThreads(2)
 out=Path(directory)
 out.mkdir(exist_ok=True,parents=True)
 for is_tall,label in ((False,'4x3'),(True,'3x4')):
  image=print_run(is_tall)
  outpath=out/f'封面_{label}.jpg'
  outpath.write_bytes(cv2.imencode('.jpg',image,[cv2.IMWRITE_JPEG_QUALITY,97])[1].tobytes())
  print(outpath,image.shape[:2])
if __name__=='__main__':
 import sys
 export(sys.argv[1] if len(sys.argv)>1 else 'release')
