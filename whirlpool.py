"""Inside the turn: an overhead market intercut with the ceiling."""
from stage import *
from functools import lru_cache
import hall, produce

@lru_cache(1)
def pit():
 r=Random(4596)
 a=hall.stock()
 a+=rect(-1800,-1800,3600,3600,'#234350')
 a+=hall.tiles(r,-1120,-1120,2240,2240,112,112,['#846c61','#826a5c','#8d7563','#967c67','#997e6c'])
 for j in range(169):
  x=r.uniform(-910,910);y=r.uniform(-910,910)
  s=r.uniform(2,13)
  a+=blade(x,y,x+2.8*s,y-12,s,r.choice(['#684e4a','#423d3b','#d0b98c','#79594b']))
 a+=alpha(O(0,0,526,'#e5a76f'),.29)
 for j in range(8):
  v=r.random()
  tile=rect(-336,-164,672,255,'#163946',7,I,11)+rect(-321,-154,642,201,'#ab8855',9,I,6)
  tile+=P('M-318 31L310 31L275 175H-277Z','#374c4b',I,8)
  for i in range(31):
   x=-311+20*i
   tile+=blade(x,41,x*.891,154,11,'#68827e')
  tile+=hall.use('b'+str(j%4),-156,-52,.95,1.03,3)
  tile+=hall.use('b'+str((j+1)%4),147,-58,1,1.04,-2)
  arm=P('M-92 -11L-132 66L-118 173L-81 178L-61 93L42 118L110 142L141 108L68 -32Z',['#93452e','#0f6772','#474467'][j%3],I,8)+O(-102,180,24,'#f5b89a',34,I,4)
  arm+=O(5,-14,124,'#181627',98,I,6)+P('M-95 14Q-137 -74 -21 -88L-38 -79L79 -70Q6 -48 -7 -52L-24 -71Z','#423451')
  arm+=P('M-108 8Q4 83 102 19Q106 108 18 124Q-86 129 -108 8Z','#ffbfb2',I,7)
  for q in [-1,1]:arm+=O(37*q,66,37,'#fff5de',28,I,4)+O(q*29,78,7,I)
  arm+=O(0,106,13,I,7)
  tile+=G(arm,-171+j%3*182,-261,1.11,1.05,3+13*sin(j))
  tile+=hall.use('tag'+str(j),(-1)**j*255,-238,.57,.67,(-1)**j*17)
  tile+=rect(-533,-510,1066,160,'#7a212b',0,I,7)
  for i in range(12):
   x=85*i-515
   tile+=P(f'M{x} -515L{x+83} -515L{x+72} -324 Q{x+36} -278 {x+7} -319Z',('#ffd07f' if i%2 else '#bb3a35') if j%2 else ('#36878a' if i%2 else '#174150'),I,5)
  a+=G(G(tile,0,-809-92*v),0,0,1,1,j*45)
 return a
def overhead(t):
 a=G(pit(),960,540,.93+.16*sin((t-81)*.37),.93+.16*sin((t-81)*.37),-(t-74)*6.6)
 a+=alpha(rect(-50,-50,2020,1180,'#10112c'),.32)
 a+=glaze('solar',(960,540,638),'#ffe285',(-32,-32,1992,1146),.47)
 a+=glaze('dustcore',(960,541,573),'#381833',(-20,-20,1980,1160),.42)
 return a
def rings(t):
 r=Random(70+t//3)
 a=''
 for i in range(98):
  p=r.random()*tau+t*.19
  length=r.uniform(.14,1.21)
  rad=r.uniform(396,1002)
  ch=r.uniform(-.17,.17)
  u=[];v=[]
  for j in range(18):
   x=j/17;a0=p+x*length
   m=rad*(1+ch*x)+r.uniform(-1.5,1.5)
   w=(1+.27*(i%9))*sin(x*pi)
   u.append((960+(m+w)*cos(a0),540+.81*(m+w)*sin(a0)))
   v.append((960+(m-w)*cos(a0),540+.81*(m-w)*sin(a0)))
  a+=poly(u+v[::-1],(I,'#fff5bc',I,'#21172c','#dc8051','#ffcb53')[i%6])
 return a
def flotsam(t,near=False):
 r=Random(9065)
 a=''
 for j in range(27):
  z=r.uniform(.20,.81)
  d=(j*2.405+(t-73)*(.08+z*.24))
  rad=r.uniform(469,1135)+119*cos(t*.48+j)+75*sin(.33*t+j)
  x=960+rad*cos(d)
  y=540+.69*rad*sin(d)
  if not (-200<x<2120 and -200<y<1280):continue
  if near!=(j%6 in (2,3) and rad>806):continue
  if j%6==4:ob=produce.yuan()
  elif j%6==3:ob=produce.egg()
  elif j%6==2:ob=produce.leaf(j%5)
  elif j%6==1:ob=produce.flake()
  else:ob=hall.use(j%4)
  a+=G(ob,x,y,z*1.45,z*(.5+.62*abs(cos(d))),degrees(d)+78+2.9*t)
 return a
