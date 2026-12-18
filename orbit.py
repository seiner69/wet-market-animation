"""The airborne market. Objects share a camera orbit, a common gravity and a rotating roof."""
from produce import *
import hall, aunt
from functools import lru_cache
class Orbit:
 def __init__(self,t):
  self.t=t
  self.angle=q=kf(t,(0,0),(10,.19),(30,.55),(54,2.69),(78,4.12),(100,5.63),(120,tau))
  self.c=cos(q);self.s=sin(q)
  self.f=kf(t,(0,1915),(14,1490),(37,1381),(55,1602),(71,1437),(93,1449),(110,1175),(120,1423))
  self.r=kf(t,(0,1290),(8,1730),(24,2117),(48,1872),(63,1807),(95,2021),(112,1675),(120,1423))
  self.phi=kf(t,(0,0),(22,.16),(56,-.17),(88,.21),(120,0))
  self.roll=radians(kf(t,(0,-8),(17,19),(37,25),(68,-29),(82,-22),(100,21),(120,0)))
  self.x=kf(t,(0,1090),(14,935),(41,872),(59,1176),(78,877),(100,998),(120,960))
  self.y=kf(t,(0,291),(13,666),(32,560),(56,467),(75,628),(96,577),(111,549),(120,550))
  self.stack=[]
 def project(self,x,y,z):
  X=x*self.c-z*self.s;Z=z*self.c+x*self.s
  Y0=y*cos(self.phi)-Z*sin(self.phi)
  dep=self.r+Z*cos(self.phi)+y*sin(self.phi);r=self.f/max(5,dep)
  return self.x+(X*cos(self.roll)-Y0*sin(self.roll))*r,self.y+(Y0*cos(self.roll)+X*sin(self.roll))*r,r,dep
 def put(self,pos,obj,size=1,angle=0,fo=1,hero=False,sway=0):
  x,y,p,dep=self.project(*pos);z=size*p
  if dep<300 or x<-700 or x>2620 or y<-650 or y>1680:return
  if not hero and dep<self.r:
   dis=hypot(x-self.x,y-self.y)
   z*=.21+.79*S(161,438,dis)
  if z<.035:return
  art=obj() if callable(obj) else obj
  if sway:art=f'<g transform="skewX({sway:.1f})">{art}</g>'
  self.stack.append((dep if hero else max(685,dep),G(art,x,y,z*fo,z,degrees(self.roll)+angle)))
 def draw(self):
  return ''.join(a for d,a in sorted(self.stack,key=lambda i:-i[0]))
def rot(x,y,z,ang):return x*cos(ang)+z*sin(ang),y,z*cos(ang)-x*sin(ang)
def ceiling(cam):
 t=cam.t;r=Random(4368)
 a=grad('skysm',(0,0,0,1080),(0,'#143748'),(.68,'#377c84'),(1,'#50968c'))+rect(-96,-96,2300,1482,ref('skysm'))
 a+=grad('mkshine',(0,0,151),(0,'#fff6d3',.88),(.3,'#ffae33',.43),(1,'#ff7700',0.))
 a+=glaze('orb',(cam.x,cam.y,941),'#fff4a9',(0,0,1920,1080),.89)
 # Project the steel ribs of a cylindrical skylight in several depth bands.
 off=cam.angle
 for j in range(32):
  an=j*tau/32
  if cos(an-off)<.21:continue
  def pt(r,y,theta=an):
   X,Y0,z,d=cam.project(*rot(0,y,r,theta))
   return X,Y0
  dy=386*sin(j*3.5)
  c=an+tau/32
  if cos(c-off)<.03:continue
  roof=poly([pt(5210,-4100),pt(5210,-4100,c),pt(5240,-1140,c),pt(5240,-1140)],'#5d7882' if j%3 else '#adccc0',I,6)
  for i in range(1,7):
   th=an+tau/32*i/7
   roof+=al(*pt(5210,-4060,th),*pt(5210,-1190,th),2.4,'#384c54')
  a+=roof
  a+=poly([pt(5340,-1200),pt(5340,-1200,c),pt(5340,3950,c),pt(5340,3950)],'#22424c' if j%2 else '#394556',I,4)
  for i in range(4):
   th=an+tau/32*(i+.09)/4;th1=th+tau/32*.18
   a+=poly([pt(5320,-1090,th),pt(5320,-1090,th1),pt(5320,851,th1),pt(5320,851,th)],r.choice(['#ffd889','#ffa654','#e5dfab','#85ccc5']),I,3)
  for y in (-2470,-1120,-958,401,1213):
   a+=poly([pt(5100,y),pt(5100,y,c),pt(5100,y+107,c),pt(5100,y+107)],'#12666a',I,5)
   a+=al(*pt(5100,y),*pt(5100,y,c),4,'#9edace')
  a+=al(*pt(4920,-3360),*pt(4920,2180),25,I)+al(*pt(4920,-3360),*pt(4920,2180),13,'#526f75')
  a+=poly([pt(5180,781),pt(5180,781,c),pt(4040,1101,c),pt(4040,1101)],'#d72625' if j%3 else '#147065',I,7)
  for k in range(4):
   a+=al(*pt(5070,783,an+.047*k),*pt(4040,1101,an+.047*k),9,'#f0b269')
  a+=poly([pt(4040,1101),pt(4040,1101,c),pt(4040,1341,c),pt(4040,1341)],'#8d3135',I,5)
  a+=al(*pt(4200,-1700),*pt(4200,-288+dy),4,I)
  x,y=pt(4200,-288+dy)
  a+=G(hall.lamp(),x,y,.79,.79,degrees(cam.roll)+6*sin(t*.21+j))
  if j%2:
   x,y=pt(3940,1581)
   a+=G(hall.chalk(0,0,499,169,('水产','鲜果','蔬菜','土鸡蛋')[j%7%4],'#f14320'),x,y,.62,.62,degrees(cam.roll)+2*sin(j))
 a+=alpha(rect(0,0,1920,1080,'#06394f'),.45)
 a+=glaze('shaft',(cam.x,cam.y,1072),'#ffe679',(0,0,1920,1080),.68)
 for j in range(51):
  ph=j*2.41+cam.roll
  a+=blade(cam.x+1261*cos(ph),cam.y+1261*sin(ph),cam.x+612*cos(ph),cam.y+612*sin(ph),5 if j%2 else 9,F if j%5 else I)
 return a
al=line
def cracked(t):
 a='';gap=S(24,71,t);z=1+.25*gap;w=77*gap
 a+=G(P('M-13 -40C-62 12 17 46 -21 100Q32 81 23 27Q52 -25 6 -49Z','#d8eabb',I,2)+L('M3 27Q19 61 -4 73',3.7,'white'),0,0,1.01,gap+.25)
 a+=G(P('M-42 -5Q-44 -55 0 -70Q35 -70 45 -10L23 -24L19 -3L2 -13L-17 -4L-27 -17Z','#ffdd9e',I,4)+L('M-27 -32L-19 -46',6,'#fff9c6'),0,-w,1,1,32*gap)
 if gap>0:
  a+=O(0,0,31*gap,'#ff8208',gap*31,I,2.4)+O(-9,-13,13*gap,F,5)
  a+=glint(-18,-20,.32*gap)
 a+=G(P('M-44 -5L-26 -16L-15 -4L4 -11L14 -4L30 -16L43 -8C47 86 -47 85 -44 -5Z','#ffaf55',I,4)+L('M-39 3L20 7L33 -6',5,'#fff1b9'),0,w,1,1,-51*gap)
 return a
def aerial(n):
 t=n-384;v=Orbit(t);r=Random(63901)
 a=ceiling(v)
 if t<8:
  a=hall.counter()+alpha(unique(a,'rise'),S(0,8,t))
 elif t>=106:
  a=unique(a,'orb')+alpha(hall.street(0),S(106,120,t))
 # Stationary whirl, changing angular velocity, camera travels between layers.
 breeze=.16*t if t<9 else 1.44+.023*(t-9)+.121*max(t-107,0)
 u=(t-52)/65.;flight=S(0,19,t);leave=S(91,120,t)
 for i in range(166):
  typ=i%17;phi=i*2.4+.18*breeze;rad=r.uniform(553,2136);y=r.uniform(-1207,1304)
  q=r.uniform(.46,1.26)
  sz=r.uniform(.31,1.05)
  x=rad*cos(phi);z=rad*sin(phi)
  y=y+u*177*q+u*u*370
  pos=(x,y+490*(1-flight)+470*leave,z)
  fo=.27+.72*abs(cos(v.angle*.89+phi))
  angle=i*17+degrees(breeze)*q
  if typ in (0,1,2,3,4):ob=flake;sz*=1.14
  elif typ in (5,6):ob=egg;fo=1
  elif typ==7:ob=yuan
  elif typ in (8,9,10):ob=lambda:leaf(i%5)
  elif typ==11:ob=lambda:bag(t+i)
  elif typ==12:ob=lambda:fish(46+i+t*.3);sz*=.54
  else:ob=lambda:drop(n);sz*=2.3
  if typ in (8,9,10):
   x0,y0,m0,d0=v.project(*pos)
   # The small leaves streak past the sides of the two faces.
   sz*=.16+.84*S(60,259,min(hypot(x0-537,y0-325),hypot(x0-1710,y0-553)))
  v.put(pos,ob,sz*S(120,106,t)*(.36+.64*flight),angle,fo)
 for j in range(27):
  phi=-.9+j*2.29+.07*breeze;rad=r.uniform(481,1738)
  v.put((rad*cos(phi),r.uniform(-693,755),rad*sin(phi)),lambda:glint(0,0,.36+.67*abs(sin(t*.19+j))),.79,0)
 # A few items break out of the dense cloud and fly through the near field.
 q=S(87,115,t)
 deck=len(v.stack)
 v.put((-679-219*u,447-94*u+935*q,-424),scale,1,-29-121*S(0,100,t),.45+.58*abs(cos(v.angle)),False,13*cos(.1*t))
 if len(v.stack)>deck and 27<=t<=109:
  dep,g=v.stack.pop();v.stack.append((max(v.r+95,dep),g))
 v.put((258,-513+30*u,712),lambda:bag(t),1.47,-92+degrees(breeze))
 v.put((-91-u*224,443+55*u,668),yuan,1.2,-19+degrees(v.roll),.95,False,12*sin(.08*t))
 from air_swing import choreograph
 choreograph(v,cracked)
 # Bright uninterrupted green silhouette. Macro approach then match the hand shot.
 s=kf(t,(0,1.72),(17,1.42),(44,1.51),(67,1.29),(94,1.50),(109,1.67),(120,1.15))
 rz=kf(t,(0,-138),(16,-271),(32,-345),(65,-451),(89,-588),(110,-709),(120,-758))
 v.put((0,0,0),bunch(t*.55),s,rz,1,True,8*sin(t*pi/60))
 v.put((-505,95,-966),flake,(1.17+S(0,21,t))*S(118,105,t),degrees(breeze)*1.44)
 v.put((630,42,-792),yuan,.82*S(118,105,t),24+degrees(v.roll),.71,False,19)
 a+=v.draw()
 if t<=10:a+=alpha(rays(n,1058,416,1.17,I,1.34),S(10,0,t))
 return a
