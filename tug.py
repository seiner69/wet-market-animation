"""The last bunch, 144 exposures. The same coordinate system drives the
stem and the two grappling hands. Fingers are projected from their joints.
The lengths of the paper binding and the leaf veins respond to the grip.
"""
from stage import *
import st_fingers as hand
import produce
import numpy as np

BONE='#fff1cf'; ORANGE='#ff682e'; Y='#fff079'; BROWN='#512138'; TIDE='#126473'
BERRY='#fb1331'; FERRO='#1a152b'; STONE='#0b4e61'; REDDARK='#83122a'

def ellipse(x,y,sx,sy,angle,fill,edge=I,w=2):
 return G(O(0,0,sx,fill,sy,edge,w),x,y,1,1,angle)
@lru_cache(2)
def peony(k=0):
 a=''
 for i in range(5):
  a+=G(P('M-2 1C-22 -7 -18 -28 -7 -20Q-2 -30 5 -22C13 -30 21 -7 2 2Z',BONE if k==0 else '#ff9245',REDDARK,1.6)+L('M0 0L-2 -14M1 -2L8 -13',1.5,ORANGE if k==0 else REDDARK),0,1,.75,.94,i*72)
 a+=O(0,1,7,'#ffb818',6,REDDARK,1.4)+O(2,-1,2,I)
 return a+P('M-12 18Q-9 31 -27 34Q-26 21 -12 18M-30 -5Q-30 10 -18 12Q-12 4 -30 -5Z','#70bc36',I,1.25)

@lru_cache(1)
def jade():
 a=P('M-25 -44C14 -96 36 -62 27 -34C38 12 28 65 -3 69C-20 70 -36 61 -34 46C-4 34 9 -25 -25 -44Z','#005845',I,5)
 a+=P('M-21 -41Q-4 -68 11 -61C39 -27 19 54 -8 63Q-24 66 -27 48C-5 28 0 -24 -21 -41Z','#15c69b')
 a+=P('M-13 -45Q-4 -63 6 -60C24 -44 14 45 -8 60C5 22 8 -13 -13 -45Z','#94ffc6')
 a+=L('M8 -46Q17 -18 11 11M-4 50L2 40',3,W)
 a+=ellipse(-4,-46,6,9,-26,'#ebfacb','#005845',1)+glint(15,-36,.5,W)
 return a

def sleeve(t,d,z,wobble,hit):
 # A moving pair of silhouette banks defines the folds and the floral print.
 left=d<0
 body,shade,shine,deep=('#e62135','#a70935','#ff703b','#600e31') if left else ('#1bb6b2','#08728d','#67f5df','#153d63')
 r=Random(49+d)
 def p(x,h):
  u=x/850
  half=(72 if left else 62)*(1+u*.7)*(1-.125*z)
  wave=16*sin(x*.022-.34*t)*sin(pi*u)+7*sin(x*.065+t*.18)
  body=half+wave+6*cos(.15*x+t*.73)
  y=sin(u*pi*1.02)*wobble+39*u*sin(t*.17+d)
  return (x,y+body*h)
 # forearm
 a=P('M-24 -33Q39 -42 89 -39L88 35Q38 38 -24 34Z','#ffdbd7',I,5)
 a+=P('M-18 19Q28 29 87 6L82 35L65 26Q17 30 -18 33Z','#e2a6a5')
 a+=L('M-16 -29L76 -36M33 -29L17 5M41 -29L26 -11',2,'#fff5d9')
 a+=hatch(r,13,34,66,40,9,-22,13,1.4)
 a+=blade(24,41,78,12,4,'#ad6565')
 if left:
  a+=G(jade(),42,0,1,1,4*sin(t*.25))
 xs=[83,87,96,101,104,118,142,156,159,178,212,250,268,279,289,311,343,371,398,423,453,484,518,546,576,632,689,726,793,860,942,1030,1160,1320]
 high=[p(x,-1+r.uniform(-.038,.038)) for x in xs]
 low=[p(x,1+r.uniform(-.042,.042)) for x in xs]
 shape='M'+xy(high+low[::-1])+'Z'
 a+=P(shape,body,I,7)
 ink=poly([p(x,r.uniform(.27,.73)) for x in xs]+[p(x,1.4)for x in xs[::-1]],shade)
 ink+=poly([p(x,r.uniform(.67,.96)) for x in xs]+[p(x,1.44)for x in xs[::-1]],deep)
 ink+=poly([p(x,-1.31)for x in xs]+[p(x,r.uniform(-.64,-.96))for x in xs[::-1]],shine)
 if left:
  for j in range(17):
   x=141+j*54
   h=.57*sin(j*1.59)-.11
   ink+=G(peony(j%2),*p(x,h),1+.61*z,.83+.16*cos(j*2+1),22*j+sin(j+.18*t)*9)
   ink+=O(*p(x+17,-h-.15),4,Y)
 else:
  for h,k in [(-.48,.17),(-.18,.095)]:
   ink+=poly([p(x,h) for x in xs]+[p(x,h+k)for x in xs[::-1]],'#ffe238',I,1.8)
 for i,x in enumerate(xs[5:-2]):
  side=(-1)**i
  X,Y0=p(x,side*1.03);Z,W0=p(x-63,side*.24)
  ink+=poly([p(x-19,1.13*side),(X,Y0),(Z,W0),p(x+1,.77*side),p(x+38,.93*side)],shade)
  ink+=blade(X,Y0,Z,W0,5,I)
  ink+=blade(*p(x-8,side*.88),*p(x-58,side*.61),2,I)
  ink+=blade(*p(x+11,side*.97),*p(x-18,side*.49),6,shine)
  if i%4==1:ink+=hatch(r,X-27,Y0-3*side,X+18,Y0+3*side,-22,-24*side,8,1.34)
 for j in range(24):
  x=r.uniform(147,911);v=r.uniform(-1,.9)
  ink+=blade(*p(x,v),*p(x+r.uniform(50,236),v+sin(j)*.11),2.3,deep if j%4 else Y)
 a+=cut('tuf'+str(d),shape,ink)+L(shape,5.1,I)
 # Frilled cuff, elliptical stitching and ribbing
 cuff=P('M72 -66Q82 -77 101 -74L131 -64Q99 -18 115 62L91 73Q70 76 65 64Q51 33 58 -24Z',shade,I,4.4)
 cuff+=P('M77 -61Q103 -71 122 -61Q96 -36 106 48L70 55Q54 -21 77 -61Z',body)
 cuff+=L('M88 -67Q61 -10 81 70',6.2,BONE if left else Y)+L('M99 -69Q71 -12 90 71',2.2,I)
 for j in range(13):
  y=-64+j*10
  x=61+.0026*y*y-.05*y
  cuff+=blade(x,y,x+40,y-4,2.35,deep)
 a+=G(cuff,-1,1,1.08,1.04 if left else .95,1+2*cos(t*.31))
 for j in range(int(6+hit*12)):
  x=r.uniform(148,895);side=(-1)**j
  a+=blade(*p(x,side*.89),*p(x+r.uniform(40,319),side*r.uniform(.96,1.27)),r.uniform(2,9),deep if j%3 else shine)
 return a

def grip(t,d,squeeze,ext,hit):
 # Independent rolls keep the four exposed knuckles and opposing thumb legible.
 left=d<0
 w=1.09 if left else .98
 w*=1+.035*sin(.45*t+d)*(1-squeeze)
 side=d
 roll=d*(.29-.25*squeeze+.19*sin(.137*t+.26*d))-.06
 pose=[(0.,0.,1800.),(float(-d),-.12*d+.05*cos(t*.22),-.18*(1-squeeze)),side,.05+.79*squeeze,.84-.79*squeeze,roll,w]
 h=hand.draw(*pose)
 # The thumb travels on the back side. Draw the four curls on the near plane.
 # Clip to the actual projected contours, retaining the same hatch marks.
 fingers=hand.overlay(*pose,depth=2310,svg=h,digits=(1,2,3,4))
 if left:
  h=h.replace('#f3b3b3','#e9283c')
  fingers=fingers.replace('#f3b3b3','#e9283c')
 h=G(h,-960,-540)
 fingers=G(fingers,-960,-540)
 # Traction stretches the metacarpals and flattens curled fingertips.
 fat=(1+.13*hit)*(1+.57*ext)
 thick=1-.17*ext+.08*hit
 return h,fingers,w,fat,thick


def tension(t):
 return kf(t,(0,0),(31,0),(39,.17),(44,.04),(55,0),(59,.24),(65,0),(78,.14),(84,.04),(93,.1),(104,.39),(113,.72),(121,1.),(126,0))
def pull(t):
 return kf(t,(0,0),(34,0),(40,-1),(43,-.09),(49,0),(52,0),(59,1),(64,.09),(69,0),(78,-.24),(85,0))
def shock(t):
 return sum(exp(-.34*abs(t-k)) for k in (24,44,64,84,122))
def cam(t):
 u=pull(t);s=shock(t)
 X=kf(t,(0,960),(8,1046),(14,912),(21,981),(24,960),(31,1042),(34,1132),(44,527),(49,620),(53,583),(64,1332),(69,1183),(73,1249),(79,793),(83,920),(88,1004),(95,941),(106,968),(113,960),(143,960))
 Y0=kf(t,(0,550),(6,458),(13,571),(21,630),(24,677),(28,600),(34,722),(41,444),(44,587),(51,629),(59,804),(64,595),(69,643),(73,730),(82,474),(86,408),(94,464),(103,659),(110,625),(118,588),(124,576),(139,615))
 zoom0=kf(t,(0,1.15),(8,1.52),(16,1.63),(20,1.43),(24,2.12),(28,1.76),(34,1.99),(39,1.64),(44,2.32),(48,1.94),(53,1.72),(60,1.91),(64,2.52),(68,2.19),(75,1.37),(82,1.54),(84,2.14),(88,1.79),(99,1.5),(108,1.81),(118,1.91),(121,1.79),(123,2.07),(126,1.53),(131,1.52),(141,1.72),(143,1.84))
 # Complete a barrel roll as the two fists lock.
 tilt=kf(t,(0,-38),(8,29),(17,-17),(24,1),(30,6),(36,17),(43,-21),(49,-9),(54,-17),(63,21),(67,11),(71,15),(75,-24))
 if t>75:
  # The roll eases only at takeoff and landing.
  u=min(1,(t-75)/32.)
  tilt=-24+383*(.88*S(0,1,u)+.12*u)
 if t>107:tilt=kf(t,(107,-1),(110,3),(119,-3),(121,0),(124,-9),(129,3),(134,0),(143,7))
 shake=4.+24*s+12*tension(t)
 return X+shake*sin(2.11*t),Y0+shake*cos(t*1.32),zoom0,tilt+(s*3+tension(t)*1.2)*sin(t*1.62)

def stalks(t,ex):
 # The stems bow apart at the centre. Tips fan back as the elastic snaps.
 if t<17:return produce.bunch(t,True)
 a=''
 sq=S(17,24,t)*S(127,122,t)
 vib=3*sin(t*.54)*sq+9*exp(-.32*abs(t-122))*sin(t*1.14)
 for i,(x,y,z,b) in enumerate([(-16,-6,1.12,-35),(28,-4,1.03,34),(1,-17,1.14,8),(-35,-1,.73,-14),(33,2,.72,25),(-11,-4,.86,-5),(9,0,.61,7)]):
  d=-1 if i in (0,3,5) else (1 if i in (1,4) else 0)
  wave=(5+3*cos(t*.45+i))*ex*d
  bend=b+2.7*(-1 if i%2==0 else 1)*sin(t*.34+i)+vib+ex*d*(30+9*sin(t*.31+i))+9*d*sq*sin(i)
  x0=x*(1-.18*sq)+d*ex*(185+24*sin(i))
  if ex>.02 and t<122:
   a+=P(f'M{x0-12} {-118+wave}Q{x0-21} -55 {x0-12} 3L{x0+13} 10Q{x0+10} -62 {x0+14} {-122+wave}Z', '#e3ff87','#396525',2.9) if not d else ''
  if t>=122 and i in (3,4):continue
  a+=G(produce.bladeleaf(i,t,0,0,z,bend),x0,y+wave,1+.19*ex,1-.24*ex+.03*sin(t*.61))
 if ex>.014 and t<122:
  # The white pith draws into separate fibres before the paper gives.
  m=ex*218+21
  for k in range(8):
   r=Random(130+k);d=1 if k%2 else -1
   y=11*(k-4);u=d*r.uniform(6,43)*ex+25*ex*sin(k*2+t*.54)
   b=(k%4)*3+23-k*1.2
   v=3*sin(.21*t+k)+6.7*cos(.13*t+d)
   m1=m*(1+.16*cos(k*29+t*.14));m2=m*(1-.16*sin(k*59+t*.087))
   a+=P(f'M{-m1} {y+4+v}Q0 {u+y} {m2} {y-4}Q{m2+13} {y+5-v} {m2*.78} {y+b-v}Q0 {y+u+b} {-m1*.94} {y+b}Q{-m1-13} {y+6} {-m1} {y+4+v}Z',('#dae455','#d7f56c',BONE,'#80bb44')[k%4], '#284925',2.31)
   a+=L(f'M{-m*.92} {y+8}Q0 {u+y+4} {m*.92} {y+1}',2,('#fafaa9','#96c630')[k%2])
 if t<122:
  a+=G(produce.ribbon(),0,0,1+ex*2.84,1-.51*ex,ex*6*sin(t*.48))
  if t>=114:
   v=(t-114)*2
   a+=P(f'M{-v} -8L{-v-12} -3L-4 1L-12 4L{v} 11L{v-5} 1L{v+11} -1L4 -7Z',BONE,I,1.3)
 return a
def flying(t,e):
 drift=(t-122) if t>=122 else 0
 x=kf(t,(122,0),(125,14),(130,-8),(134,5),(140,-42),(143,11))
 y=kf(t,(122,0),(126,47),(129,62),(133,-25))
 if t>133:y=-25-17*(t-133)-4.28*(t-133)**2
 sx=(1+(.29*shock(t)-.16*S(17,27,t))*S(129,126,t)+.22*e)
 sy=(1-.21*shock(t))*(1-.22*e+.14*S(17,24,t))*(1+.36*S(130,135,t))
 skew=kf(t,(0,0),(7,6),(14,-2),(24,-15),(31,0),(37,18),(44,-23),(51,2),(58,-28),(64,17),(71,0),(79,-17),(84,9),(96,-21),(109,0),(122,0),(126,-22),(131,17),(138,-18))
 # Force a tangent at the root so the centre never leaves the hands.
 if drift>5:
  sx=kf(drift,(5,1.08),(7,1.51),(10,.76),(15,1.03))
  sy=kf(drift,(5,1.025),(7,.55),(10,1.36),(15,1.01))
 if t>132:skew=-21+47*sin(.44*t)
 return G(f'<g transform="skewX({skew})">'+stalks(t,e if t<122 else e*.53)+'</g>',x,y,sx,sy,-7*sin(drift*.78)*S(122,130,t))
def layerhands(t):
 # A shared centre locks the flexed fingers to one side of the bundle.
 a,b,c='','',''
 ex=tension(t);h=shock(t);u=pull(t)
 drag=S(92,120,t)
 # The nearer wrist looms across the lens when its owner's arm contracts.
 orbit=sin((t-75)*tau/31)*S(72,80,t)*S(109,103,t)
 for d in (-1,1):
  approach=kf(t,(0,916),(5,534),(8,253),(12,101),(15,141),(19,83),(24,0))
  squeeze=kf(t,(0,.14),(10,0),(13,.052),(16,.14),(19,.29),(21,.57),(24,.98),(28,.91),(35,.95),(44,1),(52,.87),(64,1),(71,.94),(84,1),(121,.97),(125,.68),(130,.9),(138,.93))
  if t>24:squeeze=min(1.,squeeze+.04*cos(t*.791+d))
  if t<8 and approach>910:continue
  force=1+.26*u*d+.24*d*orbit+.06*cos(.23*t+d)
  if t>122:force*=1-.16*S(122,129,t)
  handart,front,scale,fat,thick=grip(t,d,squeeze,ex,h)
  # Infer the x-distance to the most forward knuckle for this grip.
  reach=181+79*(1-squeeze)**1.36
  ext=ex*(194+11*cos(.47*t+d))
  if t>=122:ext=kf(t,(122,196),(126,398),(130,342),(134,326),(141,521),(143,631))
  pos=d*(reach*fat*force*scale+18+ext+approach)
  y=(-20+42*d)*(1-.69*ex)+d*(8*cos(.4*t)+6*h*sin(1.5*t))+(1-squeeze)*d*34*sin(.2*t)
  if t>122:y+=kf(t,(122,0),(128,-d*75),(133,d*16),(143,161))
  spin= d*(8*(1-squeeze)+5*cos(t*.23+d)) + u*14 + orbit*17
  if t>121:spin+=d*16*sin((t-121)*.39)
  reachscale=force*fat
  w=force*thick
  elbowturn=spin*.52+5*d*cos(.14*t)
  arm=sleeve(t,d,ex,128*sin(t*.215+d)+168*u,h)
  armlayer=G(arm,pos,y,d*scale*force,scale*w,elbowturn)
  # Feather the wrist into the heel of the palm. The outline survives
  # at the two sides while the centre becomes a pair of flexion grooves.
  heel=P('M-13 -22L3 -27L17 -20L18 18L5 24L-12 20Z','#ffdbd7')
  heel+=P('M-1 -24Q5 -17 -6 21L5 22L15 16L19 -16L14 -21L7 -18Z','#e8adab')
  heel+=blade(14,-26,3,20,2.2,I)+blade(4,-12,0,31,1.55,I)
  heel+=blade(-4,-11,-5,14,1.22,'#b56875')
  a+=armlayer+G(handart,pos,y,reachscale,w,spin)+G(heel,pos,y,d*reachscale*scale,w*scale,spin)
  b+=G(front,pos,y,reachscale,w,spin)
  if t>=122:
   angle=d*kf(t,(122,15),(127,79),(132,31),(139,52),(143,16))+13*sin(.28*t+d)
   # Pin the stem between the index and middle fingers, independent of
   # whether the vegetable is already out of frame.
   c+=G(produce.bladeleaf(3 if d<0 else 4,t,0,0,.84,angle),d*(ext+55),y+1,1,1)
 return a,c,b


@lru_cache(1)
def roof():
 # The awnings and power lines roll into an octagonal atrium overhead.
 r=Random(2888)
 a=grad('tugSkylight',(0,-78,1105),(0,'#ffe7ae'),(.27,'#e88660'),(.56,'#326576'),(1,'#0e2232'))
 a+=rect(-2250,-2250,4500,4500,ref('tugSkylight'))
 for h in (277,332,482,725,777,983):
  pts=[(cos(j*pi/6)*h,sin(j*pi/6)*h) for j in range(12)]
  a+=poly(pts,'none','#123441',6 if h==332 else 13)
  a+=poly([(x*.994,y*.994)for x,y in pts],'none','#f7a75a' if h==277 else '#6c949a',3)
 for j in range(12):
  ang=30*j
  k=r.randrange(421,730)
  a+=G(P(f'M-45 -191L-287 -1117L-339 -1101L-56 -193Z','#223c50',I,6)+blade(-49,-207,-242,-989,5,'#ecba78'),0,0,1,1,ang+1)
  b=P(f'M{-k*.268} {-k}Q0 {32-k} {k*.268} {-k}L492 -1775H-494Z',('#a52228','#34495b','#652539')[j%3],I,6)
  for d in range(7):
   x1=(d-3.5)*.0767;x2=x1+.0741
   q=[(x1*k,-k),(x2*k,-k),(x2*1800,-1800),(x1*1800,-1800)]
   co1=['#cb3926','#2b7580','#aa2839'][j%3];co2=['#ffae46','#e7c382','#e5553a'][j%3]
   b+=poly(q,co1 if d%3 else co2,I,2)
   b+=line(x1*k,-k,x1*1500,-1500,2.5,'#f79a4e')
   b+=P(f'M{x1*k} {-k} Q{(x1+x2)*k*.5} {k*(-.81+r.uniform(-.11,.07))} {x2*k} {-k}L{x2*k} {-k-15}L{x1*k} {-k-15}Z',co1 if d%3 else co2,I,4)
   for l in range(5):
    q=r.uniform(0,k*.5)
    b+=blade((x2-.006*l)*(k+q),-k-q,(x1+.04)*(k+q*3),-k-q*3,r.uniform(2,11),I if l%2 else BROWN)
  a+=G(b,0,0,1,1,ang)
  for l in range(3):
   h=r.randint(270,744)
   a+=G(L(f'M{-h*.6} {-h}Q{h*.17} {-h*.41} {h} {-h*.68}',4,I),0,0,1,1,ang)
 return a

def coil(t,power):
 # Bulbs fly on arcs with visual drag along the camera orbit.
 import hall
 a=grad('mkshine',(0,29,151),(0,'#ffe48b',.8),(.27,'#ffc349',.37),(1,'#ff592b',0))
 q=(-2.57*(t-24)-274*power)
 for i in range(12):
  theta=q+30*i+3*cos(.19*t+i)
  rad=436+97*cos(.24*t+i*13.3)+149*cos(pi*i)
  scale=(rad/520)**2
  lamp=G(hall.lamp(),0,-rad,scale,scale,29*sin(.21*t+i))
  lamp=L(f'M5 -1220Q-63 -612 0 {-rad}',4,I)+lamp
  a+=G(lamp,0,0,1,1,theta)
  for h in range(4):
   v=rad+11*h+9*cos(2*t+h)
   ang=radians(theta-90+h*.8)
   d=.11+h*.06+.38*power
   a+=L(f'M{cos(ang)*v:.1f} {sin(ang)*v:.1f} A{v:.1f} {v:.1f} 0 0 1 {cos(ang+d)*v:.1f} {sin(ang+d)*v:.1f}',(1.8+h*.6)*scale,('#e19255','#f5a75d',I,I)[h])
 return a

def slice_space(t,X,Y0,tilt):
 # The pavement drops away to a worm's-eye view.
 s=shock(t);e=tension(t);u=pull(t);turn=S(68,108,t)
 spin=-2.15*(t-20)-208*turn+21*u
 if t<24:
  import hall
  a=zoom(hall.street(t*.031+1.27,.93),960,526,1.38+t*.019,-6*cos(t*.24))
  a+=alpha(rect(0,0,1920,1080,'#131939'),.13+.34*S(5,24,t))
  a+=glaze('mouthFlash',(975,533,805),'#fffbc0',(-40,-40,2012,1200),.92*S(20,24,t))
 else:
  h=.84+.21*s+.13*cos(t*.23)-.13*e
  if t>130:h+=S(130,144,t)*1.2
  a=G(roof(),960-90*u,521+46*sin(t*.24),h,h,spin)
  a+=G(coil(t,turn),960-90*u,521+46*sin(t*.24),h,h)
  a+=alpha(rect(0,0,1920,1080,'#020f29'),.25+.14*e)
  a+=glaze('tugCloud',(X,Y0,915),'#ffee67',(-20,-20,2030,1160),.46*s+.12)
  if t in (24,122):a+=alpha(rect(0,0,1920,1080,'#fff1ba'),.71)
  if t==84:a+=alpha(rect(0,0,1920,1080,'#ffd34c'),.46)
 if abs(u)>.13:
  r=Random(301+t//2)
  for i in range(91):
   x=r.randrange(-160,2131);y=r.randrange(-90,1210)
   a+=blade(x,y,x-884*u*r.uniform(.42,1.31),y+u*r.randint(-241,59),r.uniform(3,23),r.choice((STONE,BONE,I,ORANGE,'#ff9e39')))
 a+=rays(t,X,Y0-101,.47+.36*s+.18*e,I,1.14-.41*s)
 return a

def fragments(t):
 a=''
 r=Random(9836)
 for n,h in ((24,45),(44,31),(64,31),(84,33),(122,65)):
  p=(t-n)
  if not -1<=p<17:continue
  for j in range(h):
   q=r.uniform(0,tau)
   v=r.uniform(.54,1.36)
   z=r.uniform(.18,.81)+.17*p
   dist=(118+37.7*p)*v
   x=dist*cos(q);y=-16+.83*dist*sin(q)+p*p*.89
   prop=r.uniform(.42,1.64)
   c=('#c9fb6a','#389c29','#6bb231',Y,BONE)[j%5]
   if j%4:
    b=P('M-11 -4L-25 -13L-7 -14L17 3L8 6L18 17Z',c,I,2.1)+blade(-12,-8,18,12,2.4,'#7acd30')
    if j%4==2:b=glint(0,0,.49,'#fff7ae')
   else:
    b=O(0,0,6,'#29bfbe',13,I,1.5)+O(-1,-3,3.4,W,6.8)
   a+=G(b,x,y,prop*z*.88,z*.85,60*j+p*v*17)
 return a

def shocklines(t):
 a='';r=Random(t//2+1982)
 for n,scale in ((24,1.),(44,.74),(64,.74),(84,1.),(122,1.14)):
  if not n<=t<n+7:continue
  p=t-n
  strength=S(7,0,p)
  for j in range(60):
   ang=(j+r.uniform(-.25,.25))*tau/60.
   X,Y0=cos(ang),sin(ang)*.83
   inner=53+p*39
   outer=r.uniform(304,682)+p*8
   a+=blade(X*outer,Y0*outer,X*inner,Y0*inner,r.uniform(2,37)*strength*scale,r.choice((BONE,ORANGE,Y,I,'#ec441c')),.72)
 return a

def crackle(t,e):
 if e<.21:return ''
 r=Random(681+t//2)
 a=''
 for d in (-1,1):
  start=kf(t,(20,69),(94,109),(117,244))
  for j in range(3):
   u=d*start*.8
   y=-38+30*j+49*sin(t*.31)
   pts=[(u,y)]
   for i in range(8):
    v=u+d*r.uniform(.76,.9)*23*(i+1)
    y+=r.uniform(-29,27)
    pts.append((v,y))
   path='M'+xy(pts)
   a+=L(path,10*e,ORANGE)+L(path,5.4*e,Y)+L(path,2.5*e,W)
 return a
def torn_paper(t):
 n=t-122
 if n<0 or n>=18:return ''
 a=''
 for d in [-1,1]:
  X=d*(12+57*n);Y0=-23-n*24-11*d*n+3.6*n*n
  flip=sin(.42*n+d*.22)
  tail=[(0,-4),(12,-27),(22,-4),(44,-10),(38,4),(70,21),(31,15),(23,31),(14,11),(8,24)]
  if n<4:
   a+=G(poly(tail,Y,I,.85),0,1,d*1.19,1,9*d)
  pts=[];hi=[];lo=[]
  for j in range(17):
   b=j/16.
   x=247*b*(1-.037*n)
   y=52*flip*(.16+sin(b*4-.4*n)*S(0,4,n)) + (0 if n else (b-.5)*17)
   w=10+4*sin(.36*n+j*.27)
   pts.append((x,y))
   hi.append((x,y-w));lo.append((x,y+w))
  paper=poly(hi+lo[::-1]+[(11,6),(1,-3),(29,-1)],'#fd341a',I,2.7)
  paper+=L('M'+xy([(x,y+2)for x,y in hi]),2,Y)
  for idx in range(2,17,5):
   paper+=G(P('M0 -9L2 -3L8 -3L4 2L5 8L0 5L-5 8L-4 2L-7 -3L-2 -3Z',BONE),*pts[idx],1,.89,-9*n)
  a+=G(paper,X,Y0,d,1,d*(11*n+2))
 return a

def shot(t):
 X,Y0,z,roll=cam(t)
 a=slice_space(t,X,Y0,roll)
 k=tension(t)
 back,loose,front=layerhands(t)
 plate=shocklines(t)+back
 if t>=131:
  r=Random(49+t//2)
  for j in range(43):
   x=r.uniform(-165,165)
   y=(t-131)*(-61)+r.uniform(-67,171)
   plate+=blade(x,y,x*.74,y+(t-130)*r.uniform(16,96),r.uniform(1,7)*S(144,140,t),r.choice((BONE,'#8bf14b','#65fff1')))
 plate+=flying(t,k)+loose+torn_paper(t)+front+fragments(t)+crackle(t,k)
 return a+G(plate,X,Y0,z,z,roll)
