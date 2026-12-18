"""Counterweight poses. Work outward from each finger lock towards the free heel."""
from stage import *
import tug, aunt as A, produce as pr, hall
from spincloth import Coil, spiral, rip
import whirlpool as whorl
from bendink import stroke
import numpy as np
from st_fingers import project, joints
from functools import lru_cache

def add(p,q):return p[0]+q[0],p[1]+q[1]
def sub(p,q):return p[0]-q[0],p[1]-q[1]
def mul(p,v):return p[0]*v,p[1]*v
def lerp(a,b,s):return add(a,mul(sub(b,a),s))
def norm(u):return mul(u,1/max(.0001,hypot(*u)))
def turn(p,a):
 a=radians(a);return p[0]*cos(a)-p[1]*sin(a),p[0]*sin(a)+p[1]*cos(a)
def deg(a):return degrees(atan2(a[1],a[0]))
def v(a,l):return turn((l,0),a)
def ph(t,a,w=4):return exp(-((t-a)/w)**2)
def place(art,p,s=1,r=0,sy=None):return G(art,*p,s,sy if sy is not None else s,r)
def pig(k):return ('#0db9ae','#086888','#85fff6','#153858') if k else ('#ed1930','#a30837','#ff8845','#630e28')
BLACK='#0a0716';PAPER='#fff4c7';SUN='#ffcc23';skin='#ffdbd7'

def tube(a,e,b,w0,we,w1,k,t,leg=False,near=False):
 # Hermite tangents along both bones. Cross-sections flare with camera depth.
 r=Random(731+int(k)*7+int(leg))
 body,shade,light,low=pig(k) if not leg else ('#302646','#14152d','#504c69','#14132c')
 vec1=sub(e,a);vec2=sub(b,e)
 l1,l2=[max(5,hypot(*p)) for p in (vec1,vec2)]
 axis=norm(add(norm(vec1),norm(vec2)))
 if hypot(*axis)<.5:axis=norm(vec1)
 m=mul(axis,min(l1,l2)*.52)
 def spine(u):
  q,c,x,y,z=(u*2,a,e,mul(vec1,1.37),m) if u<=.5 else (u*2-1,e,b,m,mul(vec2,1.12))
  h=q*q
  return add(lerp(c,x,h*(3-2*q)),add(mul(y,q*(1-q)**2),mul(z,h*(q-1))))
 def radial(u):return w0+(we-w0)*S(0,.5,u) if u<.5 else we+(w1-we)*S(.5,1,u)
 def pt(u,h):
  u=max(0,min(1,u))
  normal=norm(sub(spine(min(1,u+.006)),spine(max(0,u-.006))))
  rad=radial(u)*(1+.043*sin(51*u+t*.22)+.038*cos(97*u+t*.4))
  return add(spine(u),mul((-normal[1],normal[0]),h*rad))
 us=[j/36 for j in range(37)]
 def side(h):return [pt(u,h) for u in us]
 path='M'+xy(side(-1)+side(1)[::-1])+'Z'
 outline=max(3.3,min(9,3.45+.037*we))
 art=P(path,body,BLACK,outline*1.31)
 def stripe(h1,h2,color,noise=0):
  return poly([pt(u,h1+noise*r.uniform(-1,1)) for u in us]+[pt(u,h2) for u in us[::-1]],color)
 art+=stripe(.55,1,shade,.24)+stripe(.86,1,low,.1)+stripe(-.81,-.988,light,.13)
 if k:
  art+=stripe(-.29,-.6,PAPER if leg else SUN)+stripe(-.38,-.45,body)
 elif not leg:
  for j in range(8):
   u=.061+j*.116
   X=pt(u,.34*cos(j*2.2))
   size=min(.029*radial(u),(.00190+.0006*sin(j))*(l1+l2))
   art+=place(tug.peony(j%2),X,size,(17*j+deg(sub(spine(u+.014),spine(u-.014)))),size*.79)
   art+=O(*pt(u+.045,-.23),3.2*size,SUN)
 for j in range(19):
  u=.02+.051*j;d=1 if j%2 else -1
  reach=r.uniform(.014,.099)
  art+=poly([pt(u,d*.96),pt(u+reach,d*.17),pt(u+.027,d*.68),pt(u+.021,d*.95)],shade if d<0 else low)
  art+=blade(*pt(u-.014,d*.97),*pt(u+reach,d*.24),outline*.68,BLACK)
  if j%3==0:
   for o in range(4):art+=blade(*pt(u+.007*o,d*.95),*pt(u+.034+.006*o,d*.37),outline*.32,BLACK)
 for j in range(9):
  d=r.choice([-.7,-.43,.44,.78]);u=r.uniform(.05,.81)
  art+=blade(*pt(u,d),*pt(u+.14,d*.9),max(1.42,outline*.5),low if j%3 else light)
 # The fabric bunches together on the inside of the elbow.
 for u in (.445,.473,.49,.533,.552):
  art+=blade(*pt(u,.92),*pt(u-.033,-.35),outline*.99,BLACK)
 if not leg:
  h=w1/60
  cuffs=O(0,0,20,shade,68,BLACK,4)+rect(-21,-65,25,130,low,8,BLACK,3)
  cuffs+=L('M-10 -60V56',7,light)+L('M-16 -53V49',3,PAPER)
  for i in range(-5,6):cuffs+=blade(-18,11*i,-3,11*i-2,2.3,BLACK)
  art+=place(cuffs,b,h,deg(vec2))
 if near or (l1+l2>680 and not leg):
  for j in range(29):
   side0=(-1)**j;u=r.uniform(.2,.99)
   away=mul(norm(sub(spine(u-.02),spine(u))),r.uniform(35,193))
   p=pt(u,side0*(.64+.63*r.random()))
   art+=blade(*p,*add(p,away),r.uniform(1.7,7.2),[BLACK,shade,body,light][j%4])
 return art

def handlock(t,d,depth,ext,shock):
 k=int(d==1)
 close=kf(t,(0,0),(9,.01),(15,.04),(18,.13),(21,.42),(24,1.),(28,.91),(33,.965),(45,1),(54,.9),(64,1),(74,.92),(84,.99),(114,.95),(121,1.),(126,.75),(130,.94))
 sw=1-close
 roll=d*(.25-.16*close+.19*sin(.14*t+.26*d))-.05
 size=(.98 if k else 1.08)
 fore=(-d,-.1*d+.04*cos(.22*t),-.25*sw)
 pose=[(0.,0.,1800.),fore,d,.05+.79*close,.84-.79*close,roll,size]
 J=project(joints(*pose))-tug.hand.O
 h=tug.hand.draw(*pose)
 foreart=tug.hand.overlay(*pose,depth=2320,svg=h,digits=(1,2,3,4))
 def ink(c):
  if not k:c=c.replace('#f3b3b3','#e9283c')
  return G(c,-960,-540)
 # Locate the visible pads, not just the pivot of the wrist.
 sx=depth*(1+.19*shock+.37*ext)
 sy=depth*(1-.155*ext+.13*shock)
 spin=d*(10*sw+3*cos(t*.216+d))+14*tug.pull(t)+8*sin(t*.228)*S(70,83,t)*S(106,101,t)
 if t>121:spin+=d*31*sin((t-121)*.34)
 lockX=(J[1,3,0]+J[2,3,0]+J[3,3,0])/3
 lockY=J[2,3,1]
 contact=(lockX*sx,lockY*sy)
 gap=kf(t,(0,943),(3,711),(7,217),(11,114),(14,166),(18,104),(21,53),(24,0))
 span=ext*201*(1+.22*ext)
 if t>=122:span=kf(t,(122,243),(127,413),(130,374),(136,430),(143,835))
 pad=(d*(gap+span+4),(-11+47*d)*(1-.64*ext)+d*(11*cos(.4*t)+7*shock*sin(1.5*t))+(1-close)*d*52*sin(.24*t))
 if t>122:pad=add(pad,(0,kf(t,(122,0),(127,-d*114),(131,d*26),(143,259))))
 origin=sub(pad,turn(contact,spin))
 # Digit occlusion is interleaved with the stems on closure.
 back=place(ink(h),origin,sx,spin,sy)
 front=place(ink(foreart),origin,sx,spin,sy)
 mark=G(O(-11,5,25,'#3b6135',60),*pad,.94*depth,.72*depth,spin)
 return origin,pad,spin,back,front,sx,sy,mark

def wrist(a,b,d,z):
 # Palm-side articulation and a cuff at the same tangent.
 k=int(d==1);ang=deg(sub(a,b))
 p=P('M-27 -31Q2 -37 82 -39L84 39Q4 28 -28 29Z',skin,BLACK,4.9)
 p+=P('M-19 18L23 24L81 9L84 36L11 29Z','#e2958c')
 p+=blade(12,-28,74,-35,4,'#fffed4')+L('M8 -29L-2 -14M19 -32L9 -13M0 24L19 17',2.5,'#79324b')
 if not k:p+=place(tug.jade(),(33,0),1.03)
 else:p+=L('M39 -34L45 31',5,'#edaf28')+O(39,6,6,SUN,7,I,2)
 return place(p,b,z,ang)
def herohead(t,k,emotion,shake,speed):
 # The jaw and curls trail the skull. Eyes stay on the contested stem.
 ang=sin(.31*t+.23*k)*shake
 a=A.face(t+504,k,emotion,1)
 if speed>.26:
  r=Random(int(t//2)+76)
  m=''
  for j in range(19):
   x=r.uniform(-116,-74);y=r.uniform(-118,99)
   m+=blade(x,y,x-speed*r.uniform(58,272),y+speed*r.uniform(-17,25),r.uniform(2,9),[BLACK,A.HAIR,'#98394b',A.B][j%4])
  a=m+a
 a+=G(drop(t),-107-39*speed,31+23*ang,1.8,1.49*speed+.19,-68)
 return f'<g transform="skewX({-18*speed+6*ang:.2f})">{a}</g>'


def blocking(t,d):
 # Each yank consists of loading the elbow, drawing the shoulder in,
 # whipping the far hip over the head and catching the weight on a heel.
 k=int(d==1)
 def key(*pairs):return kf(t,*pairs)
 diagonal=key((69,0),(73,-9),(77,23),(80,58),(84,121),(87,175),(94,245),(99,333),(102,366),(110,359),(114,360))
 if t<69:diagonal=0
 q=abs(sin(radians(diagonal)))
 yanking=ph(t,44 if not k else 64,6.5)
 yankee=ph(t,45 if k else 65,6.8)
 windup=ph(t,35 if not k else 54,5)
 swing=ph(t,84 if not k else 96,5.3)
 hang=ph(t,90,15)
 strain=S(97,109,t)*S(126,119,t)
 snap=S(121,127,t)
 far=key((0,1146),(17,1049),(25,1220),(32,685),(36,584),(43,711),(50,689),(54,590),(64,691),(71,595),(81,570),(90,575),(99,587),(107,752),(114,693),(119,1180),(124,1180),(128,735),(133,718),(137,896),(143,1610))-q*222
 dist=far+49*yanking-181*yankee-69*swing+56*sin(.52*t+d)*hang+29*sin(.51*t+d)
 ht=key((0,350),(18,287),(27,277),(34,411),(39,273),(44,353),(49,371),(54,469),(59,287),(64,355),(71,404),(78,506),(88,505),(98,483),(108,367),(114,381),(123,253),(131,360),(138,681),(143,690))
 ht+=d*(48*sin(t*.278)+18)-26*yankee-12*yanking-90*hang*d
 w=spiral(t)
 dist=dist*(1-w)+(620-225*q+59*sin(.41*t+d)+35*rip(t))*w
 ht=ht*(1-w)+w*(547+55*d*cos(t*.63+d))
 dist-=114*yankee+52*yanking
 ht+=83*yankee-69*yanking
 center=add((960,540),turn((d*dist,ht-540),diagonal))
 z=key((0,1.3),(24,1.55),(32,.86),(37,.84),(44,.88),(49,.89),(64,.86),(72,.79),(80,.71),(97,.73),(107,.78),(115,.98),(121,1.5),(128,.85),(133,.94),(143,.67))+.22*yanking-.046*yankee+.34*swing-.13*d*sin(.22*(t-77))*hang
 tilt=key((0,34),(29,15),(34,27),(45,3),(50,19),(55,27),(64,1),(73,39),(79,51),(83,82),(93,88),(100,48),(106,-4),(116,-17),(123,-23),(129,-68),(135,-120),(141,-218))
 tilt+=71*yankee-31*yanking+19*windup+28*d*hang*cos(.45*t)+9*sin(t*.46+.1*d)
 stretch=.9+.7*yankee+.29*hang-.22*yanking-.13*windup+.46*strain+.23*snap
 return center,z,diagonal,tilt,stretch,yanking,yankee,swing,hang,windup,snap

def actor(t,d,state,grip,axis,mag,roll):
 eye,Z,diag,tilt,stretch,haul,fling,fly,spin,curl,snap=state
 k=int(d==1)
 def world(p):return add(eye,turn((-d*p[0]*Z,p[1]*Z),diag))
 def local(a):return G(a,*eye,-d*Z,Z,diag)
 suit=Coil(t,d,state);w=suit.whirl
 hip=suit.pt(0,0);skew=suit.slope
 def rooted(p):return suit.pt(*p)
 n=t+504;sh=tug.shock(t)
 bounce=sin(t*.41+d)
 rush=fling+spin*.65+snap*.7
 jet=ph(t,41 if k else 61,3.6)
 m='shock' if fling>.35 or t>=122 or spin>.59 else 'yell' if haul>.12 or t>100 else 'fury'
 # Free hand tries to grab air; the sleeve bends behind the face.
 s0=rooted((-61,-197))
 elbow=add(s0,v(142+72*sin(t*.35+d)+46*fling,146+115*rush))
 hand=add(elbow,v(169+94*sin(t*.35+d-1)+41*fling,153+97*jet+128*fling))
 h=.98+jet*.9+.23*bounce+.5*fling
 if w>.01:
  elbow=lerp(elbow,add(suit.pt(-126,-70),(-119,-d*71)),w)
  hand=lerp(hand,suit.pt(-147-56*sin(t*.54),53),w)
 bulk=suit.tatters()+tube(s0,elbow,hand,48,34+23*w,36*h,k,t)
 bulk+=place(A.reach(n,k,False) if rush>.19 or curl>.5 else A.fist(k),hand,h,deg(sub(hand,elbow))+bounce*27)
 # Knees and heels follow different arcs and arrive several frames apart.
 shoe=''
 for j in (-1,1):
  u=cos(.32*t+2*k+j*1.57)
  base=add(hip,turn((j*47,0),skew))
  kick=fling+spin+.47*snap
  knee=add(base,v(87+skew-42*j+29*u-18*haul,183+84*kick+14*u))
  foot=add(knee,v(109+skew+j*22+35*sin(.32*t+2*k+j*1.57)+44*kick*u,174+112*kick+24*bounce))
  if w>.01:
   knee=lerp(knee,suit.pt(j*(81+40*u),97+17*j),w)
   foot=lerp(foot,suit.pt(j*(118-67*u),189+35*j),w)
  aim=deg(sub(foot,knee))-88
  size=1+.27*j+.13*u+.58*kick
  lunge=ph(t,88 if k else 79,3.3) if j==1 else 0
  if lunge>.009:
   # A heel whips forward and briefly eclipses the overhead view.
   at=add((960,540),turn((d*(446-99*lunge),d*(t-(88 if k else 79))*152+357),diag))
   localheel=turn(sub(at,eye),-diag)
   foot=lerp(foot,(-d*localheel[0]/Z,localheel[1]/Z),lunge)
   knee=lerp(knee,add(lerp(base,foot,.51),(-137,116)),lunge*.94)
   size+=lunge*2.94/Z
   aim=aim*(1-lunge)+lunge*(d*42+(t-(88 if k else 79))*28)
  leg=tube(base,knee,foot,56,46+10*kick+78*lunge,34+.21*size*35,k,t,True)
  sole=j==1 and (kick>.56 or lunge>.16)
  tread=A.sneaker(k,sole)
  if sole:
   for h in range(4):
    tread+=L(f'M{-44+h*4} 15l3 7M{74+h*3} -23l3 6',1.22,BLACK)
   tread+=L('M-51 26L-38 33L-26 32M51 -43L72 -39',1.8,PAPER)
  leg+=place(tread,foot,size,aim)
  if lunge>.18:shoe+=leg
  else:bulk+=leg
 bulk+=place(O(0,0,91,'#2e2442',81,BLACK,5),hip,1,skew)
 bulk+=suit.fabric()
 ht=herohead(t,k,m,sh+.5*fling,rush)
 squish=.33*jet+.15*sh+.15*haul
 # The eyes follow the vegetable. The jaw lags behind the face turn.
 burst=ph(t,43 if k else 63,2.33)+ph(t,130+2*d,2.72)
 surge=w*(.46+.54*cos(.53*t+d))+.29*burst
 if w>.003 or burst>.05:
  def facejet(x,y):
   h=np.clip((y+119)/257,0,1)
   dx=x*(1+.25*burst+.15*surge)+w*(.00295*(y*y-1000))+.18*x*np.sin(.033*y+t*.45)*surge
   dy=y*(1-.21*burst)-d*surge*(x*.65-.0022*x*x)-d*w*(h*h)*54
   return dx,dy
  ht=stroke(ht,facejet)
 yaw=(.48*tilt+13*bounce-22*haul)*(1-w)+w*(d*17+14*bounce+13*sin(t*.43))
 head=place(ht,(0,0),1.03+squish+.27*fly,yaw,1.-.68*squish+.16*fling+.17*fly)
 # The pulling sleeve is solved in screen coordinates, with a projected wrist.
 origin,pad,angle,_,_,wx,wy,_=grip
 b=add(axis,turn(mul(origin,mag),roll))
 z=wy*mag
 c=add(b,v(roll+angle+(180 if d<0 else 0),71*z))
 a=world(rooted((56,-161)))
 length=hypot(*sub(a,c))
 ax=norm(sub(c,a))
 bend=(.67+.33*cos(t*.25+d))*(.91-fling*.89)
 excite=ph(t,34 if not k else 54,3)+ph(t,77 if k else 88,4.5)
 travel=115*cos(.36*t+.5*d)*spin-234*d*w+45*sin(t*.37+d)*fling
 sag=89*bend+114*haul+144*curl+157*excite+travel+48*sin(t*.45+1.6*d)+55*sh
 e=add(lerp(a,c,.53+.21*sin(.28*t+d*1.64)),turn((d*(16*haul+49*curl+36*excite),sag),diag))
 if t<29 or 118<t<126:e=add(c,turn((d*(205+114*bounce),222+223*bounce),roll))
 fat=Z*(49+69*excite+61*curl+29*haul)+23*sh+93*ph(t,84 if not k else 95,3.3)
 arm=O(*a,50*Z,pig(k)[0],50*Z,BLACK,5*Z)+tube(a,e,c,51*Z,fat,49*z,k,t,False,excite>.7)
 arm+=wrist(c,b,d,z*1.11)
 return local(bulk),arm+local(head),local(shoe)


def shot(t):
 X,Y0,old,angle=tug.cam(t)
 shock=tug.shock(t);ex=tug.tension(t)
 pose=[blocking(t,d) for d in (-1,1)]
 diag=pose[0][2]
 a=S(27,33,t)*S(118,112,t)
 if t>122:a=.94*S(122,128,t)*S(142,133,t)
 z=old*(1-a)+a*(1.01+.18*shock+.14*sin(t*.29)+.26*ph(t,84,5))
 z*=1-.24*spiral(t)
 if t>=116:z*=1-.16*ex
 if 32<t<110:
  X=960+(X-960)*.63
  Y0=540+(Y0-540)*.69+68*ph(t,44)+47*ph(t,64)
 if 69<=t<=111:angle=diag+(12*sin(t*.39)+13*tug.pull(t))*S(68,73,t)*S(110,104,t)
 if t>133:
  Y0+=S(133,143,t)*182
  z=kf(t,(133,z),(137,1.11),(141,1.26),(143,1.41))
 # Bring both arm roots back in view while the vegetable is the pivot.
 X+=(960-X)*spiral(t)*.94
 Y0+=(540-Y0)*spiral(t)*.94
 axis=(X,Y0)
 if 74<=t<=103:
  plate=whorl.overhead(t)
 elif 30<=t<74:
  plate=zoom(hall.street(.022*t+1.22,.68),960+105*tug.pull(t),511,1.38+.17*shock+.19*sin(.29*t),-4.5*cos(.18*t)+3*tug.pull(t))
  plate+=alpha(rect(0,0,1920,1080,'#1f153f'),.42)+glaze('sh',(*axis,711),'#ffdd6b',(-50,-50,2020,1210),.35)
  plate+=rays(t,*axis,.9+shock,I,1.1)
 else:plate=tug.slice_space(t,X,Y0,angle)
 bodies=sleeves=hands=leaves=fore=marks=wipe=heels=''
 for k,d in enumerate((-1,1)):
  op=sin((t-74)*tau/29)*S(71,80,t)*S(108,100,t)
  depth=(1.08+.27*pose[k][9]+.23*d*tug.pull(t)+.37*d*op+.12*cos(t*.3+d))*(1-.28*ex)
  if t<12 and not k:depth+=1.09*S(11,0,t)
  gp=handlock(t,d,depth,ex,shock)
  origin,pad,spin,back,front,wx,wy,mark=gp
  if t<7 and not k:
   orig=add(axis,turn(mul(origin,z),angle))
   f=S(1,7,t)
   b=lerp((95+355*t,820-164*t),orig,f)
   depth=5.6+2.63*ph(t,3,2.1)
   size=depth*(1-f)+wx*z*f
   pose0=[(0.,0.,1800.),(1.,0.,-.13-.45*S(1.45,5.63,size)),-1,.05,.95,.18*sin((119+t)*.123)-.27,1.]
   h=tug.hand.draw(*pose0).replace('#f3b3b3','#e9283c')
   r=(-18+8*t)*(1-f)+(angle+spin)*f
   c=add(b,v(r+180,70*size))
   wipe=tube((-146,762),add(c,(-333,438)),c,141,191,48*size,k,t,False,True)
   wipe+=wrist(c,b,d,size)+G(G(h,-960,-540),*b,size,size,r)
   continue
  body,sleeve,heel=actor(t,d,pose[k],gp,axis,z,angle)
  heels+=heel
  bodies+=body
  sleeves+=sleeve
  hands+=back
  if t>=122:
   leaves+=G(pr.bladeleaf(3 if d<0 else 4,t,0,0,.86,d*26+22*sin(.48*t+d)+spin),*pad,1.06,1.09)
  if 20<=t<122:
   for i in range(3):
    marks+=place(L('M-6 -11Q-15 0 -5 12',3.4,'#427127'),add(pad,(-d*14,18*i-19)),.67,0 if d<0 else 180)
  if t>=18:fore+=front
 a=alpha(tug.shocklines(t),.74 if 28<t<113 else .94)+hands+tug.flying(t,ex)+leaves+marks+tug.torn_paper(t)+fore+tug.fragments(t)+tug.crackle(t,ex)
 if t>=131:
  r=Random(49+t//2)
  for j in range(48):
   x=r.uniform(-165,165)
   y=(t-131)*(-61)+r.uniform(-67,171)
   a+=blade(x,y,x*.74,y+(t-130)*r.uniform(16,96),r.uniform(1,7)*S(144,140,t),r.choice((PAPER,'#8bf14b','#65fff1')))
 content=bodies+sleeves+G(a,X,Y0,z,z,angle)+heels+wipe
 if 74<=t<=103:
  view=kf(t,(74,.97),(76,.81),(79,.87),(81,.95),(84,.674),(86,.73),(88,.87),(93,.75),(96,.79),(100,.86),(103,.98))
  plate+=alpha(whorl.rings(t),.61)+whorl.flotsam(t)
  content=zoom(content,960,540,view)+whorl.flotsam(t,True)
 return plate+content
