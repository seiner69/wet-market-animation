"""Two slaps on a weighing pan. The pan, finger pads and cabbage roots
share a contact frame. Spring forces pass first into the pan then the leaves.
Positions in local 1920x1080 drawing space, 24 Hz, F336-F383.
"""
from stage import *
import hall, produce as pr, aunt as aa
from functools import lru_cache
N=aa.N;A=aa.A;B=aa.B;H=aa.H; C=aa.C
def J(t,c,w=2.):return exp(-((t-c)/w)**2)
def plus(p,x,y):return (p[0]+x,p[1]+y)
def move(p,x,y,r,s,h=None):
 if h is None:h=s
 ca=cos(radians(r));sa=sin(radians(r))
 return plus(p,x*s*ca-y*h*sa,x*s*sa+y*h*ca)

def span(x,y,X,Y,w,W,fill,out=N,weight=4.7):
 dx=X-x;dy=Y-y;l=max(.01,hypot(dx,dy))
 i,j=-dy/l,dx/l
 return poly([(x+w*i,y+w*j),(X+W*i,Y+W*j),(X-W*i,Y-W*j),(x-w*i,y-w*j)],fill,out,weight)
def glove(k,t,close,flat,swing):
 # Palm facing the camera becomes the back of a hand wrapped over the lip.
 # Each phalanx changes its foreshortening independently.
 r=Random(714+k)
 thumb=P('M74 -51Q100 -64 125 -90Q141 -94 164 -84L193 -79Q210 -57 185 -47L146 -50L105 -14Z',A,N,5)
 thumb+=P('M125 -62Q151 -52 183 -59L190 -48L144 -48L106 -18Z',B)
 thumb+=L('M158 -68L163 -82M121 -75L130 -79',2)
 p=G(G(thumb,-75,51),75,-51,.9,.77,(-25+49*close))
 p+=P('M-19 -36Q6 -54 39 -56Q61 -75 100 -67L141 -50L167 -17L163 18L139 51L113 68Q69 78 39 49L-16 40Z',A,N,5)
 p+=P('M-12 6L14 24L46 25L72 47L127 54L129 68Q67 83 40 48L-13 38Z',B)
 p+=P('M2 -33L20 -44L61 -43L37 -31L86 -32L49 -16L23 -23Z',H)
 p+=hatch(r,61,55,98,67,18,-16,9,1.77,'#b7505f')
 p+=L('M57 -47Q70 -22 61 16M49 -27L47 -17M21 7L15 18M94 28Q72 15 68 3M35 30L57 31',2.7)
 # Finger pads slide vertically down the steel rim, never across the tray.
 for i in range(4):
  h=i/3;X=[108,134,127,98][i];Y0=[-44,-21,14,41][i];R=[21,22,20,18][i]
  angle0=radians((-31+20*i+sin(t*.32+i)*5)*(1-close))
  stretch=(1+.35*swing)*(1-.18*h)
  px=X+[99,106,91,76][i]*cos(angle0)*stretch
  py=Y0+[99,106,91,76][i]*sin(angle0)*stretch
  x1=X+[48,52,46,41][i]*cos(angle0);y1=Y0+42*sin(angle0)
  def blend(a,b):return a+(b-a)*close
  tip=(blend(px,[234,209,169,132][i]),blend(py,95+8*sin(i)-4*flat))
  kn=(blend(x1,[184,184,163,124][i]),blend(y1,[-36,-14,10,29][i]))
  mid=(blend((px+x1)*.5,[226,204,171,133][i]),blend((py+y1)*.5,[6,18,36,57][i]))
  path=[(X-15,Y0),kn,mid,tip]
  v=[R+1,R,R*.88,R*(.87+.12*flat)]
  a=''
  for j in range(3):
   mx,my=path[j+1]
   a+=span(*path[j],mx,my,v[j],v[j+1],A)
   a+=O(mx,my,v[j+1],A,v[j+1]*(1-.22*flat if j==2 else 1),N,5)
  for j in range(3):
   x0,y0=path[j];mx,my=path[j+1]
   a+=span(x0,y0,mx,my,v[j]-.6,v[j+1]-.6,A,'none',0)
   if j<2:a+=O(mx,my,v[j+1]-1,A)
  a+=O(X-9,Y0,R,A)
  for j in range(1,3):
   xj,yj=path[j]
   a+=G(L('M-8 -8Q-14 -1 -8 7M-4 -5L-3 2',2.3)+blade(-5,10,11,11,3.4,C),xj,yj,1,1,aa.ang(path[j-1],path[j]))
  red='#e92b33' if not k else '#fff2e2'
  nail=P('M-13 -8Q-12 -15 7 -10Q14 -7 11 6Q5 13 -13 8Z',red,N,1.7)+L('M-2 -7L5 -6',3,H)
  a+=G(nail,*tip,.75+.25*close,.8,aa.ang(mid,tip))
  a+=blade(X+10,Y0+R*.68,kn[0],kn[1]+R*.75,5,C)
  a+=blade(*kn,mid[0],mid[1]-R*.42,5,H)
  if i==2 and k:
   a+=G(L('M0 -17Q-8 0 0 17',15)+L('M0 -17Q-8 0 0 17',9,aa.GOLD)+O(-4,-5,5,H),kn[0]-9,kn[1],1,1,aa.ang((X,Y0),kn))
  p+=a
 return p

def stream(k,t,start,end,elbow,mag,w0,bend):
 # Swept, variable-width sleeve. A thin trailing middle behaves like a rubber band.
 r=Random(961+k)
 col,shadow,lite=(aa.TURQ,'#00617b','#b1fff3') if k else (aa.RED,'#831433','#ffafa6')
 def centre(u):
  v=1-u;u2=u*u;v2=v*v
  coil=sin(pi*u)*sin(2*pi*u-t*.26)
  wave=65*coil*bend*(1-2*k)
  return [v2*start[0]+2*u*v*elbow[0]+u2*end[0]+wave,v2*start[1]+2*u*v*elbow[1]+u2*end[1]+bend*93*sin(t*.7+5.3*u)*sin(pi*u)]
 def at(u,side=0):
  x,y=centre(u);ax,ay=centre(u-.015);bx,by=centre(u+.015)
  dx=bx-ax;dy=by-ay;d=max(.1,hypot(dx,dy))
  w=(w0*abs(1-u)**1.3+51*mag*u**2+19*sin(u*pi))*(1+.085*sin(21*u+2*k)+.038*cos(97*u+t))
  w*=1-.47*bend*sin(pi*u)+.45*J(u,.27+.21*cos(t*.67),.12)+.27*J(u,.87,.08)
  return x-dy*side*w/d,y+dx*side*w/d
 times=[i/36 for i in range(37)]
 path='M'+xy([at(u,1) for u in times]+[at(u,-1)for u in times[::-1]])+'Z'
 a=P(path,col,N,7)+O(*start,w0*.87,col,w0*.86)
 c=poly([at(u,.24+r.uniform(-.17,.24)) for u in times]+[at(u,1.2) for u in times[::-1]],shadow)
 c+=poly([at(u,-.84+r.uniform(-.08,.1)) for u in times]+[at(u,-1.2) for u in times[::-1]],lite)
 if k:
  for tone,v0,v1 in ((aa.H,-.62,-.18),(aa.GOLD,-.47,-.35)):
   c+=poly([at(u,v0) for u in times]+[at(u,v1) for u in times[::-1]],tone,N,1.6)
 else:
  for i in range(6):
   u=.09+i*.155;m=.42+.89*mag*u*u
   c+=G(aa.rose(i%2),*at(u,.36*cos(i*2.2)),m,m,aa.ang(at(u),at(u+.01))+33*i)
 for j in range(24):
  u=.022+.93*j/24;side=(-1.)**j
  c+=blade(*at(u,side*1.13),*at(u+.081,side*.14),8.6*mag,N)
  c+=blade(*at(u+.007,side*.84),*at(u+.078,side*.05),3.1*mag,shadow)
  if j%2==0:c+=blade(*at(u,side*.64),*at(u+.2,side*.73),4.76,lite)
 trails=''
 for i in range(14):
  u=.12+.053*i;side=(-1)**i
  energy=bend*(.65+.43*cos(t*.68-3*u))+.62*J(t,21,1.74)+.65*J(t,30-5*k,1.45)
  if energy<.21:continue
  x,y=at(u,.72*side)
  X,Y=at(max(0,u-.16),side*(1.1+.71*energy))
  tail=(X-(1-2*k)*r.uniform(61,202)*energy,Y+energy*74*sin(t*.71+u*4.18))
  trails+=blade(x,y,*tail,24*energy,N,.04,.094*side)
  trails+=blade(x,y,*tail,15*energy,col,.03,.094*side)
  trails+=blade(x+6,y+8,tail[0]+12,tail[1]+10,4*energy,N,.04,.094*side)
 a=trails+a
 a+=cut('wristwave'+str(k),path,c)
 return a

def back(n,k,t):
 # Position at the nose, with the hips following a frame and a half later.
 d=1-k*2
 x=kf(t,(0,626),(9,422),(13,543),(17,306),(21,457),(24,379),(31,460),(36,257),(44,-466))
 y=kf(t,(0,670),(9,356),(14,456),(17,338),(21,246),(25,359),(31,468),(38,-81),(45,-543))
 m=kf(t,(0,.22),(8,.61),(12,.81),(17,.61),(21,.74),(25,.71),(31,.98),(36,.85),(45,.43))
 q=kf(t,(0,-22),(8,29),(13,-31),(18,32),(21,47),(30,16),(34,-28),(40,-128),(46,-222))
 x=960+d*(x-960)
 loc=(x,y)
 shoulder=move(loc,-125,115,d*(.39*q),d*m,m)
 spine=kf(t,(0,0),(15,.41),(18,1.19),(23,.64),(30,.28),(37,1.07))
 launch=J(t,16,2.4)+J(t,26,2.8)+J(t,33,2)
 load=J(t,21,1.6)+J(t,30-5*k,1.5)
 pelvis=move(loc,-205*spine-166-107*launch,285-201*spine+144*sin(.49*t)-77*load,d*(q*.62),d*m,m)
 neck=move(loc,-61,104,d*q*.32,d*m,m)
 shoulder=move(neck,-96,44+18*sin(t*.53),d*q*.17,d*m,m)
 # Far leg and arm pinwheel in the opposite direction.
 arm=G(aa.arms(n,k,'flail',True,0,1,None)[0]+aa.arms(n,k,'flail',True,0,1,None)[1],*pelvis,d*m,m,d*(q+29))
 a=arm
 for f in [True,False]:
  a+=G(aa.legs(n,k,'dive',f,(0,0),0),*pelvis,d*m,m,d*(q+51*sin(.27*t+k)))
 a+=cloth(k,pelvis,neck,m,d*(98*sin(t*.49)+45*load),d*69*sin(t*.75),.41*load-.26*launch,.63+.62*launch+.96*load,t)
 a+=span(*neck,x,y,51*m,44*m,'#ffc1af',N,4)
 a+=O(*neck,51*m,'#ffc1af',37*m)
 mood='fury' if t<17 else 'yell' if t<31 else 'shock'
 s=J(t,16,2)+J(t,34,2)
 a+=G(aa.face(n,k,mood,.78),x,y,d*m*(1.16+.31*s),m*(1.16-.22*s),d*(q*.61+6))
 return a,shoulder,m


def slash(n,k,t,u,a0,x,y,z,angle,flex):
 d=1-k*2;start,w0=a0
 wx,wy=move((x,y),-452*d,-19+452*flex,angle,z)
 snap=S(17,21,t)
 off=S(33,41,u)
 freeX=kf(t,(-5,552),(2,443),(7,130),(11,207),(14,380),(17,571),(20,390))
 freeY=kf(t,(-5,670),(2,391),(7,233),(11,734),(15,663),(17,501),(20,375))
 wx+=(960+d*(freeX-960)-wx)*(1-snap)-d*705*off
 wy+=(freeY-wy)*(1-snap)-703*off-92*S(18,20,t)*S(21,20,t)
 mag=(1-snap)*kf(t,(-5,.18),(4,.71),(10,.89),(14,1.61),(17,2.31),(19,1.9))+snap*z+.63*off
 theta=d*kf(t,(0,52),(6,31),(10,-27),(13,-11),(16,-29),(18,24),(20,45))*(1-snap)+(angle-d*degrees(atan(flex)))*snap-d*69*off
 bend=kf(t,(0,.1),(6,.53),(12,1),(17,1),(21,0),(24,.59),(31,.5),(37,1))
 ex=kf(t,(0,191),(7,-23),(11,20),(15,-396),(18,-144),(21,320),(25,-119),(31,-53),(37,51))
 ey=kf(t,(0,408),(8,685),(11,980),(17,690),(21,489),(26,240),(30,850),(37,966))
 elbow=960+d*(ex-960),ey
 wrist=move((wx,wy),-16,0,theta,d*mag,mag)
 a=stream(k,t,start,wrist,elbow,mag,66*w0,bend)
 seam=O(-22,0,41,aa.TURQ if k else aa.RED,46,N,4)+P('M-39 35L-10 42L-7 27L-30 24Z','#00617b' if k else '#831433')
 a=G(seam,wx,wy,d*mag,mag,theta)+a
 close=S(18,21,t)*(1-off)
 flat=J(t,21,1.6)+J(u,30,1.6)
 p=glove(k,t,close,flat,J(t,16,2.7))
 if not k:
  p+=O(-5,0,13,'none',46,N,14)+O(-5,0,13,'none',46,aa.JADE,8)+L('M-15 -7Q-16 -31 -5 -33',3.2,'#ddffb3')
 else:p+=P('M-25 -47L-4 -44L2 45L-18 51Z',aa.GOLD,N,4)
 a+=G(p,wx,wy,d*mag,mag,theta)
 if t>=21 and flat>.27:
  r=Random(56+k)
  fx=''
  for j in range(16):
   t0=r.uniform(.31,2.77);i=r.uniform(26,54);o=i+r.uniform(12,186)*flat
   fx+=blade(i*cos(t0),i*sin(t0),o*cos(t0),o*sin(t0),r.uniform(3,15),[N,aa.GOLD,H][j%3])
  a+=G(fx,*move((x,y),-302*d,76+302*flex,angle,z),d*z,z,angle)
 return a

def shot(n):
 u=n-336
 a=hall.counter()+alpha(rect(0,0,1920,1080,I),.23)
 a+=glaze('lensy',(966,478,917),pr.Y,(0,0,1920,1080),.54)
 a+=alpha(rays(n,960,644,.86,I,1.16),.77)

 z=kf(u,(0,.89),(14,.74),(21,1.08),(25,.9),(27,1.07),(31,1.35),(36,.91),(47,1.14))
 x=kf(u,(0,960),(17,960),(21,887),(24,968),(26,1029),(30,962),(35,942),(47,696))
 y=kf(u,(0,627),(17,668),(21,731),(24,648),(26,721),(28,684),(30,849),(33,566),(36,480),(47,461))
 angle=kf(u,(0,-3),(13,4),(19,0),(21,-14),(24,-6),(26,14),(28,4),(30,-1),(35,-9),(47,-38))
 h=kf(u,(19,1),(21,.72),(24,1),(26,.67),(28,.84),(30,.42),(33,1.25),(37,1))
 floorY=(y+z*(301*h*cos(radians(angle))+269*abs(sin(radians(angle)))))
 a+=O(x+(960-x)*S(30,37,u),floorY+(974-floorY)*S(30,36,u),437*z,'#281934',37*z)
 flex=.094*J(u,21,1.32)+.106*J(u,26,1.31)+.139*J(u,30,1.61)-.084*J(u,33,1.1)
 arms=[]
 for k in range(2):
  t=u-5*k
  backart,start,w0=back(n,k,t)
  a+=unique(backart,'a'+str(k))
  arms.append(slash(n,k,t,u,(start,w0),x,y,z,angle,flex))
 plate=pr.scale();i=plate.index('<path d="M-422 25')
 bent=''
 if flex>.001 or flex<-.001:
  for side in (-1,1):
   reg=f'M{-side} -125H{500*side}V145H{-side}Z'
   bent+=f'<g transform="matrix(1 {side*flex} 0 1 0 0)">'+cut('tray'+str(side),reg,plate[i:])+'</g>'
 else:bent=plate[i:]
 base=G(plate[:i],0,0,1,h)+bent
 a+=G(base+O(0,0,164,'#264853',21),x,y,z,z,angle)
 if u<18:
  a+=G(pr.tag(),1185+1151*S(10,18,u),219-139*S(10,18,u),.58,.58,11+111*S(10,18,u))
 jump=S(33,47,u)
 cx=x+96*sin(radians(angle))+389*jump
 vy=kf(u,(0,1),(20,1),(22,.72),(24,1.12),(27,.67),(28,.81),(30,.43),(34,1.19),(37,1))
 cy=y-99*z*vy-153*jump
 leafrot=angle-jump*99+8*sin(u*.56)
 # Keep roots fixed to the pan until the steel releases.
 sx,sy=move((x,y),0,-79,leafrot,z,z*1.25*vy)
 cx=sx+(cx-sx)*jump
 cy=sy+(cy-sy)*jump
 if 28<=u<42:a+=alpha(rays(n,x,y,.67,H,1.16),S(28,31,u)*S(42,32,u))
 a+=G(pr.bunch(n),cx,cy,z*(1.23+.52*jump+.52*(1-vy)),z*(1.25+.42*jump)*vy,leafrot)
 a+=''.join(arms)
 if u<10:a+=G(pr.bag(n),752-2001*S(-2,11,u),375-166*S(-2,10,u),11.35-5*S(0,12,u),8.85,51+9*u)
 if u>28:a+=pr.wash(n,958,729,(u-28)*69,43)
 return rect(0,0,1920,1080,I)+zoom(a,960,526,1.13-.104*S(2,21,u)+.38*S(29,47,u),4*cos(u*.19))


def cloth(k,hip,neck,z,arc,twist,balloon,snap,t):
 # Cross-sections along a displaced spine. All markings ride their own cloth UVs.
 col,dark,light=(aa.TURQ,'#04536e','#9ffff5') if k else (aa.RED,'#961234','#ff9289')
 dx=neck[0]-hip[0];dy=neck[1]-hip[1];length=max(1,hypot(dx,dy))
 nx=-dy/length;ny=dx/length
 r=Random(27+k)
 def uv(f,g=0):
  w=z*(96 if k else 126)
  bend=sin(pi*f)*(arc+twist*cos(pi*f))
  flow=.88+.19*cos(6.64*f)+balloon*J(f,.43,.22)+.21*J(f,.2,.12)
  flow+=.065*sin(f*29+t*1.12)+.042*sin(69*f+t*.76)
  side=w*g*flow+z*bend
  drag=z*(23*cos(5*f+t*.46)-12*sin(12*f))*g+z*21*sin(t*.59+f*4)*g*g
  return hip[0]+f*dx+side*nx+ny*drag,hip[1]+f*dy+side*ny-nx*drag
 def chain(*pts):return [uv(f,g) for f,g in pts]
 def strip(f,g,h,j,c,edge='none',w=0):
  seq=[f+(g-f)*i/23 for i in range(24)]
  return poly([uv(u,h) for u in seq]+[uv(u,j) for u in reversed(seq)],c,edge,w*z)
 a=''
 for side in (-1,1):
  for j in range(5):
   f=.06+j*.16+.022*cos(t+j);x,y=uv(f,.87*side)
   w=(.22+.78*r.random())*z*snap
   end=uv(f-.09-abs(w/z)*.37,side*(1.15+.55*w/z))
   a+=blade(x,y,*end,28*w,N,.03,.09)
   a+=blade(x,y,*end,16*w,col,.04,.08)
   a+=blade(x+4*z,y+5*z,end[0]+8*z,end[1]+7*z,5*w,N,.02,.12)
 ts=[i/39 for i in range(40)]
 path='M'+xy([uv(v,1) for v in ts]+[uv(v,-1) for v in ts[::-1]])+'Z'
 a+=P(path,col,N,7*z)
 art=strip(0,1,-1.18,-.51,dark)
 art+=strip(0,1,.77,.93,light)
 art+=strip(.02,.079,-1.14,1.17,dark,N,3)
 if k:
  art+=strip(.59,.76,-1.3,1.3,aa.H,N,4)
  art+=strip(.61,.68,-1.3,1.3,aa.GOLD)
 else:
  for j in range(13):
   f=.13+(j//3)*.167;g=[-.71,-.2,.62][j%3]
   mag=z*(.9+.18*sin(j*13))
   art+=G(aa.rose(j%2),*uv(f,g),mag,mag*(.8+.3*sin(j+t*.4)),t*8+j*25)
 seam='M'+xy([uv(u*.76,.17)for u in ts])
 art+=L(seam,11*z,N)+L(seam,5*z,aa.H if k else '#ffab30')
 if not k:
  for j in range(4):
   f=.13+j*.138
   art+=line(*uv(f,-.08),*uv(f,.31),8*z,N)+line(*uv(f,-.08),*uv(f,.31),4*z,aa.AMBER)
   art+=O(*uv(f,.12),6*z,aa.GOLD,6*z,N,1.9*z)
 art+=poly(chain((.91,-.73),(1.02,-.56),(.86,.12),(1.01,.6),(.89,.8),(.67,.14)),dark,N,5*z)
 art+=poly(chain((.98,-.42),(.79,.09),(1,.47),(.89,.07)),aa.H,N,3*z)
 for i in range(17):
  v=.08+.049*i;g=(-1)**i
  art+=blade(*uv(v,g*1.1),*uv(v+.108,g*r.uniform(.14,.78)),r.uniform(5,14)*z,N,.06,.17)
  art+=blade(*uv(v+.022,g*.93),*uv(v+.13,g*.6),2.8*z,light)
 return a+cut('wovencoat'+str(k),path,art)
