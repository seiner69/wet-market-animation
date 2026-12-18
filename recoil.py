"""Impact choreography. One coordinate frame per basket. Hands grasp the leaves
first, torsos hit the bin second, feet follow through with a two-frame lag."""
from produce import *
import aunt,hall
from spring import cloth, stream, J
from goose import goose

def points(t,*a):
 return tuple(kf(t,*[(row[0],row[i]) for row in a]) for i in range(1,len(a[0])))

def vel(x,y,z,angle):
 return x+z*cos(radians(angle)),y+z*sin(radians(angle))
def sleeve(k,A,E,W,z):
 col=(aunt.TURQ,'#086078','#77fff3') if k else (aunt.RED,'#991437','#ff6f54')
 return aunt.limb(A,E,W,(49 if k else 56,39+6*z,29*z),col,-1,k,True)
def jade(k,z):
 if k:return G(O(74,-16,8,'#fad645',12,I,2)+O(76,-19,4,F),0,0,z)
 return G(O(-4,0,15,'none',40,I,14)+O(-4,0,15,'none',40,aunt.JADE,9)+L('M-19 0Q-14 -37 1 -35',4,F),0,0,z)

def heap(n,k,t):
 # The offset of the face and the foreshortened shoes are intentionally independent.
 hip=points(t,(-2,535,635),(1,362,578),(4,99,566),(6,103,825),(8,313,766),(11,411,533),(15,257,885),(19,168,1240))
 face=points(t,(-2,683,312),(0,561,284),(3,346,229),(5,246,292),(7,341,585),(8,288,569),(11,170,291),(13,209,329),(17,370,875),(20,314,1183))
 slam=exp(-.32*(t-7.1)**2)+.61*exp(-.54*(t-16)**2)
 X,Y0=hip
 hx,hy=face
 lean=degrees(atan2(hx-X,Y0-hy))
 length=hypot(hx-X,Y0-hy)
 scale=max(.58,length/322)
 width=1.05+.67*slam+.14*sin(t*.68)
 a=''
 # back leg: substantially smaller. Near leg crosses it during recovery.
 for near in (0,1):
  if near:
   A=(X-27,Y0)
   foot=points(t,(-2,592,995,-17,1.36),(0,659,887,-18,1.37),(4,603,488,-68,1.92),(7,555,303,-43,2.53),(9,461,229,-19,2.81),(11,573,378,-3,1.3),(14,602,657,66,.98),(17,510,825,98,.84),(20,477,1124,122,.78))
   knee=points(t,(-2,556,749),(2,444,736),(5,292,635),(8,245,478),(11,541,292),(14,486,686),(18,323,858))
  else:
   A=(X+36,Y0-17)
   foot=points(t,(-2,31,978,28,.86),(1,23,751,28,.89),(4,-144,431,-31,1.31),(7,63,236,-139,1.43),(10,35,285,-161,1.05),(13,58,618,-238,.9),(18,16,1237,-266,.7))
   knee=points(t,(-2,236,785),(2,68,640),(5,71,594),(8,91,475),(11,43,475),(14,91,782),(18,242,1013))
  xf,yf,ang,sz=foot
  leg=whiplash(k,t,A,knee,(xf,yf),near,sz)
  leg+=G(aunt.sneaker(k,True),xf,yf,sz,sz*(.78+.38*near+.12*cos(n*.42)),ang)
  if near:front=leg
  else:a+=leg
 # Trailing arm flings behind the body.
 sh=vel(X,Y0,192*scale,lean-90)
 S0=vel(*sh,79*width,lean+180)
 W0=points(t,(-2,323,129),(1,134,136),(4,2,207),(7,-59,477),(11,113,-71),(14,31,248),(18,17,949))
 A0=vel((W0[0]+S0[0])/2,(W0[1]+S0[1])/2,95,201+43*sin(.35*t))
 a+=unique(stream(k,t+5,S0,W0,A0,.55,48,.49),'far')
 a+=G(aunt.reach(n,k,False),*W0,.91,.88,aunt.ang(A0,W0))
 a+=cloth(k,(X,Y0),vel(X,Y0,length*.77,lean-90),1.09+.36*slam,121*sin(t*.66),91*cos(t*.71),.49*slam-.24*J(t,4,2),.94+.48*slam,t)
 a+=front
 a+=line(*sh,hx,hy,97,I)+line(*sh,hx,hy,84,'#ffc8bd')
 hturn=6*sin(.27*t)+kf(t,(-2,36),(3,14),(7,32),(11,-53),(13,-27),(17,19),(20,81))
 hscale=1.07+.24*sin(.27*t)
 a+=G(aunt.face(n,k,'shock' if t<4 or 9<=t<=12 else 'yell',1),hx,hy,hscale*(1+.31*slam),hscale*(1-.4*slam),hturn)
 # The fist stays on the audience side of the basket rim until the second bounce.
 tip=points(t,(-2,790,516,-14,1.37),(1,735,438,-13,1.27),(4,688,505,-21,1.27),(7,644,748,-11,1.15),(9,468,732,-1,.96),(12,530,328,-65,1.19),(14,574,462,-36,1.21),(18,398,917,14,.99),(20,352,1192,-11,.82))
 wx,wy,turn,mag=tip
 shoulder=vel(*vel(X,Y0,.41*length,lean-90),-77,lean)
 elbow=points(t,(-2,366,552),(2,365,571),(4,395,589),(7,366,777),(10,371,694),(12,418,587),(15,502,801),(19,401,1051))
 close=stream(k,t+9,shoulder,(wx,wy),elbow,.68*mag,69,.45+.34*slam+.16*cos(.42*t))
 palm=G(leaf(k+1),73,-19,.79,.98,-14+31*sin(t*.59))
 palm+=P('M63 -44L79 -41L90 54L79 66L73 58Z','#bdec45',I,2)
 palm+=aunt.fist(k)+jade(k,1)
 close+=G(palm,wx,wy,mag,mag,turn)
 return a,close

def crate(k,t):
 # Ridge compresses under impact, hinged basket bottom stays on tile.
 x=234+13*sin(1.8*t);y=837
 hit=exp(-.51*(t-6.4)**2)+.71*exp(-.44*(t-15.5)**2)
 width=1.74+.45*hit
 h=1.92-.82*hit
 turn=-11*jig(t-6)-7*jig(t-16)
 # Split the crate into inside and rim so the character disappears inside it.
 rear=P('M-174 -78L140 -84L174 0L131 89H-139L-171 3Z','#192435',I,5)
 rear+=P('M-163 -67H136L171 3H-159Z','#182d2c',I,3)
 front=hall.hamper(3 if k else 0)
 front=front[front.index('<path d="M-173'):]
 for i in range(5):
  d=(i-2)*60
  z=1.24+.18*cos(i)
  rear+=hall.use(3 if k else 0,d,-37,z,z,14*i+t)
  if i==0 or i==4:front=hall.use(3 if k else 0,d,-25,z,z,14*i+4*t)+front
 return tuple(G(G(q,0,-96),x,1032,width,h,turn) for q in (rear,front))

def breakwater(n,k,t):
 a='';r=Random(146+k)
 for i in range(29):
  onset=5.49+r.uniform(-.49,2.86);life=t-onset
  sx=r.uniform(44,485);sy=r.uniform(718,834)
  vx=r.uniform(-71,51);vy=r.uniform(42,139)
  if life<=0 or i%6==3 or i in (4,16):continue
  x=sx+vx*life;y=sy-vy*life+6.24*life**2
  if not -110<x<920:continue
  z=r.uniform(.35,1.11)*(.51+min(1,life/4))
  if i%3==0:a+=hall.use(3 if k else 0,x,y,z,z,t*(9+i))
  elif i%3==1:a+=G(flake() if k else leaf(i%5),x,y,z*.54,z*.5,t*14+i*53)
  else:a+=G(drop(n),x,y,z*.87,z*1.48,i*27)
 return a

def ricochet(n):
 u=n-648
 a=hall.street(.27+.017*u,1)
 a+=alpha(rect(0,0,1920,1080,I),.3)+glaze('over',(960,298,812),Y,(0,0,1920,1080),.68)
 a+=rays(n,960,301,.7,I,1.28)
 loft=''
 for k in [0,1]:
  t=u-k*1.6
  rear,front=crate(k,t)
  back,near=heap(n,k,t)
  stack=rear
  if 5<=t<11:stack+=alpha(kapow(261,696,1.37,n),S(10,6,t))
  stack+=back
  stack+=near+front if t>14 else front+near
  stack+=breakwater(n,k,t)
  a+=G(stack,k*1920,0,1-2*k,1)
 x=kf(u,(0,963),(6,926),(14,1010),(20,925))
 y=kf(u,(0,1202),(5,634),(9,423),(16,302),(20,285))
 z=kf(u,(0,2.03),(6,1.17),(12,.68),(19,.61))
 a+=G(bunch(n,False),x,y,z,z,17*u)
 return zoom(a,960,532,1.01+.117*exp(-abs(7-u)*.54)+.094*S(12,20,u),-5*cos(.52*u)+3.7*jig(u-7))


def wingbeat(t):
 z=kf(t,(0,.74),(8,1.37),(18,1.08),(29,1.58),(39,1.41),(44,1.51),(48,1.85),(53,2.06),(60,5.7))
 x=kf(t,(0,1861),(10,1117),(20,1011),(31,1350),(40,872),(45,693),(48,638),(54,1229),(57,1604),(61,2148))
 y=987-163*z-44*abs(sin((756+t)*.64))+S(49,61,t)*325
 y+=63*exp(-.53*(t-45)**2)-99*exp(-.15*(t-49)**2)
 r=4*sin(t*.31)+9*jig(t-45)
 co,si=cos(radians(r)),sin(radians(r))
 return x,y,z,r,x+z*(222*co+85*si),y+z*(222*si-85*co)

def launch(n,k,tipX,tipY):
 d=1-2*k;t=n-756
 if k:
  x,y,z,turn=points(t,(38,1650,558,.89,-11),(41,1797,374,.87,-7),(44,1778,226,.83,-14),(46,1677,238,.88,-16),(49,1604,327,.96,-14),(51,1541,488,1.12,-23),(56,1330,1010,1.5,-35),(59,1126,1721,1.6,-59))
  offx,offy,mag,angle,bow=points(t,(38,125,28,1.08,-1,135),(40,151,-30,1.43,9,119),(42,102,-55,1.66,7,134),(44,11,3,1.84,4,76),(45,-7,0,1.95,3,31),(46,-33,-46,2.07,-8,36),(48,-263,-247,2.25,-26,159),(51,-618,-309,2.96,-39,135),(54,-1055,-82,2.91,-34,112),(59,-1887,632,2.18,-21,61))
  # The point of the tail crosses the fingertip at frames 800 and 801.
  tx,ty=tipX+offx,tipY+offy
 else:
  x,y,z,turn=points(t,(32,281,552,.76,-12),(35,196,412,.79,-5),(38,88,321,.93,2),(41,78,316,.96,6),(44,93,302,1.12,10),(48,134,462,1.36,34),(51,75,678,1.55,44),(56,-17,1291,2.01,58),(59,20,1650,2.22,65))
  tx,ty,mag,angle,bow=points(t,(32,708,579,1.31,-7,134),(34,771,595,1.54,3,184),(37,911,662,1.83,12,121),(39,1003,583,2.11,13,149),(42,1065,275,1.97,-24,99),(45,1092,201,1.69,-22,11),(49,1013,624,1.91,-4,95),(53,697,1140,2.18,5,123),(59,511,2045,1.71,19,101))
 co,si=cos(radians(turn)),sin(radians(turn))
 dx=(tx-x)*co+(ty-y)*si
 dy=(ty-y)*co-(tx-x)*si
 runner=cannon(n,k,dx/(z*d),dy/z,mag,angle,bow)
 return O(x,933,264*z,I,29*z)+G(runner,x,y,z*d,z,turn)

def feathers(t):
 a=''
 if t<45:return a
 x0,y0=wingbeat(45)[4:]
 r=Random(43)
 fluff=P('M-44 2Q-37 -23 1 -29L-5 -20L9 -30Q39 -32 65 -16L52 -15L60 -9Q37 8 14 10L9 5L10 14Q-31 23 -44 2Z',F,I,4)
 fluff+=P('M-39 4L54 -14Q33 4 18 6L15 0L12 11L-13 12Z','#b8d5d8')
 fluff+=L('M-61 6Q-9 7 44 -14',3,'#2e4554')
 for i in range(11):
  h=max(0,t-45-.22*i)
  vx=r.uniform(-73,89);vy=r.uniform(-106,26)
  x=x0+vx*h+3.8*h*h;y=y0+vy*h+4.34*h*h
  mag=r.uniform(.48,2.06)*S(0,3,h)*(1+.076*h)
  if mag>.01:a+=G(fluff,x,y,mag,mag*(.24+.76*abs(sin(.41*h+i))),i*33+27*h)
 return a


def whiplash(k,t,hip,knee,foot,near,sz):
 # The shin tapers away from a bent thigh, then opens back out at the sneaker.
 # The knee moves through the spline independently of the slipstream fringe.
 col,dark,light=('#302644','#14142a','#5c547c') if k else ('#27203d','#130f20','#5b4e68')
 r=Random(559+k)
 def center(u):
  f=1-u
  coil=sin(2*u*pi)*sin(u*pi)
  return (hip[0]*f*f+knee[0]*2*f*u+foot[0]*u*u+53*coil*cos(t*.44),hip[1]*f*f+knee[1]*2*f*u+foot[1]*u*u+68*coil*sin(t*.52))
 def at(u,side=0):
  x,y=center(u)
  dx,dy=aunt.minus(center(u+.005),center(u-.005))
  v=max(.5,hypot(dx,dy))
  w=(71*abs(1-u)**1.66+32*sz*u**1.64+15*sin(pi*u)+24*J(u,.36,.135))*(1+.105*sin(27*u+.85*t))
  return x-dy*side*w/v,y+dx*side*w/v
 a=''
 for j in range(9):
  u=.15+j*.075
  side=(-1)**j
  x0,y0=at(u,side*.83)
  X,Y=at(u-.14,side*(1.81+.4*cos(.63*t+j)))
  Y+=91*sin(.41*t)
  a+=blade(x0,y0,X,Y,27,I,.02,-.11*side)+blade(x0,y0,X,Y,17,col,.02,-.11*side)
 ts=[i/35 for i in range(36)]
 path='M'+xy([at(u,1) for u in ts]+[at(u,-1) for u in ts[::-1]])+'Z'
 a+=P(path,col,I,7)
 art=poly([at(u,-.33+.21*cos(31*u+t))for u in ts]+[at(u,-1.2) for u in ts[::-1]],dark)
 art+=poly([at(u,.63+.07*sin(28*u)) for u in ts]+[at(u,.94) for u in ts[::-1]],light)
 if k:
  art+=L('M'+xy([at(u,.51) for u in ts]),14,F)+L('M'+xy([at(u,.46)for u in ts]),7,aunt.TURQ)
 for j in range(31):
  u=.066+j*.028;s=(-1)**j
  art+=blade(*at(u,1.12*s),*at(u+.084,s*r.uniform(.17,.67)),r.uniform(3,12),I,.04,.11)
  if j%3==0:art+=blade(*at(u,.83*s),*at(u+.145,s*.54),3.2,light)
 art+=line(*at(.93,-1.1),*at(.93,1.1),12,I)
 art+=line(*at(.91,-1.1),*at(.91,1.1),4,light)
 return a+cut('slip'+str(k)+str(near),path,art)


def sprinter(n,k):
 # Keep each foot on its own support cycle while the shirt, head and throwing arm
 # use three different delays. Face expressions always use the film frame.
 m=n+3*k; u=m*pi/6
 loc,tilt,angle,h=aunt.stance(m,k,'run')
 neck=aunt.rot((13,-226*h),tilt+9*sin(u))
 thrust=.5+.5*cos(2*u-1.5)
 x,y=aunt.minus(aunt.eyes(m,k,'run'),loc)
 x+=46*sin(u+.6);y+=15*cos(2*u)
 a=''
 for far in (True,False):
  side=1 if far else -1
  hip=side*30,0
  knee,foot,ang,z,sole=aunt.stride(m,not far,k,loc)
  stretch=1+.27*max(0,-foot[0]/254)
  foot=foot[0]*stretch,foot[1]
  knee=knee[0]*(1+.19*stretch),knee[1]+12*cos(u)
  art=whiplash(k,m,hip,knee,foot,int(not far),z)
  art+=aunt.shoeat(k,foot,ang,z*(1+.39*sole),sole)
  a+=art
  top=aunt.plus(neck,(side*57-51,53))
  el,W,turn,mag,show=aunt.armplan(m,k,'run',far,top)
  wind=.42+.19*sin(2*u)
  mag*=1+.26*max(0,sin(u-.9))
  W=(W[0]+53*sin(u*2),W[1]+44*cos(u))
  arm=stream(k,m,top,W,el,mag*.59,51 if k else 62,wind)
  hand=aunt.reach(n,k,not far) if show else aunt.fist(k)
  arm+=G(hand+jade(k,1),*W,mag,-mag if far and show else mag,turn)
  if far:a+=unique(arm,'far')
  else:near=arm
 a+=cloth(k,(0,0),neck,1.,88*sin(2*u-.95),70*sin(u),.41*thrust-.27,1+.28*thrust,m)
 a+=line(*neck,x,y,84,I)+line(*neck,x,y,74,'#ffc6b9')+near
 a+=G(aunt.face(n,k,'yell',.95),x,y,1.1+.19*thrust,1.07-.16*thrust,angle+11*sin(u))
 return G(a,*loc)

def cannon(n,k,tx,ty,mag,angle,bow):
 # The hand is the terminal constraint: solve from the fingerprint backwards.
 t=n-756
 flight=t-32-6*k
 hit=J(t,45,1.4)
 recoil=J(t,48,2.4)
 phase=flight*.59
 x=kf(flight,(0,205),(3,290),(6,355),(9,252),(14,280),(17,350),(20,255))
 y=kf(flight,(0,-213),(3,-128),(6,-96),(10,-148),(14,-79),(18,-195),(21,-38))
 neck=x-104,y+48
 sh=(x-193,y+158)
 # Back arm flaps behind the emerging profile.
 A=x-162,y+29
 W=(-73+174*cos(phase-.46),-233+127*sin(phase))
 elbow=(-95+131*sin(phase),-83+63*sin(phase+.8))
 a=unique(stream(k,flight+1,A,W,elbow,.54,46,.44),'back')
 a+=G(aunt.reach(n,k,False),*W,.85,.88,aunt.ang(elbow,W))
 for near in (0,1):
  h=phase+near*pi
  foot=(-342+124*cos(h-.6),241*sin(h-.25)+8)
  knee=(-137+57*cos(h),69*(1-2*near)+73*cos(h))
  mult=.9+.84*near*(.6+.43*sin(h))
  a+=whiplash(k,t,(0,(1-2*near)*24),knee,foot,near,mult)
  a+=aunt.shoeat(k,foot,-53+43*sin(h),mult,near)
 a+=cloth(k,(0,0),neck,1.08+.22*hit,124*cos(.74*flight),101*sin(.64*flight),.48*hit-.31*recoil,1.31+.53*hit,flight)
 a+=line(*neck,x,y,93,I)+line(*neck,x,y,84,'#ffc6b9')
 wx,wy=aunt.minus((tx,ty),aunt.rot((166.43*mag,1.22*mag),angle))
 elbow=(.57*sh[0]+.43*wx+67*cos(.6*flight),.57*sh[1]+.43*wy+1.72*bow)
 a+=stream(k,flight+3,sh,(wx,wy),elbow,mag*.64,64,.63+.19*sin(phase))
 a+=G(aunt.face(n,k,'shock' if n>=795 else 'yell',.47),x,y,1.08+.22*hit,1.04+.23*recoil-.19*hit,9+15*cos(.47*flight))
 a+=G(aunt.reach(n,k,True)+jade(k,1),wx,wy,mag,mag,angle)
 return a
