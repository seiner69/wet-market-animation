"""Facial construction and timing functions shared by the ink drawings."""
from math import *
from quill import *
I='#0c071b';cr='#ff3051';yl='#ffe153';wh='#fff9e3';ice='#6efff2'
def S(a,b,x):
 t=max(0,min(1,(x-a)/(b-a)));return t*t*(3-2*t)
def kf(t,*a):
 for (u,x),(v,y) in zip(a,a[1:]):
  if t<=v:return x+(y-x)*S(u,v,t)
 return a[-1][1]
def lash(r,d,w,c=I):return pen(r,*d,w=w,c=c)
def glint(x,y,z,co=wh):
 return G(P('M0 -53L4 -5L35 0L5 3L0 54L-3 4L-35 0L-4 -4Z',co),x,y,z)
def drop(n):
 return G(P('M0 -16 Q4 -7 7 1C11 14 -6 16 -8 5Q-9 -1 0 -16','#69edfe',I,1.9)+O(-3,2,1.6,W,3),0,0,1,1+.11*cos(n))
def irisball(n,who,rad):
 col=['#25e9eb','#ffc931','#ff3051','#88aaff'][who%4]
 a=O(0,0,1,I)+O(0,0,.815,col)
 for i in range(30):
  u=i*.2094;x,y=cos(u),sin(u)
  a+=blade(x*.9,y*.9,x*(.34+sin(i*13)*.19),y*(.34+sin(i*13)*.19),.065,I)
 a+=O(0,0,.618,I)+O(-.5,-.41,.191,W)+O(-.68,-.136,.077,W)+O(.33,.54,.081,wh)
 return G(a,0,0,rad)
def eyeball(who,n,mood,side,op,gaze):
 r=Random(93+int(n//3)%4+side);z=1 if who==1 else 0
 a=hatch(r,-22,21,-12,32,-13,14,11,1.1)
 wide=mood in ('shock','yell','grit','panic')
 h=max(0,op)*(1.15 if wide else .81)
 if mood in ('pain','blink'):h=0
 top=6-31*h;bot=6+22*h
 a+=P(f'M-33 3 Q-34 {bot+18} 1 {bot+12} Q36 {bot+3} 33 -1Z','#af6192' if wide else '#cf89a3')
 a+=hatch(r,-24,bot-3,31,bot-6,-7,14,19,.95)
 a+=pen(r,(-30,9),(-23,bot+17,13,bot+15),(30,bot-8),w=1.91)
 if h>.045:
  sh=f'M-31 3 C-32 {top+5} -9 {top-6} 9 {top}Q32 {top+1} 32 3 C34 {bot} 12 {bot+3} 0 {bot+2} Q-30 {bot} -31 3Z'
  a+=P(sh,'#fffcf1',I,2.3)
  a+=P(f'M-30 2 Q-31 {top-9} 15 {top+2} Q30 {top+7} 32 1 Q20 {top+10} 1 {top+8}Q-17 {top+6} -30 2Z','#c5b1d4')
  if h>.54:
   a+=L(f'M26 -6l-6 7 -1 4 -8 6m10 -8l5 -2M-28 -2l7 -1 3 -3 7 2m-10 1l4 6',.55,'#eb7584')
  rad=(5.2+.48*sin(n*1.2+side) if wide else 11.5)
  if mood=='portal':rad=13.6
  gx=side*gaze*11-2 if mood!='portal' else 0
  gy=8 if mood=='shy' else 0
  a+=G(irisball(n,who,rad),gx,gy+3*(1-h) if mood!='portal' else 0,1,min(1,h*1.67))
  a+=pen(r,(-31,9),(-36,top+2,-8,top-3),(27,top-4,32,2),w=4.35)
  a+=pen(r,(-31,-1),(-28,bot+9,8,bot+1),(34,bot-1,32,1),w=1.64)
  if z:a+=P(f'M14 {top+1}L37 {top-8}L30 {top+5}L41 {top-2}L32 {top+15}L33 0 Q28 {top+4} 14 {top+1}Z')
  a+=hatch(r,25,top+8,2,top-2,4,-7,10,.9)
 else:
  a+=P('M-30 7Q0 -18 37 -15L9 1L29 6Q-3 5 -30 10Z')
  a+=pen(r,(-26,13),(0,3,30,8),w=1.8)
  a+=hatch(r,21,5,34,5,6,12,6,1.31)
 d=top-6
 a+=G(P('M-35 4Q-19 -11 11 -12L31 -9L45 0L18 -4Q-13 -7 -35 8Z'),0,d,1,1,22 if mood in ('shy','shock') else -18 if wide else 6)
 return a
@lru_cache(48)
def hair(who,j):
 r=Random(883+who);f=who==1
 dark,col,hi=('#600c45','#e91566','#ff98ae') if f else ('#100b26','#25204b','#51cee7')
 a=P('M-90 21Q-120 -9 -110 -63 L-129 -60L-105 -85L-121 -89Q-66 -157 -8 -129L-18 -156L12 -135L61 -153L47 -132Q109 -130 108 -71L126 -59L109 -54L114 -15L90 20L80 -39L-79 -36Z' if not f else 'M-107 55Q-130 -143 -6 -140Q117 -140 108 72L85 32L67 -43L-77 -40L-99 65Z',dark,I,3.6)
 for m in range(16):
  x=-93+m*12.4;y=-124+.005*x*x
  edge=m in [0,1,14,15]
  xx=x*(.996 if edge else .884)+(.3 if f else 13)+sin(m*41)*5
  yy=(-45 if f else -53)+sin(m*4.3+j*.64)*3
  if edge:xx=94*(1 if m>8 else -1);yy=(86 if f else 28)-r.random()*23
  elif m==7 and not f:yy=-10
  elif m in [4,9] and not f:yy=-26
  if f:yy+=min(0,abs(x)*.18-12)
  dx=sin(m*9+j*.54)*5+(7 if f else 20)
  a+=P(f'M{x-13} {y+12}Q{x+dx-10} {y+4} {x+16} {y+8}Q{xx+13} {yy-32} {xx} {yy} Q{xx-16} {yy-19} {x-13} {y+12}Z',col,dark,1.26)
  a+=pen(r,(x-8,y+9),(x+dx,y-10,xx+6,yy-20,xx,yy),w=6,c=dark)
  a+=pen(r,(x-2,y+15),(x+dx,y-2,xx+14,yy-21,xx,yy),w=1.79)
  a+=blade(x+6,y+6,x+dx*.61+6,y+27+r.random()*13,2.6,hi)
  a+=blade(xx,yy+5,x-8,y+2,2 if not f else 1.1,I)
  for ix in range(4):
   xx1=x+ix*2;yy1=y+17+5*sin(x*.04)+r.uniform(-3,3)
   a+=blade(xx1,yy1,xx1+3,yy1+4+r.random()*11,1+r.random()*2,hi if f else '#7167c4')
 if f:
  for y in (-65,-51):a+=G(rect(-15,-4,38,8,ice,3,I,2)+L('M-11 -1h24',1.3,W),-91,y,.97,1,-26)
 else:a+=P('M-28 -125Q-7 -177 39 -154L27 -145L42 -138Q12 -147 -11 -118Z',dark,I,2)
 return a
def greens():
 return P('M-12 -6Q-3 -16 4 -7L12 -10L10 -3Q16 1 4 5L-2 11L-10 5Z','#89ed28',I,1.7)+L('M-7 6L6 -5M-2 1L-4 -6M2 -2L9 0',1.52,'#215329')+blade(7,-4,27,-24,2,'#38862b')
def head(who,n,mood='idle',gaze=0,op=1,bare=False):
 n=int(n);f=who==1
 r=Random(18+n//3%4)
 jaw=(146+8*sin(n*1.158) if mood in ('yell','panic') else 118 if mood in ('grit','shock') else 106)
 a=P('M-71 -36Q-115 -3 -106 82L-115 109Q-35 129 0 87Q72 138 115 102L103 71L97 -58Z','#9d0949',I,4) if f else ''
 for sg in (-1,1):
  a+=G(ear(r,0),sg*80,0,-sg,1,-9*sg)
  if f:a+=O(92*sg,40,5,yl,5,I,2)
 light='#ffd9be' if not f else '#ffdbd8'
 a+=P(f'M-89 -34Q-85 -124 1 -120 Q98 -116 88 -11L81 44L57 {jaw-37}Q21 {jaw+7} -8 {jaw} L-37 {jaw-14}L-77 55Z',light,I,3.2)
 a+=P(f'M-84 -11L-79 33L-59 64L-37 {jaw-21}L15 {jaw-3}L-8 {jaw-1}L-37 {jaw-15}L-76 54Z M-83 -14L-89 -58L71 -68L81 -39L51 -41L14 -24L4 -36L-6 -19L-33 -33Z','#dc879b')
 a+=P('M58 52L79 18L88 -9L80 43L63 65L73 42Z M50 -53L75 -69L81 -17Z',ice)
 for side in [-1,1]:
  a+=G(hatch(r,40,49,73,33,-1,-21,13,2.1,'#f66a74'),0,0,side,1)
  a+=G(hatch(r,31,91,63,67,0,-16,9,1.),0,0,side,1)
  a+=G(eyeball(who,n,mood,side,op,gaze),side*42,0,side*(1+.063*side),1.09 if side>0 else .98)
 a+=nose(r,0,'grit' if mood=='yell' else 'idle',0)
 a+=pen(r,(-10,-32),(-4,-27,-3,-20),(4,-32),w=1.9)
 a+=hatch(r,0,-32,8,-38,-17,-11,5,1.47)
 if f and (mood in ('smile','portal','shy') or 640<=n<692):
  a+=P('M-48 50Q-3 39 43 49L53 44Q42 89 0 86Q-42 84 -48 50Z',wh,I,3.1)
  a+=L('M-42 61 Q-3 72 45 60M-44 58Q-17 67 4 64Q36 63 45 56',1.16)
  for j in range(-3,4):a+=L(f'M{j*12} 48l{j*.96} 14l{-1.86*j} {20-abs(j)*2}',1.08)
  a+=G(greens(),7,60,.68*(1+.23*S(677,685,n)),.72,-14)
  a+=L('M-46 48l-11 -4M-36 78Q-4 100 27 83',2)
 else:
  m={'yell':'yell','panic':'yell','shock':'alert','pain':'grit','shy':'alert','relief':'smirk'}.get(mood,mood)
  if not bare:a+=G(mouth(r,m,0,n*.101),0,-2 if m!='yell' else 0,1,1.06 if m=='yell' else 1)
 a+=pen(r,(-72,58),(-31,jaw-4,-11,jaw),(-1,jaw+2,21,jaw-5),w=2.2)
 a+=G(hair(who,n//2%9),0,-2)
 if not f:a+=G(rect(-16,-7,32,14,'#ffbd62',5,I,1.7)+rect(-6,-6,12,12,'#ffe6a0',0,'#b5573b',1.)+O(-10,1,1,'#b5573b')+O(10,0,1,'#b5573b'),-64,47,1,1,20)
 if mood not in ('idle','smile','relief','blink'):a+=G(drop(n),79,27+9*cos(.22*n),.88,.92,-8)
 return a
