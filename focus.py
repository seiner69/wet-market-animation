from perform import *
from math import *
def jig(t,k=0):return sin((t+k)*.938)*exp(-abs(t)*.3)
def pop(t,f,h=5):return S(f-3,f,t)*(1+.24*jig(t-f))*S(h,h-4,t) if h>f else S(f-3,f,t)*(1+.24*jig(t-f))
def rays(t,x=960,y=540,m=1,col=I,rad=1):
 if m<=0:return ''
 r=Random(903+t//2);a=''
 for k in range(int(128*m)):
  u=r.uniform(0,tau);c,s=cos(u),sin(u)
  z=r.uniform(.46,.94)*rad
  a+=blade(x+c*1460,y+880*s,x+1030*c*z,y+610*s*z,r.uniform(1,9)*m,wh if r.random()<.139 else col,.72)
 return a
@lru_cache(128)
def cry(line,size=160,color=yl):
 import torn
 if torn.handles(line):return torn.sound(line,size,color)
 return text(line,0,0,size,color,1,I,11)
def bubble(lines,x,y,size,scale=1,ang=-5,tail=1):
 if scale<=0:return ''
 w=size*(max(map(len,lines))*.5+.53);h=size*(.553*len(lines)+.48)
 sh=f'M{-w} -4 Q{-w*1.06} {-h} -7 {-h} Q{w} {-h*1.09} {w} 0 Q{w*1.04} {h*.72} {w*.48} {h*.88} L{w*.62} {h*1.52} L{w*.19} {h*.98} Q{-w*.99} {h*1.13} {-w} -4Z'
 a=G(P(sh,I,I,14),10,11,tail,1)+G(P(sh,wh,I,9),0,0,tail,1)
 for j,ln in enumerate(lines):a+=text(ln,0,(j-(len(lines)-1)*.5)*size*1.16,size,I if j==0 else '#a40829',heavy=.025)
 return G(a,x,y,scale,scale,ang)
def kapow(x,y,s,t):
 a='';r=Random(t//2)
 for k in range(3):
  p=[]
  for i in range(40):
   u=tau*i/40;d=(1 if i%2 else r.uniform(.24,.45))*(1-.25*k)*r.uniform(.67,1.3)
   p.append((cos(u)*437*d,sin(u)*259*d))
  a+=poly(p,(I,'#ff4135',yl)[k],I,4)
 return G(a,x,y,s,s)
def kicks():
 a=P('M-101 -350L129 -382L74 -176L66 -100L-125 -104Z','#24213f',I,10)
 a+=P('M-99 -207L92 -231L129 -182L81 -132L-121 -119L-146 -162Z','#373552',I,8)+P('M-100 -214L17 -214L-41 -195L80 -199L-13 -161L-119 -142Z')
 a+=P('M-133 -146L80 -153Q98 -115 158 -89L236 -61Q290 -39 279 11Q193 62 -137 30L-164 -18Z','#e72038',I,7)
 a+=P('M-129 -146L-91 -139L-98 -98L-76 -88L-127 -12L-43 -40L-10 -9L165 -9L-141 21L-155 -14Z','#9b103c')
 a+=P('M-84 -37L-5 -115L-1 -76L95 -113L-13 -36L-12 -68Z',wh,I,3)
 a+=P('M156 -1L175 -76Q273 -66 280 -16L261 8Z',wh,I,5)
 a+=P('M-165 -23Q19 11 282 -20L282 12Q199 49 -161 24Z','#ffe5b3',I,6)
 a+=L('M-163 8Q96 30 277 -4M-138 -125L-157 -18M-127 -125L-143 -17M26 -145L118 -36L160 -29',4)
 for j in range(6):
  x=37+21*j;y=-129+15*j
  a+=O(x,y,10,wh,9,I,4)+L(f'M{x} {y}q6 -19 28 -23',14)+L(f'M{x} {y}q6 -19 28 -23',7,wh)
 for j in range(36):a+=L(f'M{-154+j*11} {24+9*sin(.082*j)}l3 -10',1.7)
 return a+hatch(Random(2),-96,-193,76,-190,-20,32,27,3)
def foot(n):
 a=grad('pave',(0,0,0,1080),(0,'#2d2242'),(1,'#75637c'))+rect(-500,-300,3000,2000,'url(#pave)')
 for j in range(6):
  x=j*760-2027-33*n
  a+=P(f'M{x+923} -23h251L{x+399} 1209H{x-103}Z','#d0b0a7')
 r=Random(11)
 for j in range(198):
  x=r.randrange(0,2430)-n*29;y=r.randrange(0,1100)
  a+=blade(x,y,x-r.randrange(13,256),y+r.random()*15,r.uniform(1,7),I if j%3 else wh)
 a+=O(885,843,846,'#211837',112)
 a+=G(kicks(),504+23*n,693+11*n,2.28,2.26,-9+2*n)
 path=f'M{610+23*n} {460+n*12} C667 878 976 {400+38*n} 1111 764 Q1250 973 1472 756'
 a+=L(path,33)+L(path,17,wh)
 hit=exp(-.34*abs(n-6))
 if n>=5:a+=kapow(1309,791,hit*1.22,n)
 a+=G(kicks(),1566-30*n,kf(n,(0,255),(6,784),(9,736),(12,882)),1.79+.24*hit,1.9-.34*hit,19-n*3)
 a+=rays(n,1211,728,.62)
 if n>=4:a+=G(cry('绊！',256),442,348,pop(n,6),pop(n,6),-16)
 return a
def lens(t,r=1):
 a=O(0,0,124,I)+O(0,0,112,'#5e4b70')+O(0,0,103,'#161333',103,I,5)+O(0,0,89,'#271842',89,'#d5c2cb',2)
 for k in range(47):
  u=k*tau/47
  a+=blade(112*cos(u),112*sin(u),122*cos(u),122*sin(u),3,I)
 q=t*9
 for j in range(8):a+=G(P('M-83 -3Q-72 -66 -21 -78L21 -63L-34 -37L-39 18Z','#284168' if j%2 else '#243151',I,2),0,0,1,1,q+j*45)
 a+=O(0,0,47,I)+O(0,0,39,'#400e3e')+O(0,0,20,cr)+O(0,0,14,I)+O(-20,-26,12,W)+O(37,35,6,ice)
 a+=P('M-80 -13Q-60 -94 27 -81Q-46 -91 -80 -13M-75 -14Q-46 -87 12 -73Q-29 -74 -75 -14',ice)
 return a
@lru_cache(4)
def bodycam(d):
 a=P('M-207 340L-248 211L-126 148L-110 44H-39L-51 172L-144 258L-84 340Z','#363452',I,9)
 a+=L('M-181 329L-208 226L-96 171L-71 70',8,'#ffcb45')
 a+=O(-217,228,42,'#71637b',42,I,6)+O(-217,228,24,I)+O(-217,228,7,cr)
 a+=rect(-235,-119,360,204,'#3a344c',19,I,9)+rect(-119,-164,137,73,'#4e4d65',8,I,6)
 a+=rect(-202,-147,63,150,'#1e1732',7,I,4)+rect(-217,-92,104,66,ice,4,I,6)
 for j in range(8):a+=L(f'M{-211+12*j} -81l3 49',3,'#517288')
 a+=rect(-221,32,94,36,I,6)+O(-185,4,12,'#ff2758')+rect(-137,-52,172,118,'#6e5560',8,I,6)
 a+=L('M-231 -115L-110 -111M-215 -20L-170 -20M-118 -157H12',4,wh)
 return a
def paparazzi(n):
 a=''
 for j,(t,x,y,d,z) in enumerate([(200,470,572,1,2.04),(219,1570,431,-1,2.54),(239,377,214,1,1.7),(248,1221,1007,-1,2.1)]):
  u=n-t
  if u<-6:continue
  v=S(-6,1,u);hit=exp(-abs(u)*.14);pulse=max(0,cos(.65*u))**6
  X=x+53*sin(.14*u)-d*918*(1-v);Y=y+35*cos(.23*u)
  if j==3:X=x+57*cos(.2*u);Y=y+744*(1-v)
  a+=G(bodycam(d)+G(lens(n+j),0,-11,.93+.11*hit),X,Y,z*d*(1+.24*jig(u)),z*(1+.24*jig(u)),(14 if j%2 else -16)*d+7*sin(u*.14))
  if pulse>.015:a+=G(glint(-181,-47,4*pulse),X,Y,z*d,z)
 if n>=203:a+=G(cry('全城直播',119),1000,145,pop(n,206,259),pop(n,206,259),-4)
 return a
def streetface(n):
 hit=exp(-abs(n-62)*.26)
 a=P('M-200 123L-107 46L-71 31L77 35L135 66L210 124L221 309L-198 305Z','#ffb41e',I,4)+P('M-128 49L-52 85L0 145L95 50L143 61L58 140L20 129L-6 182L-45 127L-51 154Z','#cc490b',I,4)
 a+=G(head(0,n,'pain' if n<60 else 'shock' if n<65 or n>81 else 'shy',kf(n,(57,-1),(63,.7),(71,-1),(76,-.8),(80,1)),1+.23*hit),0,0,1,1)
 z=3.9+.55*hit+.8*S(80,86,n)
 a=G(a,1275+44*sin(n*.18),529+95*S(61,55,n),z,z,-14+7*sin(n*.175))
 a+=bubble(['没……没人','看见吧？'],468,364,118,pop(n,62,87),-6,1)
 return a
