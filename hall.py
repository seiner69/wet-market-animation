"""Dawn at the municipal wet market. All layout in 1920x1080 plate space."""
from stage import *
from functools import lru_cache
from math import sin,cos,pi,floor
from random import Random

ink0='#11152a';dark='#1e3340';gr='#26515a';sea='#387578';mil='#88c4a9';foam='#f9ebbc';wt='#fff9cd';sun='#ffbf54';fl='#f54125';rust='#972337';wood='#9e5542'
def wire(p,q,w=2,c=ink0):return line(*p,*q,w,c)
def use(id,x=0,y=0,z=1,h=None,r=0):return G(f'<use xlink:href="#mk{id}"/>',x,y,z,h,r)
def current(i):return f'url(#mk{i})'
def seal(i,a):return f'<defs><g id="mk{i}">{a}</g></defs>'
def lamp():
 a=O(0,18,32,sun,34,ink0,4)+O(0,22,24,wt,26)+O(0,22,17,'#fff')
 a+=P('M-79 9L-68 -3L-41 -13Q-34 -46 -21 -51H20Q33 -47 39 -14L66 -2L81 8L78 16Q-5 6 -76 16Z',fl,ink0,4)
 a+=P('M-79 9L-64 0L-35 -11L-25 -34L-19 -26L-31 -4L35 0L19 -45L34 -35L41 -15L72 3L78 10L9 6Z',rust)
 a+=P('M-17 -50L-14 -65H11L15 -50Z',dark,ink0,3)
 a+=L('M-24 -20L-13 -40L14 -42M-69 4L15 1',3.2,foam)
 return a+O(0,29,151,current('shine'))
def goods(j):
 if j==0:
  a=P('M-40 3C-41 -42 -8 -38 1 -35C26 -45 49 -18 39 11C22 53 -33 42 -40 3Z','#d7232c',ink0,3)
  a+=P('M-33 7Q-39 -24 -18 -32L0 -25Q31 -40 36 -5Q20 23 1 13Q-7 32 -33 7Z','#ff5528')
  a+=P('M-24 -10L-4 -27L-27 -35L-2 -32L4 -49L8 -31L29 -35L13 -27L20 -17L3 -19Z','#599944',ink0,2.4)
  return a+blade(-31,-4,-17,-16,6,foam)+O(-29,3,3,wt)
 if j==1:
  a=P('M-8 42L-41 7L-33 1L-53 -6L-54 -22L-46 -20L-52 -35L-26 -29L-19 -43L-8 -39L-4 -53L16 -43L27 -22L54 -26L46 -15L57 -12L53 3L25 21L6 46Z','#23764d',ink0,3)
  a+=P('M-8 35L-44 -8L-25 0L-45 -29L-24 -19L-20 -31L-12 -23L-5 -45L8 -36L-3 -24L16 -31L11 -14L36 -19L34 -8L49 -10L32 10L21 5L28 -7L1 17Z','#72bd40')
  a+=P('M-7 39L-8 22L-32 -8L-9 9L-13 -12L-1 -4L-2 -35L8 -4L21 -8L7 8L4 23L35 -2L7 38Z','#c6dc6c')
  return a+L('M-4 42L-7 21L-23 5M6 41L8 28L23 14',2.5,ink0)
 if j==2:
  a=P('M-37 -20Q-36 -44 -2 -27Q36 -16 77 42L51 31L38 28Q-33 4 -37 -20Z','#f9731d',ink0,3)
  a+=P('M-28 -5L-41 -19L-59 -20L-51 -29L-66 -42L-43 -36L-28 -56L-23 -31L-11 -34Z','#328b43',ink0,3)
  return a+L('M-14 -26L2 -13L4 -9L31 3',4,'#ffc455')+L('M20 23L31 9M32 -2L25 3M-10 6L0 -6M-16 1L-10 -6',2.5,rust)
 if j==3:
  a=P('M-27 26Q-56 27 -46 -5Q-26 -50 41 -23L72 -36L64 -15L74 6L44 -8Q16 20 -27 26Z','#8593a2',ink0,3)
  a+=P('M-44 -6Q-28 -22 4 -19L33 -14Q0 18 -33 22L-29 12Z','#d4e7ce')
  a+=L('M-18 -18Q-2 -5 -17 16M-10 1L5 6L3 -1M34 -18L46 -12',2.3,ink0)
  return a+O(-30,-5,6,wt,6,ink0,1.8)+O(-31,-5,4,ink0)
 a=P('M-19 -43L26 -41L10 -16Q24 13 10 44L-12 65L-26 41L-15 0Z',rust,ink0,4)
 a+=P('M-15 -40L16 -38L4 -8Q16 14 5 38L-16 59L-7 11L-11 0Z','#ff7254')
 return a+P('M-15 -34L2 -21L8 6L-6 -8L-13 24L-3 48L-13 57L-22 35L-14 -6Z','#ffe1af')
@lru_cache(6)
def hamper(j):
 r=Random(612+j)
 col=[('#a94327','#e07d28'),('#175357','#408b78'),('#a23233','#e34b37'),('#1f4374','#5596b9')][j%4]
 a=P('M-170 -2L-166 -60H154L169 -4L120 58H-130Z',ink0,ink0,5)
 a+=P('M-161 -56H151V-47H-161Z',col[1])
 for k in range(4):
  for i in range(5-k%2):
   x=-129+61*i+26*(k%2)+r.random()*10
   y=-83+21*k+6*sin(i*2+k)+.0016*x*x
   a+=use(j%4,x,y,.82+r.random()*.22,.83,r.randrange(-23,27))
 a+=P('M-173 -5L-147 98L141 95L172 -5Z',col[0],ink0,5)
 a+=P('M-155 12H117L123 79H-134Z',col[1])
 a+=P('M-176 -8L174 -12L173 10L-174 13Z',col[1],ink0,4)
 a+=L('M-168 -3L36 -6M-159 17L-141 84L-12 88',3,foam)
 for x in range(-127,134,25):a+=P(f'M{x} 20h14l-1 21h-11Z M{x} 50h12l-1 23h-9Z',dark)
 return a+L('M-162 43L151 40M-62 14V78M59 15V79',2.8,ink0)
def vendor(k):
 c=['#347685','#496f69','#6a4370','#b64a42'][k%4]
 a=P('M-113 161L-94 68Q-86 33 -37 18L-29 3L31 3L41 23L86 42L103 72L124 148Z',c,ink0,6)
 a+=P('M-78 37L-59 33L-40 72L31 78L43 23L56 35L75 149L-68 156Z',dark,ink0,4)
 a+=P('M-34 -35L29 -43L26 18L-2 39L-30 21Z','#b06a51',ink0,4)
 a+=P('M-62 -43Q-60 -118 -2 -113Q66 -110 43 -31L40 -10Q23 15 2 13L-30 5L-44 -24L-53 -25Z','#e9a369',ink0,4)
 a+=P('M-60 -45Q-84 -80 -54 -100L-39 -119L-27 -113Q28 -147 54 -96Q72 -55 42 -36L27 -85L12 -76L14 -86L-17 -68L-15 -79L-45 -60L-43 -30Z',dark,ink0,6)
 if k%2:
  a+=O(25,-123,30,ink0,26)+L('M-58 -44L-55 -76L-24 -85L12 -87L49 -72L52 -44',10,'#e9d7c1')
 else:a+=P('M-74 -71L-62 -119Q-8 -161 47 -122L57 -77L92 -56L51 -55L14 -69L-53 -60Z',c,ink0,5)
 a+=L('M-34 -50L-11 -47M17 -49L35 -56M4 -42L-3 -23L10 -20M-19 -6L-3 -11L16 -8',4,ink0)
 a+=O(-19,-40,3.4,ink0,4.2)+O(25,-42,3.4,ink0,4.2)
 a+=blade(-48,-26,-22,-21,7,'#e87955')+blade(-53,-43,-47,-56,3,foam)
 return a+L('M-95 80L-67 95L-59 145M51 61L67 91L99 71M-47 68L27 77',4,ink0)
def tag(k):
 s=['鲜蔬','水产','猪肉','豆腐','活鱼','鲜果','鸡蛋','粮油'][k%8]
 c=(fl,gr,rust,sea)[k%4]
 a=rect(-84,-156,168,306,dark,4,ink0,7)+rect(-75,-146,148,302,c,4,ink0,5)
 a+=rect(-66,-138,131,284,'none',1,foam,2.8)
 a+=L('M-76 -59V-146H42M66 132L65 145L-43 145',4,wt)
 for i,ch in enumerate(s):a+=G(text(ch,0,0,120,foam,1,ink0,5,heavy=.04),0,-63+131*i,1,1,-4+i*7)
 return a+O(-54,-125,4.4,ink0)+O(54,135,4.4,ink0)
@lru_cache(1)
def stock():
 a=grad('mkshine',(0,18,151),(0,'#fff8ac',.83),(.23,'#ffbd49',.55),(.56,'#ffb333',.23),(1,'#ffab4f',0))
 a+=seal('lamp',lamp())
 for j in range(5):a+=seal(j,goods(j))
 for j in range(4):a+=seal('b'+str(j),hamper(j))+seal('v'+str(j),vendor(j))
 for j,c in enumerate((fl,'#79c950','#ff9d16','#94b6b4')):
  b=P('M-161 -21L-143 -58L-119 -63L-103 -95L-54 -85L-29 -113L5 -106L26 -99L54 -119L93 -80L137 -72L152 -34L165 11L135 94H-139Z',c,ink0,6)
  b+=P('M-169 -7L168 -10L146 89H-138Z',gr,ink0,6)+L('M-158 3H163M-128 79H135M-132 34H133',10,sun)
  b+=L('M-120 -51L-102 -66L-78 -63M-31 -46L-4 -53M23 -63L40 -83L61 -80M66 -41L92 -42',9,foam)
  a+=seal('c'+str(j),b)
 for j in range(8):a+=seal('tag'+str(j),tag(j))
 return a
def cobble(x,y,w,h):
 a=P('M-109 1L-78 -9L-35 -8L-53 -16L4 -12L13 -19L64 -15L42 -8L83 -10L101 -3L71 1L96 7L21 11L47 14L13 18L-45 15L-33 9L-89 8L-72 3Z','#428080')
 a+=P('M-75 -5L-24 -5L-12 -9L36 -7L25 -3L41 -1L-52 3L-32 0L-71 1Z','#9cc4af')
 a+=L('M-49 8L35 6M16 9L32 9M-85 4H-70M61 0L74 -2',1.2,'#b0d4b5')
 return G(a,x,y,w/108,h/18)
def crosswire(x,y,X,Y,slack,w=3):
 return L(f'M{x} {y}Q{(x+X)/2} {(y+Y)/2+slack} {X} {Y}',w,ink0)


@lru_cache(1)
def skyline():
 r=Random(784)
 a=grad('mksky',(0,0,0,540),(0,'#4da7ab'),(.54,'#ffd593'),(1,'#fff0b5'))+rect(-130,-240,2200,1160,current('sky'))
 a+=O(975,263,121,'#fffacc')
 for j in range(40):
  x=r.randint(340,1477);y=r.randint(-12,314)
  a+=blade(x,y,x+r.randint(14,275),y-r.randint(0,11),r.randint(1,8),'#ffe3a5')
 for j in range(3):
  for i in range(14):
   x=470+i*77+22*j;y=r.randint(271,396)+31*j-abs(x-940)*.36
   w=r.randint(66,101);c=('#ccc597','#acaa87','#719087')[j]
   a+=rect(x,y,w,550-y,c)+rect(x+10,y-8,w-23,9,c)
   if i%3==0:a+=L(f'M{x+24} {y}v-59m-12 13h29m-35 7h29',2,c)
   lights=''
   for xx in range(12,w-12,17):
    for yy in range(15,int(535-y),24):
     if r.random()>.46:lights+=f'M{x+xx} {round(y)+yy}h8v13h-8Z'
   a+=P(lights or 'M0 0','#ffe6a5')
 return a
class Street:
 def __init__(self,t,focus):
  self.t=t;self.f=997+46*focus;self.h=1.53-.63*focus;self.y=474+111*focus
  self.cam=t*(6.24+2.85*focus);self.first=floor(self.cam/4.8)
 def m(self,z):return self.f/max(z-self.cam,.48)
 def at(self,x,y,z):
  q=self.m(z)
  return (960+x*q,self.y+(self.h-y)*q)
 def wrap(self,k):return k*4.8
 def road(self):
  r=Random(845);a=grad('mkjade',(0,self.y,0,1100),(0,'#e9c692'),(.21,'#76a298'),(.65,'#508b87'),(1,'#366973'))+rect(-100,self.y-10,2130,880,current('jade'))
  for i in range(-10,11):
   x=i*.51;p=self.at(x,0,self.cam+.47);q=self.at(x,0,self.cam+59)
   a+=wire(q,p,1.7,'#264654')+wire(q,(p[0]+4,p[1]),1.8,'#9fb49a')
  for d in (-1,1):
   for x in (1.82,1.9,2.08,2.12):
    a+=wire(self.at(d*x,0,self.cam+2),self.at(d*x,0,self.cam+59),3,'#173844')
  for j in range(floor(self.cam/.81)+1,floor(self.cam/.81)+43):
   z=j*.81;k=self.m(z);p,q=self.at(-3,0,z),self.at(3,0,z)
   if p[1]>1270:continue
   a+=wire(p,q,k*.006,'#274254')+wire((p[0],p[1]+k*.006),(q[0],q[1]+k*.006),.003*k,'#a8c6a8')
   rr=Random(j+235)
   if j%3==0 or j%5==0:
    X,Y=self.at(rr.uniform(-1.91,1.91),0,z+.2)
    a+=cobble(X,Y,.64*k,.095*k)
   for i in range(3):
    X,Y=self.at(rr.uniform(-2.4,2.4),0,z+rr.random()*.78)
    a+=blade(X,Y,X+k*rr.uniform(.024,.12),Y-k*.01,.014*k,'#215453')
   if k<50:continue
   for d in (-1,1):
    for i in range(8):
     X,Y=self.at(d*rr.uniform(1.22,2.38),0,z+rr.random()*.68)
     a+=blade(X,Y,X+k*rr.uniform(.02,.23),Y-k*.01,rr.uniform(.004,.014)*k,rr.choice([foam,'#becda8','#87b694','#377475']))
  return a
 def booth(self,k,d):
  z=k*4.8;Z=z+4.8;nr=z-self.cam
  if Z-self.cam<1.4:return ''
  m=self.m(z);u=self.m(Z)
  near=max(z,self.cam+1.25)
  r=Random(555+k*272+47*d);idx=(k*3+2*d+(1 if d<0 else 0))%8
  a=''
  def p(z,y,x=2.46):return self.at(x*d,y,z)
  def box(x,y,Y,c,zz=near,zz1=Z,pen=ink0,w=.009):
   return poly([p(zz,y,x),p(zz,Y,x),p(zz1,Y,x),p(zz1,y,x)],c,pen,u*w)
  def bar(x,y,Y,c,w=.012):
   return wire(p(near,y,x),p(Z,Y,x),w*u,c)
  # Permanent structures and dark recesses
  a+=box(4,0,8.7,gr)
  for y in (3.63,5.6,7.59):
   if p(Z,y,4)[1]<-25:continue
   a+=box(4,y,y+.08,'#b7b18a')
   for j in range(3):
    zz=max(near,z+.15+j*1.5);zz1=z+1.32+j*1.5
    if zz>=zz1:continue
    a+=box(4,y+.24,y+1.52,dark,zz,zz1)
    for l in range(3):
     a+=box(4,y+.34,y+1.37,r.choice(['#c09062','#efad65','#4d8482']),zz+.36*l,zz+.36*l+.29)
  a+=box(4,0,3.83,dark)+box(3.7,.8,1.8,'#617369')
  a+=box(3.93,2.27,3.75,gr)
  for y in (2.4,2.78,3.15):a+=bar(3.99,y,y,ink0,.03)
  a+=box(3.79,1.88,2.15,rust)
  if nr<16:
   for j in range(6):
    zz=z+.55+j*.73
    if zz-self.cam<2.7:continue
    pitch=r.uniform(1.84,2.24)
    if idx in (1,2,4):
     Y2=p(zz,pitch,3.33)
     a+=wire(p(zz,2.8,3.33),Y2,u*.012)
     a+=use(4 if idx==2 else 3,*Y2,self.m(zz)*.004,self.m(zz)*.005,8 if idx==2 else -71)
    else:
     X,Y=p(zz,pitch,3.64)
     a+=wire((X,Y),p(zz,2.89,3.64),u*.014)
     a+=use((j+k)%3,X,Y,self.m(zz)*.004)
     a+=use('c'+str((j+k)%4),*p(zz,1.03,3.82),self.m(zz)*.0026)
   if Z>self.cam+2:
    for j in range(2):
     zz=z+1.31+2.09*j
     if zz-self.cam<2.58:continue
     q=self.m(zz)*.0046
     a+=use('v'+str((idx+2*j+d)%4),*p(zz,1.48,3.31),q*-d,q,5*d*sin(1.7*self.t+j+k))
  # Tin table and scuffed boards
  a+=box(2.46,0,.89,sea if (k+d)%3 else wood)
  a+=box(2.46,.02,.15,dark)+box(2.46,.76,.86,'#c3b68c')
  for y in [.25,.52,.71]:
   a+=bar(2.46,y,y,gr,.017)+bar(2.46,y+.03,y+.03,'#7ead8f',.01)
  a+=poly([p(near,.89),p(near,.89,3.69),p(Z,.89,3.69),p(Z,.89)],'#d99758',ink0,u*.021)
  if nr<23:
   for j in reversed(range(5)):
    zz=z+.49+j*.96;s=self.m(zz)
    if zz-self.cam<1.95:continue
    c=(j+idx)%4
    if idx in (1,4):c=3
    a+=use(('b' if s>112 else 'c')+str(c),*p(zz,1.075,2.63),s*.00285,s*.0024,1.2*d)
    if k%2==j%2:
     a+=O(*p(zz,0,2.28),s*.52,dark,s*.036)
     a+=use(('b' if s>112 else 'c')+str((c+1)%4),*p(zz,.27,2.28),s*.0025,s*.0027)
  # Canvas awning and striped sewn scallops
  cs=(('#aa2030','#fc4923','#ffae51'),('#0a5058','#449081','#fdd789'),('#a23331','#e9602a','#efe5b1'),('#962432','#ea3232','#ffb252'))[idx%4]
  a+=poly([p(near,3.69,4.3),p(near,2.81,1.81),p(Z,2.81,1.81),p(Z,3.69,4.3)],cs[1],ink0,u*.021)
  for j in reversed(range(9)):
   zz=max(near,z+j*4.8/9);zz1=z+(j+1)*4.8/9
   if zz>=zz1:continue
   q=self.m(zz);Y=2.79
   if j%2==0:
    a+=poly([p(zz,3.71,4.3),p(zz,2.81,1.81),p(zz1,2.81,1.81),p(zz1,3.71,4.3)],cs[2],ink0,u*.009)
   a+=poly([p(zz,2.81,1.81),p(zz,2.61,1.81),p((zz+zz1)*.5,2.55,1.81),p(zz1,2.61,1.81),p(zz1,2.81,1.81)],cs[2] if j%2==0 else cs[0],ink0,q*.011)
   a+=wire(p(zz,2.81,1.81),p(zz,3.49,3.72),q*.007,cs[0])
  a+=bar(1.81,2.8,2.8,ink0,.04)+bar(1.79,2.78,2.78,foam,.009)
  if nr<24:
   for j in range(3):
    zz=z+.89+j*1.63
    if zz-self.cam<1.6:continue
    q=self.m(zz);X,Y=p(zz,2.23+.055*sin(k+j),2.03)
    a+=wire((X,Y),p(zz,2.74,2.03),.016*q)
    a+=use('lamp',X,Y,.00234*q,.00234*q,5*sin(self.t*3+k-j))
  if nr>1.44:
   a+=wire(p(z,0,2.29),p(z,3.21,2.29),.069*m,ink0)+wire(p(z,0,2.28),p(z,3.21,2.28),.029*m,'#999a87')
   a+=wire(p(z,2.69,1.65),p(z,3.41,3.61),.058*m,ink0)
   a+=wire(p(z,2.69,1.65),p(z,3.41,3.61),.023*m,'#f8b65b')
   if nr<22:
    a+=wire(p(z,2.86,2.13),p(z,2.66,1.72),m*.018)
    a+=use('tag'+str(idx),*p(z,2.08,1.78),.0038*m,.004*m,-d*(4+3*sin(self.t*3+k)))
  return a
 def bridges(self,k):
  z=k*4.8+2.1
  if (z-self.cam)<1.12:return ''
  a='';m=self.m(z)
  for j in range(3):
   p=self.at(-4,3.77+j*.25,z);q=self.at(4,4.46-j*.28,z)
   a+=crosswire(*p,*q,m*(1.7-.35*j+.22*cos(k)),m*(.012 if j%2 else .021))
  if k%3==1:
   for i in range(11):
    u=(i+.6)/11
    X,Y=self.at((-1+2*u)*2.43,3.8+.88*u-.99*(1-(u*2-1)**2),z)
    a+=poly([(X-.17*m,Y),(X+.17*m,Y-.007*m),(X+.015*m,Y+.405*m)],(fl,sun,'#36adb0',rust)[i%4],ink0,.009*m)
  return a
 def paint(self):
  a=stock()+G(skyline(),0,self.y-474)+self.road()
  for k in range(self.first+6,self.first-1,-1):
   a+=self.booth(k,-1)+self.booth(k,1)+self.bridges(k)
   if k==self.first+4:a+=glaze('mkdepth',(960,self.y,410),'#ec9962',(0,0,1920,1080),.38)
  a+=glaze('mkair',(961,self.y-60,405),'#ffcf79',(0,0,1920,1080),.51)
  return a
def street(t=0,focus=0):return Street(t,focus).paint()


def tiles(r,x,y,w,h,dx,dy,palette):
 a=rect(x,y,w,h,ink0)
 for i in range(int(w/dx)):
  for j in range(int(h/dy)):
   X=x+dx*i;Y=y+dy*j
   a+=rect(X+1,Y+1,dx-2,dy-2,r.choice(palette))
   a+=blade(X+3,Y+4,X+dx*.93,Y+3,3.1,'#8ab8a0')
   if r.random()>.82:
    a+=L(f'M{X+dx} {Y+dy*.68}l-13 -11 3 -5 -11 1 -4 -9',1.4,ink0)
 return a
def truss(x,y,w,h):
 a=rect(x,y,w,h,gr,0,ink0,6)+rect(x+w*.23,y,w*.14,h,'#8ca588')
 for Y in [y+16,y+h-62]:
  a+=rect(x-7,Y,w+14,35,dark,1,ink0,4)+O(x+w*.25,Y+13,5,wood,5,ink0,2)+O(x+w*.82,Y+15,6,wood,6,ink0,2)
 return a
def chalk(x,y,w,h,word,col):
 a=rect(-w*.5,-h*.5+7,w,h,dark,2,ink0,5)+rect(-w*.5,-h*.5,w,h,col,2,ink0,5)
 a+=rect(-w*.5+8,-h*.5+8,w-16,h-16,'none',2,foam,2.5)
 a+=text(word,0,-4,min(h*.75,w/(len(word)+.35)),wt,1,ink0,4,heavy=.032)
 for d in (-1,1):
  a+=O(d*(w/2-13),0,3.8,dark)
 return G(a,x,y)
def angle_hood(k,N=9):
 c=(fl,sea,rust,'#b74f22')[k%4]
 a=rect(-9,-48,N*82+18,185,c,3,ink0,5)
 for i in range(N):
  co=('#fff1b8' if i%3 else '#ffcf74') if i%2 else c
  v=P('M0 -48H82V106Q68 137 42 138Q12 135 0 107Z',co,ink0,2.5)
  v+=P('M0 71L6 93L82 87L82 98L67 94L54 104L17 100L0 103Z','#d57a45' if i%2 else '#78253c')
  v+=L('M1 84L82 79M73 117Q69 125 53 128',3.3,foam if i%2==0 else wt)
  a+=G(v,i*82,0)
 return a
@lru_cache(1)
def counter():
 r=Random(967)
 a=stock()+rect(-170,-190,2290,1450,dark)
 a+=tiles(r,-45,-45,2020,760,100,75,['#34717b','#4d837e','#458883','#28616f','#397c78'])
 # Loading door in the rear, slats, clotheslines and distant roofs in the dawn.
 a+=rect(382,31,1158,632,ink0,0,ink0,7)
 a+=grad('mkhaze',(0,104,0,664),(0,'#70cdb6'),(.5,'#ffdb96'),(1,'#ffe9aa'))+rect(403,82,1113,562,current('haze'))
 for j in range(11):
  x=403+103*j;h=r.randrange(98,276);y=642-h
  a+=rect(x,y,123,h,'#d89d69')+rect(x+11,y-13,55,13,'#d89d69')
  if j%3==0:a+=L(f'M{x+28} {y}v-57m-19 11h36m-41 4h37',2.2,wood)
  for k in range(4):
   a+=rect(x+9+22*k,y+21,13,23,foam if k%2 else '#f6bf89')
 for x in range(415,1511,221):
  a+=rect(x,85,16,522,gr,0,ink0,3)
  a+=L(f'M{x+4} 93v490',3.2,foam)
 for y in [224,502]:
  a+=rect(392,y,1131,17,gr,0,ink0,4)+line(398,y+15,1516,y+15,3,foam)
 a+=P('M401 162H700L476 628H399Z M1028 98H1170L819 644H662Z','#ffe8a5').replace('fill=','opacity=".37" fill=')
 for i in range(4):
  a+=crosswire(-30,89+29*i,1936,61+37*i,226+38*sin(i),3+i%2)
 for d in (-1,1):
  x=960+574*d
  a+=truss(x-27,4,54,635)
  a+=rect(960+440*d-431,592,872,63,wood,0,ink0,4)
  for j in range(3):
   X=960+d*(321+212*j)
   a+=use('b'+str((j+d+2)%3),X,532+(j%2)*13,d*.71,.725)
  a+=use('tag'+str(0 if d<0 else 5),960+d*794,371,1.18,1.14,-d*6)
  a+=wire((960+d*542,12),(960+d*542,204),7,ink0)
 a+=G(angle_hood(0,25),-55,-26,1,1)
 for d in (-1,1):
  a+=use('lamp',960+d*541,201,1.65,1.65,d*5)
 a+=chalk(960,102,560,137,'本地时蔬',rust)
 a+=glaze('mkdoor',(970,331,569),'#ffe8a5',(0,0,1920,1080),.42)
 # The broad worn worktop with glazed tile edge and reflected window light.
 a+=rect(-66,632,2060,462,dark,6,ink0,5)
 a+=grad('mkslab',(0,643,0,1040),(0,'#90b5a0'),(.32,'#70aca0'),(.85,'#518e88'),(1,'#447e81'))+rect(-66,644,2060,405,current('slab'))
 for j in range(-7,8):
  x=960+j*163
  a+=line(x,645,x+83*j,1046,2.6,'#1e505b')+line(x+3,645,x+83*j+6,1046,3.6,'#a4cfaa')
 for y in [651,704,784,890,1032]:
  a+=line(-30,y,1948,y,3.4,gr)+line(-30,y+4,1945,y+4,3.5,'#a8cbae')
 for i in range(8):
  x=r.randrange(262,1705);y=r.randrange(692,1022)
  a+=alpha(cobble(x,y,r.randrange(100,215),r.randrange(12,31)),.52)
 for j in range(109):
  x=r.randint(0,1950);y=r.randint(662,1036)
  a+=blade(x,y,x+r.randrange(11,114),y+r.randint(-3,3),r.uniform(.8,3),r.choice([gr,'#b8d9a5',foam]))
 a+=rect(-50,1036,2021,65,gr,0,ink0,7)+L('M-15 1042H1408M1522 1043H1922',6,'#8ac6b2')
 for x in range(42,1930,226):
  a+=O(x,1062,9,sea,10,ink0,2)+line(x-3,1058,x+3,1067,3,ink0)
 for d in (-1,1):
  x=960+d*915
  a+=O(x,832,309,dark,51)
  a+=use('b'+str(0 if d<0 else 1),x,710,d*1.57,1.62,d*2)
  a+=O(x,994,265,dark,51)
  a+=use('b'+str(1 if d<0 else 2),x+47*d,865,d*1.68,1.68,-d*4)
 return a


def butcherhook(kind,x,y,z=1,lean=0):
 a=L('M0 -191V-74Q-24 -51 -4 -38Q20 -35 14 -58',6,ink0)
 a+=L('M-1 -189V-75M-11 -61Q-17 -44 -1 -41',2,mil)
 a+=use(4 if kind else 3,0,0,1.25,1.31,0 if kind else -68)
 return G(a,x,y,z,z,lean)
def background(k):
 r=Random(2835+k*11)
 a=rect(-3,-26,757,822,dark)
 a+=tiles(r,0,268,755,556,75,62,['#31786f','#366869','#397471','#43696b'])
 a+=rect(16,78,728,520,dark,0,ink0,6)+rect(32,92,691,485,gr,0,ink0,3)
 for j in range(8):
  x=41+84*j
  a+=rect(x,140,79,370,r.choice(['#c9885d','#ffbf6f','#da9563','#9b7863']))
  a+=P(f'M{x} 311l79 -94v12l-79 102Z','#f5c176')
  a+=P(f'M{x} 438V352h11v-38h24v41h16v-37h24v158H{x}Z','#976751')
 for y in (211,317,425):
  a+=rect(31,y,692,11,sea,0,ink0,2)
 for x in (81,316,624):
  a+=G(use('v'+str((k+x)%4)),x,440,.76,.75)
 a+=rect(0,507,751,78,wood,0,ink0,6)
 a+=L('M6 513H599M6 527H416M301 562H750',5,'#ce975f')
 return a
@lru_cache(8)
def portico(k):
 a=''
 i=k%8;food=(0,3,2,1,3,0,2,1)[i]
 words=['今日鲜蔬','鲜活水产','新鲜猪肉','老陈豆腐','河鲜直卖','鲜果上市','本地土鸡蛋','老街粮油']
 co=[fl,gr,rust,sea,gr,'#db6230',rust,'#217c72'][i]
 a+=crosswire(-28,41,782,89,466,6)+crosswire(-31,119,774,142,385,3)
 a+=rect(0,84,753,84,wood,0,ink0,5)
 if i in (1,2,4):
  for j in range(6):
   a+=butcherhook(i==2,92+j*121,315+22*sin(j),1.17,13*cos(j*3.2))
 elif i in (3,6,7):
  for x in (130,576):
   a+=wire((x,111),(x,336),5,ink0)
   a+=G(special(i,food),x,375,.68,.75)
 else:
  a+=G(use('c'+str(food)),149,464,.99)
  a+=G(use('c'+str((food+1)%3)),603,467,1.09)
  for j in range(14):
   x=72+j*48
   a+=line(x,189,x,283,3.1,ink0)+use(j%3,x,288+.21*(j-7)**2*4,.86,.87,26*cos(j))
 for j in range(2):
  x=285+95*cos(2.13*i)+273*j
  if j and i%3==0:continue
  a+=use('v'+str((j+1+i)%4),x,404+31*sin(k*1.75+j),-1.13 if j==0 else .91,1.19 if j==0 else 1.,6*j)
 a+=G(angle_hood(i),0,-25,750/738,1.13)
 a+=truss(2,15,42,777)
 a+=chalk(412,129,438,145,words[i],co)
 for j in range(2):
  x=145+524*j;y=241+24*cos(i*1.72+j*3)
  a+=line(x,110,x,y,5,ink0)+use('lamp',x,y,1.09,1.08,(j*2-1)*4)
 a+=rect(-3,525,755,259,gr,0,ink0,6)
 if i%3:
  for y in (534,610,681):
   a+=rect(-4,y,760,64,'#8a4536',0,ink0,4)
   a+=P(f'M12 {y+2}H728L733 {y+22}H250L243 {y+16}L216 {y+26}L76 {y+22}L65 {y+36}L44 {y+24}H0Z','#b86645')
   a+=L(f'M8 {y+4}H560M187 {y+19}H734M110 {y+49}H519',2.8,'#d4995e')
   for x in (24,453,722):
    a+=O(x,y+20,6,wood,6,ink0,3)
 else:
  a+=tiles(Random(k+545),0,546,750,218,93.75,68,[sea,'#298479','#4c8781','#618e7a'])
 a+=rect(0,509,753,32,'#c99361',1,ink0,4)+rect(0,751,753,34,dark,1,ink0,4)
 a+=line(0,512,742,512,4.6,foam)
 for j in range(3):
  x=100+256*j;c=food if i not in (0,5) else (food+j)%3
  a+=G(special(i,c),x,488,.78,.81,(-1.5 if j==0 else 0))
  if j==0 or j==2 and i%2==0:
   a+=O(x,794,151,ink0,17)
   a+=G(special(i,c),x,719,.75,.82,-2)
 return a
def side(t=0):
 a=stock()+grad('mkroad',(0,640,0,1120),(0,'#102b3c'),(.49,'#528c84'),(1,'#387374'))+rect(-80,630,2200,590,current('road'))
 for y in [826,891,993,1112]:
  a+=line(-61,y,1994,y,4,gr)+line(-72,y+3,2001,y+3,2.8,mil)
 # Pavement recedes at ground-plane speed. Puddles and reflected morning light.
 for j in range(-2,14):
  x=192*j-((t*1632)%192)
  a+=line(x,747,x-100,1150,2,gr)+line(x+3,747,x-96,1150,3,mil)
 for j in range(-1,8):
  x=380*j-(t*1615)%380
  a+=cobble(x,878,114,19)+cobble(x+206,1058,208,30)
 a+=line(-20,782,1995,782,14,dark)
 r=Random(8821)
 for i in range(4):
  j=floor(t*750/750)+i
  x=j*750-750*t
  a+=G(background(j%4),x,0)
 a+=alpha(rect(0,0,1920,760,'#d0824e'),.28)
 for i in range(-1,5):
  j=floor(t*2)+i
  x=j*750-1500*t
  if x<-839 or x>2010:continue
  a+=G(portico(j%8),x,0)
 for j in range(70):
  y=r.randint(746,1125)
  x=(r.randint(0,3360)-(1680)*t)%3360-510
  w=r.uniform(30,261)
  if x<-w or x>1920:continue
  a+=blade(x,y,x+w,y-2,r.uniform(.6,4),r.choice([gr,'#8cb797','#c2d2ac',dark]))
 return a


@lru_cache(32)
def special(i,c):
 # Butcher, tofu shop, egg trays and open rice bins.
 r=Random(8183+i+c*7)
 if i not in (2,3,6,7):return use('b'+str(c))
 a=P('M-144 73L-166 -23L-124 -58H107L162 -20L147 77Z',dark,ink0,3)
 if i==2:
  for j in range(5):
   x=-109+j*54
   a+=P(f'M{x-32} -31l8 -57 44 -12 41 9 36 79 -22 35h-71Z','#f7b594',ink0,4)
   a+=P(f'M{x-30} -47l13 -31 47 -5 28 41 -19 23 -51 -4Z','#d94447',ink0,3)
   a+=O(x+3,-53,16,foam,14,'#993444',2)+O(x+3,-53,7,wood,6)
 elif i==3:
  for j in range(4):
   for k in range(2):
    x=-117+74*j-18*k;y=-74+53*k
    a+=P(f'M{x-36} {y}l24 -31 65 7 -1 44 -22 26h-63Z','#ce9c68',ink0,4)
    a+=P(f'M{x-36} {y}l24 -31 65 7 -22 24Z',wt,ink0,2.8)
    a+=P(f'M{x-36} {y}h67v42h-65Z',foam,ink0,2.5)
    a+=L(f'M{x+32} {y}v35',3.2,wood)
    for b in range(5):a+=O(x+r.randrange(-24,25),y+r.randrange(6,32),r.randrange(1,3),'#c08b58')
 elif i==6:
  for k in range(3):
   for j in range(6):
    x=-111+j*44-6*k;y=-79+k*35
    a+=G(O(0,0,21,r.choice([foam,'#f5a65e',wt]),30,ink0,3)+blade(-14,-3,-10,-18,6,wt),x,y,1,1,r.randint(-23,28))
 else:
  a+=P('M-161 -11L-130 -37L-119 -41L-67 -79L-37 -84L4 -107L26 -95L36 -95L119 -48L150 -43L169 -7Z',foam,ink0,5)
  for j in range(41):
   x=r.randrange(-112,112);y=r.randrange(-84+int(abs(x)*.47),-8)
   a+=blade(x-4,y,x+1,y-7,3.4,'#b68056')
 cc=['#b85224','#4e9794','#c34541','#b8895d'][i%4]
 a+=P('M-173 -7L-152 93L141 98L174 -11Z',cc,ink0,5)
 a+=P('M-176 -8L174 -12L173 10L-174 13Z',cc,ink0,4)
 a+=L('M-168 -3L36 -6M-159 17L-141 84L-12 88',3,foam)
 for x in range(-127,134,25):a+=P(f'M{x} 20h14l-1 21h-11Z M{x} 50h12l-1 23h-9Z',dark)
 return a+L('M-162 43L151 40M-62 14V78M59 15V79',2.8,ink0)
