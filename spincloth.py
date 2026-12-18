"""Helical spine and split-nib tail. Source coordinates run from eye to belt.
All knots, fasteners, printed flowers, and shoulders ride the same surface.
"""
from stage import *
from bendink import stroke
import numpy as np
import aunt as A
def peak(t,x,r):return exp(-((t-x)/r)**2)
def spiral(t):return S(68,79,t)*S(105,97,t)
def rip(t):return .73*peak(t,80,3.6)+peak(t,86,3.8)+1.14*peak(t,95,3.4)
class Coil:
 def __init__(self,t,d,state):
  eye,Z,diag,tilt,stretch,haul,fling,fly,spin,curl,snap=state
  self.t=t; self.d=d; self.k=int(d==1)
  self.whirl=whirl=spiral(t)
  self.haul=haul;self.curl=curl; self.fling=fling;self.snap=snap
  toss=peak(t,134+2*d,4.8)
  self.load=load=whirl+.77*fling+.48*haul+.55*curl+.83*toss+.32*peak(t,108,6)
  self.radius=rr=max(237,hypot(eye[0]-960,eye[1]-540)/Z)
  # The hip trails the head by up to a quarter revolution, then overshoots.
  arc=1.14+.31*cos(.46*t+d)+.36*rip(t)
  self.pitch=lean=radians(tilt+(6*sin(.41*t+d)+14)*fling)*(1-whirl)+(pi if d>0 else 0)*whirl
  self.curve=curv=whirl*d*arc+(1-whirl)*(.70*sin(.46*t+.8*d)*fling-.86*haul+.69*curl*sin(.36*t)+1.49*toss*d)
  self.size=(1-whirl)*295*stretch*(1+.44*fling+.21*curl+.09*haul+.55*toss)+whirl*rr*arc
  self.slope=degrees(lean+curv)
  self.pin=1+.3*haul-.22*fling+.13*toss+.19*curl
  self.lag=1.7*d+t*.47
  self.near=.5+.5*sin(self.lag-1.5)
 def warp(self,x,y):
  u=(y+299)/299
  # Integrate a curved tangent. A second travelling wave pinches the waist.
  m=self.pitch;d=self.d;j=self.t
  a=self.curve
  p=m+a*u
  f=self.load;w=self.whirl
  if abs(a)<.001:
   X=-sin(m)*u*self.size;Y=cos(m)*u*self.size
  else:
   X=self.size/a*(np.cos(p)-cos(m))
   Y=self.size/a*(np.sin(p)-sin(m))
  hold=np.sin(u*pi)
  l=self.lag
  pinch=1+f*(.29*np.cos(7.3*u+l)+.11*np.sin(.035*x+u*13+l))
  stretch=(1-.31*w*hold**2)*self.pin
  jet=hold*(.71*np.sin(4*u-l)+.30*np.sin(8*u+l*.84))
  fold=np.sin(29*u-.57*j+.013*x)+.34*np.cos(.118*x-.29*j+18*u)
  h=x*pinch*stretch+f*(107*jet+6*fold+np.sin(8*u+l)*23*np.minimum(1,3*u))
  v=f*(16*hold*np.sin(x*.018+l)+13*np.sin(.041*x+12*u+l)*hold+.000022*x**3*np.sin(l+u*4))
  return X+np.cos(p)*h-np.sin(p)*v,Y+np.sin(p)*h+np.cos(p)*v
 def pt(self,x,y):
  X,Y=self.warp(x,y)
  return float(X),float(Y)
 def fabric(self):
  k=self.k;t=self.t
  neck=P('M-42 -189L-27 -306L49 -318L76 -210L33 -162Z',A.A,I,6)+P('M-36 -231L-25 -304L55 -288L64 -231L4 -212Z','#ed9690')
  return stroke(A.jacket(k)+neck,self.warp,1+.23*self.load)
 def tatters(self):
  k=self.k;t=self.t;d=self.d
  f=self.load
  if f<.09:return ''
  r=Random(628+17*k+int(t//3))
  base,shadow,hot,deep=('#15bdb1','#07577a','#7afdf1','#0d3352') if k else ('#ed1330','#a30d37','#ff984d','#4a102a')
  art=''
  # Splinters of the jacket extend along the belt tangent. Length, width and
  # dry-brush density peak on different drawings to keep the outline breathing.
  for j in range(47):
   z=r.uniform(-107,105)*(.86 if k else 1.15)
   u=r.uniform(-159,-44)
   reach=f*r.uniform(144,403)*(.69+.51*self.whirl+.52*self.fling)
   if j<6:reach+=46*f
   ht=r.uniform(8,36) if j<9 else r.uniform(.8,5.7)
   p=round(j*1.472,2)
   right=[];left=[]
   for i in range(14):
    h=i/13; g=(1-h)**.87
    v=u+h*reach
    x=z+f*(22*sin(p+5.3*h+.21*t)+11*sin(p*1.3+1.1*h*8+t*.34))*h
    off=ht*g*(.85+.15*sin(35*h+p))
    X,Y=self.pt(x,v);a=self.pitch+self.curve*(v+299)/299
    dx,dy=cos(a)*off,sin(a)*off
    right.append((X+dx,Y+dy));left.append((X-dx,Y-dy))
   color=[shadow,base,deep,base,shadow,base,base,I,deep,I,hot,I,shadow][j%13]
   art+=poly(right+left[::-1],color,I if j<7 else 'none',3.1)
  return art
