"""The two missed grabs. Camera-space Bézier sleeves and articulated 3D hands."""
from produce import *
import aunt as A, st_fingers as hand
from math import *

def pose(t,*keys):
 # Nonuniform Hermite interpolation keeps the actors travelling through each mark.
 for i in range(len(keys)-1):
  a,b=keys[i:i+2]
  if t<=b[0]:
   l,r=keys[max(i-1,0)],keys[min(i+2,len(keys)-1)]
   dt=b[0]-a[0]; f=max(0,(t-a[0])/dt); q=1-f
   return tuple(a[j]*q*q*(1+2*f)+b[j]*f*f*(1+2*q)+f*q*dt*(
      q*(b[j]-l[j])/(b[0]-l[0])-f*(r[j]-a[j])/(r[0]-a[0])) for j in range(1,len(a)))
 return keys[-1][1:]

def marks(t,k):
 # Eyes drive the translation so the strike and the rebound share a contact point.
 if not k:
  X,Y,z,angle=pose(t,(0,-327,784,1.3,-18),(9,367,434,.89,-33),(17,523,301,.78,-5),
    (27,329,400,1.09,34),(36,261,665,1.29,26),(48,519,591,1.13,-9),
    (55,668,397,1.48,-31),(59,607,378,1.62,-12),(61,488,381,1.49,7),
    (65,178,477,1.09,91),(72,375,778,.73,206),(80,675,750,.57,297),
    (84,313,274,.92,317),(89,284,251,.97,346),(95,456,352,.99,338),(103,277,624,1.18,311),
    (111,397,772,1.31,339),(119,680,497,1.73,339))
 else:
  X,Y,z,angle=pose(t,(0,2369,456,1.33,36),(9,1635,377,1.06,24),(17,1427,612,1.26,-15),
    (27,1442,522,.81,24),(36,1537,263,.91,13),(48,1699,342,1.08,-18),
    (56,1664,600,.83,-56),(61,1498,810,.69,-95),(71,1220,445,.56,-199),
    (78,1411,308,.93,-312),(85,1640,232,1.17,-335),(89,1709,749,1.12,-355),(92,1684,580,1.15,-365),
    (100,1552,455,.82,-397),(109,1529,248,1.24,-382),(119,1319,384,1.46,-373))
 return X,Y,z,angle

def spin(t):
 # Two corkscrews, separated by the freeze on the egg. The radius is elliptical
 # in projection because the audience is level with the aisle.
 if t<48:
  return S(5,11,t)*S(34,27,t),tau*S(7,32,t),1
 return S(62,68,t)*S(85,80,t),-tau*S(64,84,t),-1

def frame(t,k):
 x,y,m,angle=marks(t,k)
 d=1-2*k
 u,r,w=spin(t)
 # Vary distance as the pair chase one another past the near and far poles.
 a=r+w*.12*sin(r*3)
 z=m+(1.06-.256*d*sin(a+.7)+.09*cos(3*a)-m)*u
 x+=(962-d*632*cos(a)-x)*u
 y+=(534-d*347*sin(a)-y)*u
 # The head leads, shoulders follows, the back and knees remain on the older arc.
 aa=angle
 if w<0:
  aa=angle-(360*d*S(62,84,t))
 tilt=aa*(1-u)+u*(-w*66+19*sin(a)+9*d)+degrees(r)
 return x,y,z,tilt

def body_path(t,k):
 x,y,z,tilt=frame(t,k)
 d=1-2*k
 u,r,w=spin(t)
 a=r+w*.12*sin(r*3)
 snap=exp(-((t-(48 if k else 61))/3.9)**2)
 # Spatially varying delay: no affine scaling of a fixed coat. Every seam,
 # fold, trouser and shoe samples the same curved centre line.
 def path(s):
  twist=(17*sin(t*.224+2*k)+17*cos(t*.153+k)-27*snap)*s
  angle=tilt+u*(w*66-19*sin(a)-9*d)
  dx,dy=A.rot((-d*321*s*z*(1+.19*cos(.218*t+k)-.31*snap),
    78*z*s+z*sin(pi*s)*55*sin(.19*t+k)),angle+twist)
  lag=w*(1.048+.263*sin(.19*t+.2)+.145*cos(2.2*a))*s
  X=d*(632*cos(a)-608*cos(a-lag))
  Y=d*(347*sin(a)-328*sin(a-lag))
  if 0<u<1:
   # Rotate from one tangent into the other on the selected side of a pole.
   # A straight interpolation of opposing vectors would erase the waist.
   base=atan2(dy,dx)
   da=atan2(Y,X)-base
   sense=-1 if t<20 else -d if t<48 else d if t<72 else 1
   da=sense*((da*sense)%tau)
   radius=hypot(dx,dy)*(1-u)+hypot(X,Y)*u
   return x+radius*cos(base+da*u),y+radius*sin(base+da*u)
  return x+dx*(1-u)+X*u,y+dy*(1-u)+Y*u
 return path,z,(x,y),tilt

def threads(path,s,c=0):
 a=path(s)
 dx,dy=A.unit(path(s-.01),path(s+.01))
 return a[0]-dy*c,a[1]+dx*c

def cloth(t,k,path,z):
 d=1-2*k
 red,shade,high=(A.TURQ,'#034760','#79ffdd') if k else (A.RED,'#851337','#ff7a65')
 phase=.163*t+1.2*k
 u,r,w=spin(t)
 # The outward edge billows. The inner edge compresses into short abrupt folds.
 def width(s):
  swell=.85+.21*sin(pi*s)+.09*sin(phase+11*s)+.065*sin(49*s+phase)
  fold=.88+.12*cos(phase*1.6-7*s+2*u)
  return (112 if k else 137)*z*swell*fold*(1-.14*u)
 def pt(s,c):
  return threads(path,s,-d*c*width(s))
 def art(seq,fill,edge='none',j=1):
  return poly([pt(*p) for p in seq],fill,edge,j)
 def band(a,b,m,n,col,edge='none',j=1):
  return art([(a+i*(b-a)/24,m) for i in range(25)]+[(a+i*(b-a)/24,n) for i in range(24,-1,-1)],col,edge,j)
 a=band(.19,1.036,-1,1,red,I,6.7)
 a+=band(.212,1.02,-.98,-.53,shade)
 a+=band(.307,.94,.78,.923,high)
 # Shadow cut into teeth, disappearing under the flowers and racing stripe.
 for j in range(6):
  s=.39+.11*j
  a+=art([(s,-.18+.14*sin(j)),(s-.07,-.71),(s+.032,-.91),(s-.008,-.63),(s+.068,-.7)],shade)
 for j in range(4):
  s=.41+j*.152
  a+=art([(s,.98),(s-.03,.23),(s+.04,.58),(s+.079,.27),(s+.046,.88)],shade)
 if k:
  # Track jacket yoke with the folded V pulled by opposite shoulders.
  a+=art([(.286,-.98),(.37,-.16),(.361,.47),(.284,.93),(.424,.946),(.5,.26),(.485,-.43),(.42,-.98)],A.H,I,3.3)
  a+=art([(.33,-.98),(.414,-.25),(.397,.55),(.348,.936),(.414,.95),(.482,.21),(.466,-.48),(.41,-.98)],A.AMBER)
  a+=band(.38,.99,.13,.186,A.H,I,2.91)
  for j in range(16):
   s=.46+.03*j
   a+=line(*pt(s,.10),*pt(s+.01,.22),1.7,I)
  a+=art([(.67,-.51),(.88,-.31),(.89,-.56),(.71,-.63)],shade,I,3)
 else:
  for j in range(5):
   s=.32+j*.146
   for i in range(3):
    m=s+.044*cos(i*2+j)
    c=-.6+.58*i+.055*sin(j*2)
    ang=A.ang(path(m-.02),path(m+.02))
    f=width(m)/106
    a+=G(A.rose((i+j)%2),*pt(m,c),f*(1+.54*u),.83*f,ang+39*i)
  a+=band(.43,.99,.258,.346,shade,I,2.4)
  for j in range(3):
   s=.558+j*.14
   a+=line(*pt(s,.072),*pt(s,.543),11,I)+line(*pt(s,.072),*pt(s,.543),6,A.AMBER)
   a+=O(*pt(s,.29),7*z,A.GOLD,6*z,I,2)
 a+=band(.94,1.041,-.989,.997,shade,I,4.5)
 a+=band(.962,.977,-.956,.927,A.H if k else A.AMBER)
 a+=art([(.174,-.8),(.236,-.923),(.4,-.222),(.451,.226),(.373,.59),(.177,.89),(.23,.2)],shade,I,5)
 a+=art([(.19,-.556),(.388,.13),(.4,.26),(.338,.47),(.167,.6)],A.H if k else '#ffbf68',I,3.3)
 for j in range(8):
  s=.35+j*.079; side=1-2*(j%2)
  a+=blade(*pt(s,.988*side),*pt(s+.097,.121*side),6.1,I)
  for m in range(5):
   l=s-.009*m
   a+=blade(*pt(l,.92*side),*pt(l+.048,.496*side),1.97,I)
 return a

def legs(t,k,path,z):
 u,r,w=spin(t);d=1-2*k
 colors=('#332340','#100d23','#53406f') if k else ('#261d39','#0e0a19','#4a4064')
 a=''
 for side in (-1,1):
  swing=.309*t+1.42*k+side*1.47
  m=z*(1-.15*u)
  hip=threads(path,.984,d*side*37*m)
  knee=threads(path,1.35+.104*sin(swing),d*side*100*m+48*m*cos(swing))
  foot=threads(path,1.815+.216*cos(swing),d*side*147*m+106*m*cos(swing-.65))
  kick=S(.38,.98,sin(swing-.64))
  a+=A.limb(hip,knee,foot,(58*m,45*m,30*m*(1+.51*kick)),colors,side,k)
  toe=A.ang(knee,foot)+d*66+42*sin(swing)
  a+=G(A.sneaker(k,kick>.37),*foot,d*m*(.9+kick*.86),m*(1+.66*kick),toe)
 return a

def stream(t,k):
 # A delayed cloth edge traces three previous positions as a narrow ink ribbon.
 u,r,w=spin(t)
 high=A.TURQ if k else A.RED
 a=''
 for j in (2,1):
  tt=max(0,t-j*(1.1+.3*u))
  path,z,_,_=body_path(tt,k)
  for side in (-1,1):
   edge=side*(87 if k else 106)
   def q(i,s):
    f=i/18
    return threads(path,.26+1.28*f,z*(edge+side*s*max(0,1-f)**.9))
   a+=poly([q(i,8) for i in range(19)]+[q(i,-(56 if j==1 else 27)) for i in range(18,-1,-1)],high,I,4.2)
   if j==1:
    a+=poly([q(i,-18) for i in range(19)]+[q(i,-46) for i in range(18,-1,-1)],'#07677a' if k else '#82132f')
    for i in range(5):
     m=i*3+1
     a+=blade(*q(m,3),*q(m+2,-31),6,I)
     if not k:
      a+=G(A.rose(i%2),*q(m,-21),z*.81,z*.48,A.ang(q(m,-21),q(m+1,-21)))
   a+=poly([q(i,19) for i in range(17)]+[q(i,13) for i in range(16,-1,-1)],A.H if k else A.AMBER)
   for i in range(5):
    a+=blade(*q(i*3,24),*q(i*3+4,33),4 if i%2 else 7,I)
 return a

def torso(v,k):
 t=v.t;n=.59*t+3*k;d=1-2*k
 path,z,(x,y),angle=body_path(t,k)
 u,r,w=spin(t)
 hit=exp(-.42*(t-61)**2) if not k else exp(-.19*(t-48)**2)
 sx=d*z*(1-.35*hit+.11*sin(t*.26+k));sy=z*(1+.24*hit-.1*sin(t*.26+k))
 # The free arm whirls over the bent spine.
 pivot=threads(path,.351,-d*z*65)
 ang=A.ang(path(.22),path(.37))+d*(47+73*sin(t*.16+2*k))
 elbow=A.plus(pivot,A.polar(z*(151+78*u),ang+d*23))
 wrist=A.plus(elbow,A.polar(z*(168+121*u),ang-d*44))
 mag=(.92+.26*cos(.202*t+1.27*k))*z
 far=A.limb(pivot,elbow,wrist,((39+11*(1-k))*z,34*z,26*mag),
    (A.TURQ,'#01647a','#71ffce') if k else (A.RED,'#9e1536','#ff6c52'),1,k,True)
 far+=G(A.reach(n,k,False),*wrist,mag,-d*mag,ang-d*62+22*sin(.192*t))
 if not k:
  far+=G(L('M-5 -36Q24 -7 -3 35',13,I)+L('M-5 -36Q24 -7 -3 35',8,A.JADE),*wrist,mag,mag,ang-d*44)
 a=far+legs(t,k,path,z)+cloth(t,k,path,z)
 mood=('shock' if (k and 40<t<63) or (not k and 56<t<84) else 'fury' if t<22 or t>95 else 'yell')
 head=G(A.face(384+t,k,mood),x,y,sx,sy,angle+10+11*sin(.25*t+k))
 v.stack.append((v.r+388,stream(t,k)))
 v.stack.append((min(v.r+55,v.f/z) if not u else v.r+77-35*z,a))
 v.stack.append((392 if k else 395,head))
 return threads(path,.5,d*z*51),z,(x,y)
def sleeve(k,start,stop,h0,h1,bc,ec):
 color,shadow,glow=(A.TURQ,'#06516c','#85ffc4') if k else (A.RED,'#971538','#ff804e')
 p=[start,A.plus(start,bc),A.plus(stop,ec),stop]
 def sample(t,r=0):
  u=1-t
  a,b=(sum(v*w for v,w in zip(vals,(u*u*u,3*u*u*t,3*t*t*u,t*t*t))) for vals in zip(*p))
  x,y=(3*(u*u*(k1-k0)+2*u*t*(k2-k1)+t*t*(k3-k2)) for k0,k1,k2,k3 in zip(*p))
  m=max(hypot(x,y),1)
  w=h0*u+h1*t+(h0+h1)*(.096*sin(pi*t)+.05*sin(pi*t*5)**3)
  return a-r*y*w/m,b+r*x*w/m
 def strip(a,b,c,d,fill,edge='none',w=1):
  return poly([sample(a+(b-a)*i/28,c) for i in range(29)]+[sample(a+(b-a)*i/28,d) for i in range(28,-1,-1)],fill,edge,w)
 a=O(*start,h0,color,h0,I,5)
 a+=strip(0,1,-1,1,color,I,6)+O(*start,h0-2,color)
 a+=strip(.013,.994,.52,.952,shadow)+strip(.03,.92,-.91,-.71,glow)
 for i in range(8):
  f=.09+.105*i
  a+=poly([sample(f-.045,.82),sample(f-.03,.4),sample(f+.004,.59),sample(f-.022,.013),sample(f+.052,.54),sample(f+.067,.32),sample(f+.04,.89)],shadow)
 for i in range(3):
  f=.29+.26*i;d=1-(i%2)*2
  a+=poly([sample(f-.12,.83*d),sample(f-.01,.68*d),sample(f-.039,.48*d),sample(f+.043,.92*d),sample(f-.03,.87*d)],I)
  a+=poly([sample(f-.075,1.004*d),sample(f-.04,1.18*d),sample(f+.018,.97*d),sample(f+.071,1.03*d),sample(f+.063,.965*d)],color,I,2.6)
 if k:
  a+=strip(.018,.91,-.71,-.19,A.H)+strip(.017,.91,-.6,-.4,A.AMBER)
 else:
  for i in range(5):
   t=.085+.18*i
   z=(h0+(h1-h0)*t)/45
   a+=G(A.rose(i%2),*sample(t,.19*sin(i*2)),z,z*.84,A.ang(sample(t-.03),sample(t+.03))+i*46)
 for j in range(2):
  start0=.212+j*.38
  for i in range(14):
   f=start0+.005*i
   a+=blade(*sample(f,.904),*sample(f+.035,.35+.09*sin(i*1.08)),1.86,I)
 for t,d in ((.18,1),(.48,-1),(.51,-1),(.74,1),(.83,-1),(.91,1)):
  a+=blade(*sample(t,d*.985),*sample(t-.086,d*.053),7,I)
  for j in range(5):
   f=t-.007*j-.013
   a+=blade(*sample(f,d*.948),*sample(f-.055,d*.5),2,I)
 a+=strip(.919,1,-.99,.99,shadow,I,5)
 for j in range(13):
  r=-.94+.15*j
  a+=line(*sample(.93,r),*sample(.992,r),2.5,I)
 return a

def rest(t,k):
 # Wrist x, y, perspective, direction, curl, controls relative to shoulder and wrist.
 if k:
  return pose(t,
   (0,2130,620,1.19,14,.13,129,161,144,28),
   (9,1598,678,1.1,16,.36,212,238,117,73),
   (16,1389,877,1.39,26,.04,177,157,156,66),
   (24,1144,632,1.06,11,.05,181,426,285,104),
   (31,1041,404,1.22,-8,.02,204,412,284,8),
   (36,1109,355,1.74,-8,.21,76,473,215,198),
   (40,1167,367,1.98,-12,.54,-41,408,267,155),
   (46,1369,564,2.32,6,.8,232,469,302,114),
   (48,1383,589,2.48,8,.97,252,496,298,107),
   (53,1544,857,2.14,12,.41,181,472,254,142),
   (59,1636,987,1.24,38,.07,257,284,143,51),
   (67,1554,702,.76,83,.21,219,136,41,103),
   (74,1546,463,.7,12,.32,118,275,188,69),
   (78,1284,464,1.28,-9,.01,202,323,209,114),
   (82,1593,613,2.72,-6,.02,381,181,391,27),
   (85,1639,688,4.75,-8,.07,307,211,322,78),
   (87,1429,416,5.16,-12,.05,420,241,340,-72),
   (90,1131,457,3.52,-28,.42,346,377,405,-51),
   (94,1329,918,2.14,-14,.81,204,489,303,54),
   (100,1558,729,1.09,26,.6,203,293,223,107),
   (106,1466,412,1.24,-23,.12,151,392,116,151),
   (114,1367,303,1.36,-31,.07,155,374,153,95),
   (119,1243,429,1.17,-22,.38,182,267,142,52))
 return pose(t,
   (0,-67,673,1.29,-33,.39,-118,167,-141,97),
   (10,367,823,.95,-27,.62,-116,161,-166,92),
   (17,482,542,1.39,-2,.05,-198,351,-219,85),
   (24,716,451,1.14,21,.55,-114,404,-245,207),
   (30,842,647,1.26,18,.23,-107,299,-252,206),
   (36,727,860,1.76,-8,.02,-175,317,-269,151),
   (42,664,855,2.04,-32,.38,-265,246,-273,155),
   (48,578,766,1.77,-44,.88,-146,286,-108,230),
   (54,735,646,1.23,-34,.38,-92,344,-189,214),
   (59,777,601,1.16,-17,.06,-151,252,-203,101),
   (63,549,751,1.52,-4,.02,-97,275,-205,101),
   (70,342,935,1.36,-26,.14,-205,171,-206,111),
   (76,642,398,.76,-76,.03,-358,111,-186,224),
   (82,585,362,.89,-14,.27,-147,261,-123,103),
   (87,548,661,.81,18,.55,-70,207,-145,51),
   (94,561,459,1.28,24,.28,-137,311,-164,107),
   (101,486,821,1.11,-18,.05,-83,201,-193,125),
   (108,521,941,1.54,-42,.05,-218,177,-201,119),
   (113,669,812,1.38,-51,.09,-212,243,-127,163),
   (116,560,910,2.49,-38,.05,-274,331,-239,216),
   (119,95,820,5.6,-18,.05,-601,384,-377,253))


def target(t,k):
 x,y,m,r,c,bx,by,ex,ey=rest(t,k)
 u,theta,w=spin(t)
 d=1-2*k
 # Spiral wrist dives inwards, hooking past the leaves on the near side.
 if u:
  q=theta+w*.32
  X=962-d*399*cos(q)
  Y=534-d*226*sin(q)
  x+=(X-x)*u
  y+=(Y-y)*u
  m+=u*(1.06-.32*d*sin(q)-m)
  r+=degrees(theta)+u*(w*31-r)
  c+=u*(.12+.08*sin(2*q)-c)
  B=A.rot((d*218,d*w*101),degrees(theta))
  E=A.rot((-d*91,d*w*186),degrees(theta))
  bx+=u*(B[0]-bx);by+=u*(B[1]-by)
  ex+=u*(E[0]-ex);ey+=u*(E[1]-ey)
 return x,y,m,r,c,bx,by,ex,ey

def lash(t,k):
 # The old outer seam remains in the air for two or three frames.
 art=''
 for j in (3,2,1):
  n=max(0,t-j*1.12)
  x,y,m,angle,c,bx,by,ex,ey=target(n,k)
  path,z,_,_=body_path(n,k)
  x0,y0=threads(path,.5,(1-2*k)*z*51)
  def curve(u,v):
   h=1-u
   a=x0*h**3+3*u*h*h*(x0+bx)+3*h*u*u*(x+ex)+u**3*x
   b=y0*h**3+3*u*h*h*(y0+by)+3*h*u*u*(y+ey)+u**3*y
   dx=h*h*bx+2*h*u*(x+ex-x0-bx)-u*u*ex
   dy=h*h*by+2*h*u*(y+ey-y0-by)-u*u*ey
   w=v*(z*53*h+m*40*u)/max(1,hypot(dx,dy))
   return a-w*dy,b+w*dx
  color=A.TURQ if k else A.RED
  for side in (-1,1):
   def strip(q,width,col):
    def p(i,c):
     u=i/16
     return curve(u,side*(q+width*c*sin(pi*u)))
    return poly([p(i,0) for i in range(17)]+[p(i,1) for i in range(16,-1,-1)],col,I,2.3)
   art+=strip(.87,.92/j,color)
   if j==1:art+=strip(1.08,.164,A.AMBER if k else '#ff9770')
  if j==1 and not k:
   for i in range(3):
    b=.23+.21*i
    art+=G(A.rose(i%2),*curve(b,-1.38),.87*z,.44*z,A.ang(curve(b-.03,-1.2),curve(b+.03,-1.2)))
 return art

def shock(x,y,t,size):
 art=''
 for i in range(18):
  a=i*tau/18+.09*sin(i*5)
  r=size*(1.07+.29*cos(i*3))
  X=x+r*cos(a);Y=y+r*sin(a)
  art+=blade(X,Y,x+1.73*r*cos(a),y+1.73*r*sin(a),14,I)+blade(X,Y,x+1.65*r*cos(a),y+1.65*r*sin(a),8,'#ffff65')
 return alpha(art,max(.02,1-abs(t)*.27))

def whips(t,k):
 # Tapered strokes follow a delayed path of the knuckles in each local frame.
 marks=''
 for i in range(12):
  f=(i%3)*.51
  u=1-2*k
  def trace(n):
   x,y,m,r,c,*_=target(n,k)
   a=(73+18*(i%4)) if i%3==1 else (207-37*(i%3))
   y0=((-1)**i)*(86+9*(i%6))*(1-.47*c)
   return A.plus((x,y),A.rot((u*a*m*(1-.19*c),y0*m),r))
  a,b,c=[trace(max(0,t-j-f)) for j in (.12,1.5,3.15)]
  dx,dy=A.minus(c,a)
  l=hypot(dx,dy)
  if l<134:continue
  w=(1+1.21*(i%3))*min(1,(l-134)/111)
  z=A.plus(b,(-dy/l*w,dx/l*w));y=A.minus(b,(-dy/l*w,dx/l*w))
  marks+=P(f'M{a[0]:.1f} {a[1]:.1f}Q{z[0]:.1f} {z[1]:.1f} {c[0]:.1f} {c[1]:.1f}Q{y[0]:.1f} {y[1]:.1f} {a[0]:.1f} {a[1]:.1f}',F if i%3 else I)
 return marks

def reach(v,k,state,cracked):
 t=v.t; S0,z,face=state
 v.stack.append((v.r+108,lash(t,k)))
 x,y,m,r,c,bx,by,ex,ey=target(t,k)
 d=1-2*k
 # The long upper arm stays behind the wrist during the rush toward the lens.
 arm=sleeve(k,S0,(x,y),(47 if k else 58)*z,40*m,(bx,by),(ex,ey))
 roll=.18*sin(t*.123)-d*.27
 depth=-.13-.45*S(1.45,5.63,m)
 angles=[(0.,0.,1800.),(float(d),0.,depth),-d,c,1-c,roll,1.]
 h=hand.draw(*angles)
 front=''
 if not k:
  h=h.replace('#f3b3b3','#e9283c')
 if k and 29<=t<=63:
  # Egg follows the palm in local space. The palm stays behind the shell,
  # all four curled fingers are clipped over it until it squirts free.
  dx,dy,sz,theta=pose(t,(4,116,-871,.5,31),(19,173,-568,.94,76),
     (29,103,-483,1.24,87),(36,-144,4,1.06,75),
     (41,-146,7,1.07,84),(48,-125,10,1.06,63),(50,-139,5,1.16,47),
     (55,-258,-128,1.35,-47),(63,-645,-1035,1.6,-198))
  if t<47: item=egg()
  else:item=cracked(26+(t-47)*5)
  front=G(item,dx,dy,sz,sz*(1-.31*exp(-.35*(t-48)**2)),theta)
  if 37<=t<=52:
   fingers=hand.overlay(*angles,depth=2310,svg=h,digits=(1,2,3,4))
   front+=G(fingers,-960,-540)
   if t>=48:
    # Sticky albumen and yolk squeezed out between the curled fingers.
    pull=1+max(t-48,0)*.49
    goo=P('M-160 18Q-182 10 -201 19Q-192 23 -185 23Q-195 25 -214 31C-181 35 -196 44 -220 48Q-183 65 -174 33Q-161 27 -155 19Z','#ff9f10',I,1.1)
    goo+=L('M-179 23Q-198 28 -199 29M-184 35Q-190 48 -208 50',1.9,F)
    front+=G(G(goo,164,-21),-164,21,pull,1.14,4*(t-48))
  if 47<=t<=51:front+=shock(dx,dy,t-48,99+(t-47)*9)
  if 49<=t<=56:
   for i in range(12):
    a=i*tau/12+.19;R=(t-48)*(36+14*sin(i))
    front+=O(dx+R*cos(a),dy+R*sin(a),8,'#ffaf0a',4,I,1.6)
 palm=G(G(h,-960,-540)+front,x,y,m,m,r)
 if not k:
  jade=L('M-7 -45Q18 -9 -3 44',15,I)+L('M-7 -45Q18 -9 -3 44',9,A.JADE)+L('M-4 -39L1 -26',3,'#fafac1')
  palm+=G(jade,x,y,m,m,r)
 # Weave over and under the leaf bundle, exchanging sides only on the clear beats.
 behind=(k and (61<=t<=76)) or (not k and (12<=t<=34))
 dep=v.r+11 if behind else v.f/(m*1.52)
 v.stack.append((dep if behind else min(dep,v.f/z-2),whips(t,k)+arm+palm))

def choreograph(v,cracked):
 t=v.t
 red=torso(v,0);teal=torso(v,1)
 reach(v,0,red,cracked);reach(v,1,teal,cracked)
 if 25<=t<=78:
  fx,fy,m,r=pose(t,(25,2301,951,.45,47),(37,1574,862,.69,5),
    (48,1254,736,.75,-3),(54,1193,176,.8,38),(57,1037,234,.95,8),
    (59,900,355,1.03,-6),(61,587,401,1.25,-22),
    (62,482,440,1.29,-38),(64,517,464,1.34,-111),(69,822,207,1.74,-307),
    (73,1240,-103,1.88,-402),(78,2409,-780,2.2,-579))
  smack=exp(-.39*(t-61)**2)
  f=G(fish(t*1.84),fx,fy,-m*(1-.44*smack),m*(1+.42*smack),r)
  if 57<=t<=60:
   for i in range(8):
    y=fy+116*sin(1.81*i)
    f=blade(fx+22+i*17,y,fx+308+9*i,y-90,3+i%4,F if i%3 else I)+f
  if 59<=t<=64:
   x,y=red[-1]
   f+=shock(x+36,y+33,t-61,149+(t-59)*38)
  if 60<=t<74:
   x,y=587,402
   for i in range(27):
    a=i*2.4+.08
    R=173+(t-60)*(39+24*sin(i))
    f+=G(flake() if i%3==1 else drop(t),x+R*cos(a),y+R*sin(a)+2.3*(t-60)**2,.51,.72,i*37+t*28)
  v.stack.append((v.r+31 if t<52 else (371 if 58<=t<=66 else 580),f))
