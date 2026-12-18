"""《菜市场》 36 seconds at 24 fps. All timing is zero based."""
from stage import *
import aunt, hall
from produce import *
def spines(seed,x,y,m=1,co=Y):
 a='';r=Random(seed//2)
 for j in range(43):
  v=j*2.4;r0=m*r.uniform(104,260);r1=m*r.uniform(300,710)
  a+=blade(x+r0*cos(v),y+.86*r0*sin(v),x+r1*cos(v),y+r1*.9*sin(v),m*r.uniform(6,33),co if j%5 else wh,.22)
 return a
def burst(n,c,x=960,y=540):
 a=grad('sun',(x,y,1080),(0,'#fff595'),(.25,'#ffcc58'),(.58,c),(1,'#170e24'))+rect(-320,-320,2600,1950,ref('sun'))
 a+=spines(n,x,y,2.58,c)+rays(n,x,y,.95,I,1)
 return a
def panel(a,x,y,d):
 return cut(d,x,a)+L(y,19,I)+L(y,5,F)
def duel(n):
 a=burst(n,'#ff3732')
 for k in range(2):
  if k and n<60:continue
  y=kf(n,(48,469),(59,520),(67,294),(84,295),(95,329)) if not k else kf(n,(60,1423),(63,761),(68,815),(84,799),(95,743))
  u=n-14*k
  z=kf(u,(45,2.8),(49,5),(59,4.2),(71,5.7),(78,6.2),(94,9.2))
  if k and n>74:z+=S(74,94,n)*2.4
  d=1-2*k; x=960+d*(-143+133*S(59,83,n))
  b=rect(-30,-30,2010,1180,'#146f67' if k else '#d8281b')
  b+=rays(n,840,y,.95,Y,.66)
  ang=-6+3.7*sin(.15*n)
  b+=G(aunt.face(n,k,'shock' if n<74 else 'fury',.27+.68*S(48,85,n)),x,y,z*d,z,ang)
  if n>=73:
   b+=alpha(rays(n,960,y,.77,I,1.27),.86)
  if k:
   yy=540+617*S(65,60,n)+8*sin(n*.3);cutline=f'M-32 {yy+168}L686 {yy+15}L654 {yy+42}L1368 {yy-94}L1306 {yy-44}L1970 {yy-182}'
   a+=panel(b,cutline+'V1174H-32Z',cutline,'versus')
  else:a+=b
 if n>=74:
  z=S(73,78,n)*(.73+.185*jig(n-77)+.25*S(79,95,n))
  a+=O(950,537,198*z,I,194*z,Y,11)+O(952,540,179*z,'#d23814',173*z,I,4)
  a+=spines(n,960,540,.53,Y)
  a+=G(bunch(n),971,605,z,z,15*sin(n*.225))
 return a
def opening(n):
 z=kf(n,(0,1.27),(6,1.03),(16,1.07),(29,1.02),(46,1.06));x=960
 a=rect(-200,-200,2320,1480,'#234551')+hall.counter()
 a+=alpha(rect(0,0,1920,1080,I),.28)
 a+=glaze('spr',(849,346,801),'#fff477',(0,0,1920,1080),.77)
 a+=alpha(spines(n,825,402,1.33,Y),.49)
 a+=O(964,977,529,I,58)+G(scale(),952,685,1.03)
 a+=O(816,688,182,'#213e37',21)
 a+=G(bunch(n),798,554,1.68,1.52,-13+7*cos(.22*n))
 a+=G(tag(),1252,378,.928+.085*jig(n-3),.951+.119*jig(n-2),11+5*jig(n-4))
 for k,start in [(0,8),(1,19)]:
  if n<start:continue
  d=1-k*2;t=n-start
  x=kf(t,(0,-472),(5,289),(11,208),(24,267),(40,355))
  s=2.32+.17*cos(.23*n)+.4*jig(t-5)
  a+=G(G(aunt.jacket(k),-13,328,1,.93,6)+aunt.face(n,k,'shock' if n<33 else 'fury',1),960+d*(x-960),423+93*k+27*cos(n*.21),d*s,s,d*(16+4*cos(.34*n)))
 if n>=19:
  q=1+.13*jig(n-24)
  a+=G(rect(-309,-72,618,134,I,4)+rect(-303,-67,610,118,'#d61d23',3,I,6)+text('最后一把！',9,-9,110,wh,0,I,12,heavy=.069),953,866,q*S(18,24,n),q,-4)
 a+=alpha(rays(n,960,472,.6,I,1.38),.7)
 return zoom(a,960,490,z,-2.8+3.1*sin(n*.09),960,505)
def scene(n):
 if n>=648:
  import ending
  return ending.pay(n)
 if 336<=n<384:
  import spring
  return spring.shot(n)
 if 384<=n<504:
  import orbit
  return orbit.aerial(n)
 if 504<=n<648:return pulling(n)
 if n<48:return opening(n)
 if n<96:return duel(n)
 return action(n)


from goose import goose,birdhead
def winding(n):
 t=n-96
 a=hall.street(.035*t/24,0)
 a+=alpha(rect(0,0,1920,1080,I),.16)
 for k in [0,1]:
  x=380 if not k else 1550;d=1-2*k
  b=aunt.body(n,k,'ready','fury' if n<115 else 'smug' if n<126 else 'yell')
  h=S(107,130,n)
  a+=O(x+88*h*d,924,309+81*h,I,28)
  a+=G(b,x+d*64*h,918-(1-h*.31)*340,d*(.97+h*.31),1-h*.31,d*3*h)
 a+=O(745+11*t,1002,139,'#36434e',19)+G(goose(n,.46),745+11*t,915,.54)
 a+=alpha(rays(n,960,485,.6,I,1.32),S(110,130,n))
 return zoom(a,960,535,1.2-.19*S(96,109,n)+.13*S(113,132,n),-3.2*sin(t*.18))
def launch(n):
 k=int(n>=150);d=1-2*k;t=(n-132)%18
 a=hall.street(.84*k+.12*S(6,18,t),1)
 background=zoom(a,946,724,1.53,-6*d)
 a=''
 a+=alpha(rect(0,0,1920,1080,I),.38)
 a+=rays(n,1046,590,.57,I,1.3)
 a+=P('M-95 880L381 850L154 776L668 790L338 673L893 726L1310 707L1898 779L1655 803L2039 907L786 981Z','#70d0d1',I,8)
 a+=O(954,808,645,'#15334a',108)
 for j in range(19):
  a+=blade(842+766*sin(j*4),755+91*cos(2.7*j),925+815*sin(4*j),753+91*cos(2.7*j),4.6,F)
 x=kf(t,(0,524),(7,883),(12,863),(15,1475),(18,2877))
 y=kf(t,(0,-371),(4,395),(8,713),(11,657),(18,-177))
 s=kf(t,(0,1.31),(6,.9),(9,.63),(12,1),(17,.81))
 b=P('M-53 -371L36 -337L22 -238L42 -163L35 -109L45 -105L33 -48L19 -17L-42 -24L-57 -65L-42 -88L-54 -96L-51 -126L-63 -171Z','#243249' if not k else '#302e53',I,4)
 b+=P('M-31 -220L-2 -121L-18 -106L24 -93L-19 -73L22 -64L-12 -56L18 -32L-42 -35L-54 -72L-39 -93L-55 -116Z',I)
 b+=L('M36 -207L29 -167L37 -142L32 -100M-52 -136L-36 -124L-46 -105',4,yl if k else '#807095')
 b+=G(aunt.sneaker(k),0,0,1+.4*(1-s),s)
 a+=G(b,x,y,5.4,4.35,14*sin(.35*t)-4-19*S(11,19,t))
 if t>=7:
  p=t-7;rr=Random(73+k)
  for j in range(65):
   X=920+rr.uniform(-1,1)*(227+94*p);Y=868-rr.uniform(21,92)*p+4*p*p
   a+=blade(945+(X-945)*.5,850,X,Y,rr.uniform(3,26),'#e2fff9' if j%3 else '#57e8ff')
   a+=G(drop(n),X,Y,rr.uniform(.42,1.96),1.63,51*sin(j))
 if t>=13:a+=wash(n,709,816,113*(t-11),k)
 return background+G(a,1920 if k else 0,0,d,1)
def action(n):
 if n<132:return winding(n)
 if n<168:return launch(n)
 return chase(n)


def pulling(n):
 import strain
 t=n-504
 a=strain.shot(t)
 sky=''
 for j in range(16):
  w=.28+.17*sin(1.1*j+.046*t)
  p=j*2.41+.023*t+.136*S(73,111,t)*t*.16
  c=[egg,flake,yuan,lambda:leaf(j%6),lambda:bag(n)][j%5]()
  x=960+995*cos(p)
  y=540+631*sin(p*1.0)
  sky+=G(c,x,y,w,w*(.68+.35*sin(p*2)),16*j+t*4.3)
 return a+alpha(sky,.94*S(127,112,t)*S(-4,9,t))


def wind(n,level=1,sign=1):
 r=Random(int(n//2)+21);a=''
 for j in range(int(120*level)):
  x=r.uniform(-100,2220);y=r.uniform(-100,1180);z=r.uniform(.09,1.2)
  if 221<y<844 and j%3:continue
  a+=blade(x,y,x-sign*z*480,y+r.uniform(-20,20),r.uniform(1.3,8),[F,I,'#edfcff',I,I][j%5],.21)
 return a
def detritus(n,drift=1,mix=0):
 # A street-long plume, keeping phase through each camera cut.
 t=n-168;r=Random(1356);a=''
 for j in range(37):
  p=(r.uniform(0,1)+t*r.uniform(.014,.044)*drift)%1
  z=r.uniform(.18,.77)
  x=2376-2913*p
  y=911+252*r.random()-sin(pi*p)*r.uniform(388,1300)+73*cos(pi*4*p+j)
  if x<-250 or x>2180 or y<-140 or y>1274:continue
  if mix:
   if 276<x<1776 and 51<y<835:continue
   z*=1.8
  q=j%7
  ob=leaf(j%5) if q<3 else bag(n+j) if q==3 else yuan() if q==4 else flake() if q==5 else egg()
  a+=G(ob,x,y,z,z*(.58+.39*cos(p*9+j)),j*28+360*p*1.47)
 return a
def trails(n,x,y,scale=1):
 r=Random(6674);a=''
 for i in range(26):
  t=(n*.107+r.random())%1
  x0=x-(75+411*t)*scale;y0=y-(51+52*sin(i))*sin(t*pi)*scale
  a+=blade(x0,y0,x0-r.uniform(20,235)*scale,y0+11,7*scale*(1-t),I if i%4 else F)
  if i%3==0:a+=G(drop(n),x0,y0,.81,1-t,-54)
 return a
from rushbody import flying as loosebody
def sprint(n):
 t=n-168
 a=hall.side(1.34*t/24)
 a+=alpha(rect(0,0,1920,1080,I),.23)
 a+=alpha(wind(n),.79)
 if t>9:a+=alpha(detritus(n),S(9,26,t))
 for k in [1,0]:
  u=t-4*k
  if not k:
   x=kf(t,(0,-357),(10,525),(18,856),(31,477),(46,786),(49,820),(58,1276),(67,1097),(74,1822))
   z=1.19+.12*cos(.172*t);y=1013
  else:
   x=kf(t,(0,266),(12,1227),(21,1287),(38,957),(46,1142),(49,1103),(62,466),(71,-373))
   z=.91+.09*cos(.195*t);y=821
  # The two wake fronts meet, then separate.
  h=.26*exp(-abs(t-48)*.46)
  if t>=50:
   y-=(197 if k else 426)*sin(pi*(t-50)/27)
   z+=.17
  a+=alpha(O(x,1007 if not k else 822,327*z,I,24*z),.88)
  a+=trails(n,x-63*z,y,z)
  pos='run' if t<50 else ('flail' if k else 'dive')
  act=loosebody(n,k,pos,'fury' if t<43 else 'yell' if t>50 else 'shock')
  ang=kf(t,(49,0),(58,-52 if k else -9),(72,-144 if k else 32))
  a+=G(act,x,y-z*(336 if t<50 else 242),z*(1-h),z*(1+h*.11),ang)
  if t>=46 and t<56 and k:
   a+=kapow(1054,390,S(56,48,t)*1.25,n)
 a+=alpha(detritus(n+13,.76,1),S(207,214,n))
 return zoom(a,952,540,1.13+.21*S(205,216,n)*S(233,216,n),-5+7*cos(.084*t))
def surf(n):
 t=n-240
 a=hall.side(1.6*t/24+2.73)
 a+=alpha(rect(0,0,1920,1080,'#062439'),.39)+alpha(wind(n,1.35),.68)
 a+=glaze('flash',(913,653,1000),'#28deed',(0,0,1920,1080),.66)
 for j in range(6):
  x=(j*441-39*t)%2600-300
  y=780+180*sin(.18*t+j)-95*j
  a+=G(fish(n+7*j),x,y,.61,.61,204*sin(.082*t+j))
 a+=wash(n,950,794,(t*47+151)%1080,2)
 if t<11:a+=alpha(kapow(906,774,1.88,n),S(11,2,t))
 # Near fish clears the counter and the rider lands on its spine.
 x=kf(t,(0,219),(9,784),(16,1169),(28,861),(34,889),(42,1432),(48,2550))
 y=kf(t,(0,982),(10,839),(17,823),(20,909),(30,800),(41,714),(48,414))
 z=kf(t,(0,1.04),(11,1.29),(27,1.19),(36,1.48),(48,2.01))
 a+=trails(n,x-121,y,1.9)
 # Water ribbons, drawn from the moving tail.
 a+=G(wave(n),x-z*275,y+49,1.24,1.1,9)
 u=1+.17*cos(t*.2)
 if t>=16:
  travel=S(32,45,t)
  actor=G(loosebody(n,0,'ready','laugh'),-43,-62-331*(.70+travel*.08)-3*sin(n*.49),.705,.70+travel*.08,-5)
 # contact pose in the local space of the carp
 if t<16:
  actor=G(loosebody(n,0,'flail','shock'),-90,-820+509*S(-2,15,t),.81,.81,-441*(1-S(-2,16,t)))
 board=G(fish(n),0,0,1.25,1.09)
 a+=G(actor+board,x,y,z,z,-8-11*sin(.171*t)-13*S(32,45,t))
 a+=wash(n,x-214,y,175+36*(t%19),10)
 for j in range(44):
  q=(j*.243+t*.037)%1
  X=2194-q*2898;yy=904-927*sin(pi*q)*(.68+.68*sin(j*4.)**2)
  s=.4+1.81*sin(j)**10
  if abs(X-x-120*z)<198*z and abs(yy-y+498*z)<183*z:continue
  a+=G(flake(),X,yy,s,s*(.6+.45*cos(q*34)),n*19+j*15)
  if j%5==0:a+=glint(X,yy-12,.72*s)
 a+=G(wave(n+18),x-151,y+147,1.18,.43,3)
 return zoom(a,957,543,1.035+.21*S(32,42,t),-3+4*sin(t*.12))
def tumble(n):
 t=n-288
 a=hall.side(2.6+t*.049)
 a+=alpha(rect(0,0,1920,1080,I),.36)+alpha(wind(n),.66)+detritus(n,.54)
 a+=glaze('sun2',(1018,634,951),'#ff9c18',(0,0,1920,1080),.43)
 # Tray with elastic giant eggs. The middle egg squashes under both heels.
 a+=P('M0 845L1693 774L2111 897L1857 1172L-118 1101Z','#953c29',I,15)
 for i in range(11):
  X=41+195*i
  a+=G(egg(),X,953-43*(i%3),2.08,2.52,13*cos(i*94))
  a+=G(P('M-45 76L-65 -76L53 -63L39 69Z','#f0a752',I,5),X+97,1030,1.31,1.12,7)
 fall=S(-4,12,t);spring=kf(t,(0,1),(10,1),(13,.34),(17,1.54),(20,.87),(26,1.03),(30,.99))
 xx=957+55*sin(t*.26);yy=1048-162*spring
 a+=G(egg(),xx,yy,4.2/(spring**.38),2.8*spring)
 for j in range(32):
  q=(t-12-j*.17)/22
  if q<0:continue
  d=1 if j%2 else -1
  X=976+d*(213+j*7+q*(211+48*j));Y0=951-4*q*(1-q)*(293+184*(j%7))
  z=.55+j%4*.45
  a+=G(egg(),X,Y0,z,z,22*j+n*8.1)
 if t<17:
  x=xx+260*(1-fall)
  y=yy-164*spring-263-849*(1-fall)
  a+=G(loosebody(n,1,'ready','shock'),x,y,.85+.21*(1-spring),.806*(1+.12*(spring-1)),-76*(1-fall))
  if t>=12:a+=alpha(kapow(xx,yy-71,1.22,n),S(17,11,t))
 else:
  x=kf(t,(17,xx),(27,810),(36,1066),(48,1881))
  y=kf(t,(17,351),(25,424),(36,596),(48,498))
  z=.83+.15*sin(t*.23)**2
  a+=G(loosebody(n,1,'flail','yell'),x,y,z,z,kf(t,(17,2),(29,-387),(39,-342),(48,-404)))
 # a plastic bag tumbles over the lens
 if t>=28:
  q=S(28,50,t)
  a+=G(bag(n),2230-1490*q,1162-798*q,.5+q**4*12,.48+q**3*9,-88+134*q)
 return zoom(a,960,532,1.061,-4*cos(.14*t))
def chase(n):
 if n<240:return sprint(n)
 if n<288:return surf(n)
 if n<336:return tumble(n)
 return hitcounter(n)


def wave(n):
 a=''
 for j in range(3):
  v=.6+.4*sin(n*.34+2*j)
  b=P('M11 -9Q-190 -59 -339 -211C-409 -287 -509 -300 -583 -253Q-632 -185 -566 -134Q-609 -209 -518 -216Q-459 -205 -405 -108Q-557 -197 -611 -59Q-696 -158 -777 -164L-927 -28L-1101 82L-187 77Z','#1587bd',J,5)
  b+=P('M11 3Q-238 -34 -336 -188Q-444 -306 -569 -245Q-467 -262 -414 -174L-349 -59L-424 -126Q-571 -179 -609 -43L-618 -72L-743 -109Q-642 9 -462 15L-799 8L-180 58Z','#47dce0')
  b+=P('M-18 -6Q-245 -68 -318 -212L-333 -188Q-350 -261 -424 -257Q-499 -316 -554 -263Q-648 -275 -607 -162L-573 -135Q-604 -222 -527 -219Q-478 -208 -455 -173Q-487 -212 -507 -180Q-456 -177 -406 -110Q-402 -178 -470 -216L-447 -219L-369 -174L-344 -102L-341 -138L-257 -65L-287 -108Q-212 -27 -18 -6Z','#f8fffb',J,2.9)
  for p in range(18):
   u=p*3.78;X=-514+155*cos(u);Y0=-222+83*sin(u)
   b+=O(X,Y0,6+4*cos(p),F)+blade(-350,-77+6*p,-161,-18+p*4,4,F)
  a+=G(b,-264*j,78*j,1,.65+.38*v,-3+3*sin(n*.47+j))
 return a


def hitcounter(n):
 u=n-336
 a=hall.counter()+alpha(rect(0,0,1920,1080,I),.23)
 a+=glaze('lensy',(966,478,917),Y,(0,0,1920,1080),.54)
 a+=alpha(rays(n,960,644,.86,I,1.16),.77)
 a+=O(960,973,468,'#281934',37)
 z=kf(u,(1,1.12),(23,.92),(31,.94),(34,.92),(47,1.14))
 x=kf(u,(0,960),(17,960),(20,904),(25,968),(31,962),(35,942),(47,696))
 y=kf(u,(0,647),(23,693),(28,678),(31,739),(36,580),(47,461))
 angle=kf(u,(0,0),(19,0),(23,-11),(26,0),(29,3),(31,1),(35,-9),(47,-38))
 # A distorted pan and its foliage are driven from the same contact.
 h=1-.25*S(27,31,u)*S(35,31,u)
 a+=G(scale(),x,y,z,z*h,angle)
 jump=S(34,47,u)
 cx=x+96*sin(radians(angle))+389*jump
 cy=y-99*z-153*jump
 a+=O(x,y,164*z,'#264853',21)
 if u<22:
  a+=G(tag(),1230+1151*S(14,22,u),339-139*S(14,22,u),.79,.79,11+111*S(14,23,u))
 if 28<=u<42:a+=alpha(spines(n,x,y,2,F),S(28,31,u)*S(42,32,u))
 a+=G(bunch(n),cx,cy,z*(1.23+.52*jump),z*(1.25+.42*jump)*h,angle-jump*99+8*sin(u*.56))
 for k in [0,1]:
  d=1-k*2
  v=u+(5 if not k else 0)
  tx=x-d*z*403*cos(radians(angle))-890*(1-S(0,26,v))*d
  ty=y+24*z*h-d*z*403*sin(radians(angle))-271*(1-S(8,26,v))
  if u>=32:
   tx-=d*261*S(32,45,u);ty+=355*S(32,45,u)
  s=1.04+.22*S(24,33,u)
  t=aunt.tip(n,k);angle2=d*(8+24*(1-S(14,26,v))-35*S(32,46,u))
  art=aunt.body(n,k,'dive','fury' if u<22 else 'yell')
  a+=G(G(art,-t[0],-t[1]),tx,ty,d*s,s,angle2)
  if 24<=v<=32:a+=alpha(kapow(tx,ty,.54,n),S(32,26,v))
 if u<10:
  a+=G(bag(n),752-2001*S(-2,11,u),375-166*S(-2,10,u),11.35-5*S(0,12,u),8.85,51+9*u)
 if u>28:
  a+=alpha(detritus(n,.96),S(29,38,u))
  a+=wash(n,958,729,(u-28)*69,43)
 return zoom(a,960,526,1.13-.104*S(2,21,u)+.38*S(29,47,u),4*cos(u*.19))
