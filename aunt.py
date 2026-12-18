"""The two regulars. Independent ink contours, anchored about the bridge of the nose, then the pelvis."""
from stage import *
from functools import lru_cache
from math import *
from random import Random
N='#0b0715'; HAIR='#151021'; HL='#504065'; A='#ffd2c2'; B='#ffa294'; C='#da5c62'; GUM='#cc2841'; H='#fff6df'
AMBER='#ffb912'; GOLD='#ffdf4b'; VV='#503357'; TURQ='#00b3aa'; RED='#ed1836'; JADE='#10bb7f'
def nick(r,*pts,w=1.4,c=N):
 return pen(r,*pts,w=w,c=c,shake=.33,pressure=1.17)
@lru_cache(1)
def perm():
 r=Random(105)
 a=P('M-137 26Q-156 -110 -69 -141Q61 -178 103 -69Q137 -19 82 23L-50 77Z',HAIR,N,6)
 for i in range(19):
  phi=pi*(.78+i*.079)
  x=-16+(124+9*sin(i*3.5))*cos(phi);y=-10+(127+10*sin(i*5.8))*sin(phi)
  z=r.uniform(.82,1.16)
  q=P('M-29 -8C-30 -41 17 -48 28 -27L25 -34Q45 -22 31 -4Q39 15 16 29L18 24Q-29 42 -37 10L-31 15Q-43 -5 -27 -14Z',HAIR,N,3.7)
  q+=P('M-26 -11Q-4 -44 24 -18L9 -23L16 -13L-2 -24L1 -19L-8 -21L-7 -15L-13 -18L-17 -10L-16 -16Z',HL if i%3 else '#6f6086')
  q+=nick(r,(-34,6),(-29,-35,31,-23,19,4),(12,19,-14,20,-10,-2),(-1,-12,8,-4),w=3)
  q+=nick(r,(-22,-14),(-19,-36,8,-27,20,-31),w=2.6,c='#736392')
  q+=L('M-26 12Q-12 36 20 16M-29 1Q-25 -14 -10 -14',2.3,N)
  a+=G(q,x,y,z,z,i*14+45)
  for j in (3,6,10):
   X=x+cos(phi)*27;Y=y+sin(phi)*29
   a+=blade(X,Y,X+8*cos(phi)+j*sin(phi),Y+8*sin(phi)-j*cos(phi),2.65,HL if j==10 else N)
 return a
@lru_cache(1)
def fringe():
 a=''
 r=Random(137)
 for i in range(10):
  x=-109+21*i
  y=-108+.0026*(x-4)**2-6*cos(i*1.31)
  a+=G(P('M-32 18Q-41 -6 -23 -19Q-17 -29 3 -18Q34 -31 30 4L24 2Q25 27 9 25L8 19Q-6 37 -29 15L-26 24Z',HAIR,N,2.9)+L('M-26 4C-18 -19 17 -13 11 3Q4 16 -6 4M-21 4Q-7 23 4 12',2.1,N)+P('M-28 -8L-16 -18L-19 -13L-3 -17L-10 -11L6 -11Q-12 -11 -28 2Z','#675082'),x,y,1.08,.9,13*i-70)
 a+=P('M-98 -59L-94 -9L-111 -40L-111 -26Q-147 -71 -104 -93Z M91 -62L96 -14L103 -31L103 -22L119 -73Z',HAIR,N,3)
 a+=nick(r,(-88,-49),(-77,-79,-115,-59,-87,-21),w=2.4)
 return a
def plume(n):
 # Tied bun and two flying silk tails
 r=Random(486);t=n*.38
 a=''
 for j in (0,1):
  q=[];b=[]
  for i in range(17):
   f=i/16
   x=-103-(152-j*54)*f
   y=-115+f*(35-57*j)+f*(29*sin(t-j-6*f)+21*sin(3.4*f+t*.57))
   q.append((x,y-12-4*f));b.append((x,y+10+9*f))
  a+=poly(q+[(q[-1][0]+14,(q[-1][1]+b[-1][1])/2)]+b[::-1],AMBER if j else GOLD,N,3)+L('M'+xy(q),2,N)+L('M'+xy([(x,y+5) for x,y in q]),2.7,'#fff56e')
 a+=P('M-126 -44Q-151 -83 -124 -105Q-134 -153 -77 -152Q-26 -159 -16 -116Q31 -149 72 -106L69 -113Q109 -85 105 -38L92 14L-83 47L-108 24Z',HAIR,N,4.7)
 a+=G(O(0,0,47,N,42)+P('M-44 -4L-24 -26L-31 -15L-19 -22L-22 -14L-5 -20L-2 -16L12 -25L7 -17L20 -23L40 -8Q12 -53 -20 -34Z',HL)+L('M-41 9Q-6 45 29 17 M-27 10Q-7 31 30 11',2.2,HL),-97,-123,1.13,1,-18)
 a+=L('M-66 -80L-156 -171',7,N)+L('M-66 -80L-156 -171',3,GOLD)+O(-155,-169,9,RED,9,N,3)+O(-158,-172,2.8,H)
 a+=P('M-74 -85Q-62 -119 -23 -125L-47 -109L-25 -117L-28 -110L-5 -117L-30 -99L-14 -103L-29 -94Z M-4 -96L32 -118L12 -101L44 -112L36 -106L60 -104L31 -98Z',HL)
 for i in range(9):a+=blade(-98+i*3,-88+i,25+i*6,-124+i*2,2,N,.8,-1.2)
 return a
def band():
 a=P('M-94 -70Q-68 -107 -13 -111Q-47 -92 -89 -11L-88 11L-98 -1Q-121 -37 -94 -70Z M71 -86Q113 -52 91 -17L76 -53Z',HAIR,N,3)
 a+=P('M-111 -50Q-58 -106 97 -87L100 -60Q-35 -78 -105 -15Z',GOLD,N,3.3)
 a+=P('M-109 -42L-67 -73L-75 -61L-41 -70L-86 -45L-57 -49L-105 -18Z',AMBER)
 return a+L('M-102 -42Q-49 -91 90 -82',3,'#fff6af')+L('M-70 -52Q-27 -72 86 -67',2.7,'#ec412e')
def eye(n,k,mood,d,gaze):
 r=Random(73+d)
 fire=mood in ('yell','fury');startle=mood=='shock'
 ang=18 if fire else -18 if startle else -7
 ht=(40 if fire else 51 if startle else 18 if mood=='smug' else 26)+2.5*sin(n*.65+1.2*d)
 if mood=='laugh':ht=13;ang=13
 s=1 if d<0 else .9
 y=-2+2*d
 z=1+.058*cos(n*.72+d) if fire else 1
 a=P('M-37 3Q-26 -52 17 -45Q40 -37 48 7L24 -7L-3 -17Z','#bd515c')
 if mood=='laugh':
  a+=P('M-34 4Q-14 -30 29 -13L44 4L28 -2Q-11 -14 -34 4Z')
  a+=L('M-37 11Q4 -6 29 7M15 14L34 11',1.7)
 else:
  e=O(0,0,45,'#fffef5',39,N,3)
  e+=P('M-43 -7Q-22 -48 24 -29Q-16 -42 -42 7Z','#ffa898')
  e+=nick(r,(-43,7),(-49,-49,27,-49,41,-10),(46,7),w=3.6)
  e+=nick(r,(-43,2),(-42,30,5,53,35,26),w=2.1)
  for j in range(3):
   v=-9+j*4;e+=blade(34,v,54+j*3,v-10,3)
  if fire or startle:
   e+=L('M-42 10L-30 8L-29 2L-16 0M-31 8L-20 14L-12 13 M39 -9L32 -6L27 -9L20 -3M29 -8L31 -16M4 37L10 26L15 25L16 20',.97,'#c6414e')
  rad=4.7 if startle else 8.5 if fire else 12.4
  gx=gaze*d*(21 if fire or startle else 14)+.9*cos(n*.74+d)
  gy=-4+2*sin(n*.51+d)
  e+=G(O(0,0,rad,'#fb941d' if not k else '#86edc4',rad+1,N,1.9)+O(0,0,rad*.61,N,rad*.76)+O(-2*d,-2.4,1.8,'white'),gx,gy)
  e+=L('M23 33Q-12 55 -36 24M-40 -14Q-26 -42 1 -41',1.28)
  e+=hatch(r,24,32,-15,40,4,9,13,1.21)
  a+=G(e,0,0,1,ht/39)
 # razor eyebrows and crow's feet
 a+=G(P('M-43 3L-31 -5L18 -9L26 -13L22 -9L51 -10L42 -5L57 -4L27 0L36 3L14 3L-31 12L-24 8L-43 9Z',N),-1,-ht*.85-4,1,.82+.21*sin(n*.49+d),-ang)
 if fire:a+=L('M-40 -6L-48 -28L-41 -19M-26 -23L-30 -34M-9 -38L-13 -45',2.4)
 a+=L('M46 3L56 -5M43 10L54 12M41 15L52 23M14 40L32 32',1.43,N)
 return G(a,46*d,y,d*s*z,s*z,-d*(13 if fire else 0))
def grin(n,k,mood):
 r=Random(211)
 if mood=='calm':
  return L('M-36 1Q-26 1 -21 -2L-6 -1Q11 -10 32 1M-9 7H14',2.8)+P('M-26 0Q-11 23 23 2L-2 7Z',GUM)
 if mood=='shock':
  return G(O(0,0,29,N,43,GUM,5)+L('M-17 -28Q8 -41 17 -24',6,H)+P('M-22 21Q0 -5 23 22Q13 41 -5 40L-17 34Z','#ed5872'),0,19,.73+.24*sin(n*.48),1)
 if mood=='smug':
  return G(P('M-57 -9Q2 12 50 -17Q10 30 -26 18Z',H,N,4)+L('M-25 -1L-23 13M-12 0L-9 15M1 0L4 13M15 -4L18 8M29 -9L31 1',1.76,VV)+L('M-62 9L-68 -3L-54 -21M38 -26L50 -24L60 -12M-33 21L-19 26',2.15,N),0,0,1.08,1.14,-8)
 v=(1+.115*sin(n*.75))
 screaming=mood in ('yell','laugh')
 h=(70 if screaming else 9)*v
 a=P(f'M-60 13Q-59 -16 -20 -14L10 -20Q50 -23 58 -4Q59 {h-6} 44 {h+20}Q12 {h+40} -44 {h+24}L-57 {h+6}Z',GUM,N,3.8)
 a+=P(f'M-55 13Q-52 -7 -28 -6Q23 -19 51 -2L44 {h+10}Q17 {h+29} -37 {h+19}L-51 {h+6}Z',N,N,2)
 if screaming:
  a+=G(P('M-43 9Q-39 -25 -7 -15Q26 -27 43 7Q25 26 -32 17Z','#f66273',N,3)+L('M-7 -13L4 -6M-30 2L-17 -8',2.4,'#a7354b'),0,h-2)
 for bottom in (0,1):
  teeth=''
  for j in range(8):
   x=[-49,-39,-27,-15,1,15,28,38,46][j]
   wd=[10,12,12,16,14,13,10,8][j]
   b=r.uniform(-1,2);y=-7+.0029*x*x-.1*x+b
   teeth+=P(f'M{x} {y}l{wd} {-2+r.random()}L{x+wd+2} {y+13}Q{x+wd-3} {y+18} {x+2} {y+16}Z',H if j!=5 or k or bottom else GOLD,N,1.6)
  a+=G(teeth,0,h+12 if bottom else 0,.89 if bottom else 1,-.76 if bottom else 1,1)
 a+=L('M-66 22Q-68 -10 -44 -20M41 -19L58 -14L65 -3M-48 6L-51 17',1.8,N)
 return G(a,0,0,.91 if k else 1,.91,2*sin(n*.71))
def face(n,k=0,mood='fury',gaze=1):
 if 168<=n<668 or 756<=n<816:
  from wildface import draw
  return draw(n,k,mood,gaze)
 r=Random(368+k)
 flame=mood in ('yell','fury')
 scream=mood in ('yell','laugh')
 j=(49 if scream else 20 if mood=='shock' else 0)*(1+.18*sin(n*.75))
 a=plume(n) if k else G(perm(),0,0,1+.017*cos(.49*n),1+.024*sin(.62*n),1.68*sin(n*.48))
 a+=G(ear(r,1),-99,6,1.33,1.18,4)
 if k:
  a+=P(f'M-91 -78Q-25 -122 78 -89L93 -26L96 31L80 49L73 68L62 {117+j}L21 {144+j}L-8 {139+j}L-68 {90+j*.32}L-80 49L-102 26Z',A,N,4)
  a+=P(f'M-99 -38L-67 33L-43 50L-52 59L-24 {93+j}L21 {141+j}L-61 {89+j*.32}L-79 51L-89 45Z M74 35L95 15L77 53L65 65Z',B)
  a+=P('M-85 26L-49 49L-72 56L-87 38Z M68 43L88 30L77 49Z',C)
 else:
  a+=P(f'M-108 -59Q-19 -141 86 -74L101 -12L103 24Q121 48 99 77Q93 {112+j} 41 {128+j}Q-26 {150+j} -77 {96+j*.42}Q-109 77 -112 31Z',A,N,4.3)
  a+=P(f'M-106 -50L-100 31L-77 39L-68 69L-42 97L-21 {90+j}L36 {124+j}Q-22 {147+j} -75 {93+j*.46}Q-109 69 -110 24Z M92 28Q120 40 95 72L73 86L93 62Z',B)
  a+=L(f'M-50 {101+j*.7}Q-11 {139+j} 43 {118+j}',2.1)
  a+=O(-73,47,24,B,13)+O(80,48,19,B,11)
 a+=O(-64 if k else -81,56,2.37,N)
 for d in [-1,1]:
  a+=G(L('M24 39Q48 34 57 58L68 76M31 46Q49 44 55 65M66 65L77 62',1.9,N)+hatch(r,55,51,84,41,4,13,11,1.28,C),0,0,d,1)
  a+=G(hatch(r,8,-35,55,-44,-2,19,10,1.8,'#882039'),0,0,d,1)
 if flame:
  a+=P('M-69 -55L-22 -45L3 -23L2 0L-31 -11Z M64 -49L8 -17L12 -3L43 -18Z',C)
  a+=L('M-30 -60L-10 -43L-3 -30L1 -52M18 -57L5 -36M-81 -42L-60 -34M-68 -57L-57 -53',2.1)
 a+=L('M-24 -58Q-6 -53 25 -60M-19 -65L18 -69',1.64,N)
 for d in (1,-1):a+=eye(n,k,mood,d,gaze)
 a+=G(grin(n,k,mood),11,71 if not k else 74,1,.92,-3)
 a+=G(P('M-5 -16L15 8L22 15L11 24L-4 24L-16 16L-17 8Z',B)+L('M-7 -17L0 0L16 11L23 12L13 19M-17 6Q-28 16 -8 22',2.5,N)+P('M-13 17Q-17 7 -3 13L4 20L-4 17L-8 18Z')+O(13,17,2.8,N,1.5)+hatch(r,-18,-2,-14,7,11,7,6,.97),9,18,1.12 if k else 1,1.29 if k else 1,1)
 for d in [-1,1]:
  a+=G(hatch(r,49,79,59,90,18,-5,9,1.18)+L('M45 66L55 83L61 103M28 118L39 111',1.6,N),8,0,d*(.78 if k and d==1 else 1),1+j*.006)
 if k:a+=band()+O(-113,47,8,JADE,8,N,2)+O(-114,44,3,H)
 else:
  a+=fringe()
  for x,y,z in [(-118,48,1.14),(101,55,.77)]:
   hoop=O(0,21,12,'none',23,N,10)+O(0,21,12,'none',23,AMBER,5.7)+L('M-11 13Q-16 31 0 44',3,'#ffffbb')+O(0,0,5.5,GOLD,6,N,2)
   a+=G(hoop,x,y,z,z,28*sin(n*.59+x))
 if mood in ('yell','shock'):
  a+=G(drop(n),-92,4+12*sin(.47*n),.77,.95,-39)
 return a


# Geometry for all five action breakdowns. Coordinates are relative to pelvis.
def plus(a,b):return (a[0]+b[0],a[1]+b[1])
def minus(a,b):return (a[0]-b[0],a[1]-b[1])
def rot(u,r):
 c=cos(radians(r));s=sin(radians(r))
 return u[0]*c-u[1]*s,u[1]*c+u[0]*s
def polar(u,r):return u*cos(radians(r)),u*sin(radians(r))
def unit(A,B):
 x,y=minus(B,A);m=max(1,hypot(x,y));return x/m,y/m
def ang(A,B):
 x,y=minus(B,A);return degrees(atan2(y,x))
def lerp(a,b,f):return a+(b-a)*f
def tip(n,k=0,near=True):
 if near:return (611+22*sin(n*.31+k),9+17*cos(n*.38+k))
 return (500+23*cos(n*.41+k),-240+18*sin(n*.47+k))
@lru_cache(2)
def rose(big):
 a=''
 for j in range(5):
  q=P('M-4 -1Q-16 -10 -7 -18L-1 -15L3 -20Q16 -14 5 -3L1 1Z','#ffc0b6' if big else '#ff8490','#7e1830',1.27)
  q+=blade(0,-4,-4,-13,3.67,'#da3248')
  a+=G(q,0,0,1,1,j*72)
 return a+O(0,0,5.7,AMBER,5.7,N,1.35)+O(-1,-1,1.6,H)
def flowers(points):
 a=''
 for j,(x,y,z) in enumerate(points):
  b=P('M-4 4Q-17 24 -30 14L-27 10L-31 9Q-23 5 -4 4Z','#55c684','#51132b',1.12)+rose(j%3==1)
  a+=G(b,x,y,z,z,(j*71)%240)
 return a
@lru_cache(2)
def jacket(k):
 r=Random(398)
 if not k:
  a=P('M-47 -247L-93 -243Q-133 -224 -126 -177L-142 -140L-134 -105Q-157 -71 -138 -55L-154 -22L-145 8Q-100 33 29 25L104 13L117 -33L112 -57Q158 -89 127 -154L110 -187Q118 -263 58 -251Z',RED,N,6.8)
  a+=P('M-96 -239Q-127 -212 -76 -179L-98 -144L-59 -90L-94 -112L-113 -73L-85 -72L-40 -84L-95 -57L-79 -37L-42 -30L-95 -25L-40 -15L-105 -11L-76 20L-144 7L-151 -21L-133 -56L-142 -73L-131 -106L-138 -141L-124 -175L-119 -214Z M22 -73L98 -105L131 -133Q143 -100 112 -66L91 -60L112 -61L99 -48L81 -51L46 -27L67 -58Z M18 -1L112 -35L102 11L49 19L71 2Z','#9c1333')
  a+=flowers([(-94,-160,.85),(-55,-121,1.04),(-102,-82,.84),(-44,-54,.86),(-117,-15,1.0),(-64,-9,.5),(-13,-166,.68),(12,-101,.88),(16,-26,1),(96,-149,1.12),(109,-92,.67),(92,-42,.65),(72,-6,.6)])
  a+=P('M-72 -229L-43 -251L69 -242L98 -205L58 -115L46 -139Z','#9a102a',N,4)
  a+=P('M-45 -242L48 -147L58 -109L91 -193L47 -238Z','#ffd686',N,4)
  a+=P('M32 -141L58 -104L51 1L63 3L71 -104L60 -146Z','#8c1333',N,3)
  for j in range(3):
   a+=G(P('M-29 -3Q-39 -8 -41 -2Q-41 5 -25 5L21 5Q34 4 31 -3L26 -5Z',AMBER,N,2)+O(0,1,6,GOLD,7,N,2),63-3*j,-89+j*35,.8,.9,-6)
  a+=L('M-146 0Q-16 36 106 5',2.4,AMBER)
  a+=P('M-111 -203L-119 -173L-114 -136L-98 -141L-106 -123L-96 -96L-91 -137L-80 -145Z M81 -172Q115 -141 130 -120L114 -161L96 -175Z','#ff7a65')
  a+=hatch(r,-126,-50,-70,-23,6,-19,15,2.6,N)+hatch(r,2,-63,24,-57,15,-21,7,1.81,N)
  a+=L('M-138 -60L-117 -56L-99 -69M-124 -42L-44 -34L-65 -22M100 -117L57 -78M87 -66L104 -69',2.7,N)
 else:
  a=P('M-56 -261Q-88 -267 -104 -224L-89 -161L-96 -137L-74 -106L-93 -74L-79 -68L-93 -12L-83 7Q-15 30 72 14L91 -23L79 -69L93 -93L83 -113Q120 -157 93 -191L86 -237Q63 -272 19 -265Z',TURQ,N,6.6)
  a+=P('M-91 -215L-47 -183L-69 -157L-47 -137L-30 -100L-76 -126L-58 -100L-66 -72L-51 -84L-65 -36L-35 -23L-80 -13L-90 -20L-79 -66L-83 -79L-71 -108L-93 -138Z M72 -76L94 -109L55 -66L-9 -62L38 -50L61 -58L52 -31L83 -44Z M72 -143L97 -175L70 -167L52 -133L55 -123Z','#046075')
  a+=P('M-93 -206L-22 -168L42 -158L99 -182L100 -150L44 -129L-39 -142L-89 -156Z','#fff4c6',N,3)
  a+=P('M-95 -190L-6 -151L45 -146L101 -164L104 -149L47 -131L-19 -136L-86 -156Z',AMBER)
  a+=P('M-87 -251L-57 -289L11 -236L56 -280L91 -251L77 -211L28 -175L-31 -186Z','#175070',N,5)
  a+=P('M-58 -277L-9 -183L17 -155L42 -171L65 -234L40 -197L21 -189Z',H,N,3)
  a+=L('M26 -175L36 -120L31 -52L37 8',8,N)+L('M26 -175L36 -120L31 -52L37 8',3.5,H)
  for j in range(22):
   y=-145+j*6.6;a+=line(29,y,35,y+2,1.5,N)
  a+=P('M-92 -13Q-23 3 80 -20L74 12L53 21Q-48 31 -87 5Z','#136882',N,4)
  a+=L('M-87 -5Q-26 16 74 -7',5,H)
  a+=P('M-55 -85L-38 -82L-54 -27L-77 -28Z','#035067',N,3)
  a+=L('M-65 -32L-49 -79M-53 -214L-15 -180M54 -179L81 -222',4,H)
  a+=hatch(r,-75,-122,-37,-98,15,-8,11,2.2,N)
 return a
@lru_cache(4)
def sneaker(k,sole=False):
 # Long Chinese cloth shoe or track shoe, higher heel seen during the slide.
 if sole:
  a=P('M-61 16Q-79 -11 -38 -25Q-8 -37 19 -46Q42 -50 91 -33Q123 -7 96 28Q76 61 23 42L-39 35Q-57 34 -61 16Z',H,N,6)
  a+=P('M-52 14Q-67 -14 -16 -21L17 -27L13 27L-33 26Z M22 -35Q84 -50 92 -15Q110 19 70 34L20 33Z','#884554' if not k else '#263356',N,4)
  for i in range(9):
   x=-42+i*15
   a+=L(f'M{x} {-14-9*(i>4)}l9 24 -6 13',5,'#fb7261' if not k else AMBER)
  return a
 c=GOLD if k else RED
 a=P('M-45 -46L24 -39L58 -16L92 -10Q109 2 105 22Q47 53 -49 30L-55 -8Z',c,N,5.6)
 a+=P('M-47 -22L0 -13L33 -26L-1 -32L-36 -38Z',N)
 a+=P('M-48 -7L-38 9L-16 10L14 -1L32 -12L47 -4L23 6L29 12L62 19L-48 23Z','#ec8130' if k else '#9b1738')
 a+=P('M-53 10Q18 31 101 5L106 25Q49 51 -52 30Z','#fcf0cf',N,4.8)
 a+=L('M-45 19Q-5 31 65 23M-14 -3L16 -21M-3 5L33 -16M13 6L43 -9',3,N if not k else '#3b2747')
 a+=G(rose(True),52,-7,.47,.7,-9) if not k else P('M-33 4L2 -7L20 -25L37 -20L2 1Z',TURQ,N,2.4)
 a+=L('M75 -7L87 -3M-44 -16L-41 3',3,H)
 return a
@lru_cache(2)
def fist(k):
 a=P('M-7 -29L24 -32L56 -46Q68 -56 76 -44L91 -44Q107 -44 108 -28Q121 -21 114 -9Q122 3 109 13Q105 29 90 34L61 40L18 34L-6 25Z',A,N,5.3)
 a+=P('M-5 18L27 22L53 29L56 15L71 17L100 11L111 3L103 17L89 30L78 28L66 37L16 31Z',B)
 a+=P('M43 -34L77 -45Q104 -42 92 -27L64 -20L55 -8L62 2Q43 1 35 -10Z',A,N,3.4)
 a+=L('M58 8L67 21L78 15L79 -4M106 -27L93 -18L75 -15M108 -7L87 -2L78 1M102 14L89 11L79 13M59 -43L66 -30M36 -26L14 -17M67 -17L65 -5',2.42)
 a+=P('M77 -43Q104 -46 94 -33L81 -32Z',RED if not k else H,N,1.6)
 return a
def reach(n,k,near=True):
 # The index tip is pinned to (167, 0); the four other fingertips recoil on the wrist.
 r=Random(241)
 a=P('M-12 -24L22 -28L49 -34L81 -23L96 -10L94 21L73 44L42 43L1 31L-10 24Z',A,N,4.5)
 a+=P('M-8 19L19 10L46 18L74 23L78 41L46 46L21 36L0 30Z',B)
 for j in (4,3,2,1,0):
  b=sin(n*.48+1.7*j)
  X,Y,w,v,angle=[(24,-12,17,69,-49+9*b),(75,-9,12,92,6.4),(79,9,12,87,22+4*b),(72,25,11,77,36+5*b),(59,33,10,57,55+12*b)][j]
  length=v-12
  bend=-6+5*b if j!=1 else -3
  p=P(f'M-5 {-w}L{v*.37} {-w+bend}L{v*.64} {-w-1+bend}L{length} {-w*.87}Q{v} {-w*.79} {v} 0Q{v} {w} {length} {w*.82}L{v*.63} {w*.81+bend}L{v*.47} {w+bend}L-4 {w}',A,N,3.76)
  p+=P(f'M-6 {w-2}L{v*.38} {w+bend-2}L{length} {w*.58}L{v*.69} {w*.09}L{v*.31} {bend}Z',B)
  p+=L(f'M{v*.5} {w+bend-2}l6 -7m-9 1l5 -6M{v*.74} {bend-6}l-3 5',1.66,N)
  p+=blade(v*.37,-w-bend,v*.33,w,1.95,N)
  if near:p+=G(P('M-11 -6Q4 -11 6 -3L3 0L-8 2Z',RED if not k else '#ff8d7e',N,1.6)+L('M-8 -3L0 -5',1,H),v-10,0,.9,.81)
  if not near:p+=L(f'M{v*.35} {bend-6}l-2 14M{v*.32} {bend-4}l-2 9',1.8,C)
  a+=G(p,X,Y,1,1,angle)
 a+=P('M-6 -21L40 -21L77 -15L77 -1L68 16L58 36L19 28L-4 23Z',A)
 if not near:
  a+=P('M16 -21Q39 -19 54 8L45 26L18 23L28 4Z',B)
  a+=L('M74 -16L60 -14L53 -9L47 -12L36 -10M67 1Q40 6 32 26M71 12Q62 27 41 31M25 25Q45 -1 22 -19M16 -9L27 -11',2.42,N)
  a+=hatch(r,3,6,19,24,8,-4,8,1.28,N)
  return a
 a+=L('M15 -19Q36 -22 54 -9L67 -9M71 1L54 0L16 -10M34 9L63 14M41 19L56 25M17 8L28 19M-2 16Q22 8 24 -3',2.21,N)
 a+=hatch(r,29,21,53,31,6,-7,10,1.53,C)
 if not k:a+=G(O(0,0,6,GOLD,12,N,2)+O(-1,-5,4,JADE,5,N,1.4),91,40,1,1,30)
 return a


def limb(A1,B1,C1,widths,colors,side,k,arm=False):
 # Separate taper, folds and crosshatching on either side of a continuous inked bend.
 r=Random(451+side)
 color,shade,hi=colors
 a=''
 for ix,(q,b,w,W) in enumerate(((A1,B1,*widths[:2]),(B1,C1,*widths[1:]))):
  dx,dy=minus(b,q)
  l=max(1,hypot(dx,dy));u,v=dx/l,dy/l
  s=side
  def pt(f,m):
   R=lerp(w,W,f)*m*s
   return q[0]+f*dx+v*R,q[1]+f*dy-u*R
  def pts(seq):return [pt(*m) for m in seq]
  def strip(seq,col):return poly(pts(seq),col)
  fingers=[(-.13,.61),(.04,.98),(.35,.97),(.59,1.04),(.77,.9),(.8,1.07),(.96,.98),(1.08,.7),(1.08,-.72),(.94,-1.02),(.79,-.95),(.74,-1.12),(.67,-.99),(.5,-1.04),(.11,-1.03),(-.07,-.81),(-.17,-.42),(-.14,.41)]
  if ix:fingers=[(-.10,.45),(.03,.94),(.22,1.11),(.62,.97),(.79,1.09),(.85,.96),(.98,.88),(1.035,-.89),(.9,-.91),(.78,-1.06),(.71,-.91),(.39,-1.01),(.19,-1.12),(.04,-1.02),(-.09,-.7)]
  a+=poly(pts(fingers),color,N,5.48)
  a+=strip([(-.07,-.44),(.06,-.93),(.28,-.88),(.39,-.98),(.58,-.91),(.75,-.99),(.76,-.85),(.98,-.8),(.96,-.41),(.82,.11),(.88,-.54),(.58,-.32),(.67,-.64),(.34,-.21),(.42,-.44),(.25,-.49),(.3,-.14),(.08,-.5)],shade)
  a+=strip([(.09,.88),(.32,.83),(.57,.94),(.77,.8),(.71,.56),(.48,.71),(.51,.52),(.24,.68)],hi)
  a+=blade(*pt(.42,.52),*pt(.79,.68),3.1,hi)
  if k:
   a+=strip([(.04,.78),(.36,.8),(.56,.69),(.95,.78),(.97,.22),(.67,.27),(.52,.15),(.15,.28)],H)
   a+=L('M'+xy(pts([(.05,.52),(.23,.57),(.52,.41),(.86,.52),(.94,.41)])),5.21,AMBER if arm else TURQ)
  elif arm:
   for j in range(2):a+=G(rose(j),*pt(.19+.36*j,.16*(-1)**j),.55 if ix else .91,.41 if ix else .75,ang(q,b)+27*j)
  for i in range(9):
   a+=blade(*pt(.35+.035*i,-.86),*pt(.54+.031*i,-.42+r.uniform(-.31,.1)),r.uniform(.85,2.3),N)
  for f0,y0,f1,y1 in ((.77,1,.61,.18),(.8,.88,.56,.55),(.91,-.71,.73,-.14),(.17,-.89,.33,.12),(.26,-.91,.42,-.53)):
   a+=blade(*pt(f0,y0),*pt(f1,y1),r.uniform(2.21,5.2),N)
  if not ix:
   a+=O(*B1,W*.74,color,W*.71)
  if ix:
   # Cover the artificial cut at the inner elbow, keep its crescent fold.
   X0,Y0=unit(B1,A1)
   X1,Y1=unit(B1,C1)
   fold=[(B1[0]+w*(X*along+Y*across),B1[1]+w*(Y*along-X*across)) for X,Y,along,across in [(X0,Y0,.62,-.44),(X0,Y0,.48,.62),(X0,Y0,.09,.72),(X1,Y1,.49,-.6),(X1,Y1,.54,.51),(X1,Y1,.18,.76),(X0,Y0,.13,-.74)]]
   fold.sort(key=lambda q:atan2(q[1]-B1[1],q[0]-B1[0]))
   a+=poly(fold,color)
   a+=blade(*pt(.15,-.84),*pt(-.11,.12),5.1,N)+blade(*pt(-.14,.38),*pt(.27,.8),3.8,N)
   a+=blade(*pt(.17,-.62),*pt(.08,.44),9.8,shade,.29,.32)
   a+=blade(*pt(.07,-.52),*pt(.19,-.22),3.8,N)
   cuff=[(.77,1),(.81,-1),(1.06,-.96),(1.06,.98)]
   a+=poly(pts(cuff),shade,N,4.3)
   a+=line(*pt(.96,.91),*pt(.96,-.94),4.55,hi)
   for j in range(7):a+=blade(*pt(.846,-.88+j*.27),*pt(.985,-.81+j*.27),1.96,N)
 return a
def shoeat(k,X,angle,mag=1,show=0):
 return G(sneaker(k,show>.48),*X,mag,mag,angle)
def pattern(n,*keys):
 i=int(n)%len(keys);j=i+1 if i+1<len(keys) else 0
 t=n%1
 # Catmull–Rom through adjacent pose controls.
 m,v,w,y=(keys[(i+q)%len(keys)] for q in (-1,0,1,2))
 return [c+.5*t*(d-a+t*((2*a-5*c+4*d-b)+t*(-a+3*c-3*d+b))) for a,c,d,b in zip(m,v,w,y)]
def stride(n,front,k,loc):
 t=(n+(0 if front else 6))%12
 kneeX,kneeY,x,y,r,z,sole=pattern(t,
  (142,121,215,309,-4,1.13,0),
  (117,129,77,307,0,1,0),
  (71,144,-49,304,3,1,0),
  (3,143,-176,284,22,1,0),
  (-106,119,-279,211,42,1.06,0),
  (-136,111,-307,140,59,1.16,0),
  (-122,121,-302,75,79,1.24,.3),
  (-51,117,-227,28,100,1.14,.87),
  (64,77,-108,48,83,.98,.53),
  (153,23,34,89,58,.99,0),
  (189,18,195,125,18,1.11,.8),
  (182,86,277,210,-26,1.32,.3))
 return (kneeX,kneeY),(x,y-loc[1]),r,z,sole
def legs(n,k,mode,far,loc,bend):
 s=1 if far else -1
 hip=(s*(30 if mode=='run' else 51),3)
 if mode=='run':knee,foot,r,z,sole=stride(n,not far,k,loc)
 elif mode=='stand':
  knee=(s*71+22,143);foot=(s*81+33,305-loc[1]);r=0;z=.92 if far else 1;sole=0
 elif mode=='dive':
  t=n*.43+(pi if far else 0)
  knee=(-166,68*s+42*sin(t))
  foot=(-328+49*cos(t),93*s+82*sin(t-.6))
  r=-71+24*cos(t+.7);z=.94+.16*cos(t);sole=.2 if far else .7
 elif mode=='ready':
  knee=(s*118+83,79+24*s);foot=(s*228+31,304-loc[1]);r=-13*s;z=1.12;sole=0
 else:
  t=.44*n+s*1.56
  knee=(s*(112+36*sin(t)),76+81*cos(t))
  foot=(s*(244+51*sin(t-.86)),129+152*cos(t-.63));r=-50*s+43*sin(t)
  z=1.12+.45*sin(t);sole=sin(t)
 colors=('#342848','#171325','#504b75') if k else ('#2b213b','#100d20','#49405c')
 widths=(51,39,26) if k else (60,51,33)
 a=limb(hip,knee,foot,widths,colors,s,k)
 return a+shoeat(k,foot,r,z,sole)
def stance(n,k,mode):
 # Compression and flight remain continuous even when the feet change support.
 t=(n%12)*pi/6
 w=sin(.43*n);v=sin(.24*n)
 if mode=='run':
  loc=(0,-24+31*cos(2*t-1.47))
  tilt=38+6*cos(t*2+1.2)
  return loc,tilt,4*sin(t)+10,1.01+.057*sin(t*2-1.48)
 if mode=='stand':return (0,-4+2*w),4+2*v,-7+3.8*v,1
 if mode=='dive':return (0,8*v),76+3*v,11+4*sin(.36*n),1.013+.036*w
 if mode=='ready':return (0,67+9*w),32+4*v,-5+4*w,.974+.025*v
 return (0,16*sin(n*.4)),14*sin(n*.32),29*sin(.37*n),1+.07*w
def eyes(n,k=0,mode='run'):
 loc,tilt,bob,h=stance(n,k,mode)
 return plus(loc,rot((24,(-314 if k else -295)*h),tilt))
def armplan(n,k,mode,far,shoulder,target=None):
 s=1 if far else -1
 z=1.;openhand=False;X,Y=shoulder
 if mode=='run':
  t=(n+(6 if far else 0))%12
  x1,y1,x2,y2,r,z=pattern(t,
   (-153,36,-274,6,173,.94),
   (-146,65,-259,81,172,.88),
   (-129,106,-190,166,145,.92),
   (-65,155,-6,217,20,1.02),
   (34,153,144,169,-6,1.29),
   (112,106,206,72,-22,1.43),
   (142,85,220,-15,-48,1.33),
   (118,109,205,40,-37,1.21),
   (65,129,160,110,-19,1.19),
   (-13,150,42,165,6,1.12),
   (-84,101,-90,206,99,1.1),
   (-124,58,-220,124,172,.94))
  el=(X+x1,Y+y1);W=(X+x2,Y+y2)
  if t<2 or t>10:openhand=True
  if not far:
   spread=exp(-.196*(t-6)**2)
   W=plus(W,(166*spread,76*spread))
   el=plus(el,(41*spread,57*spread))
   if 4<t<8:r+=9
  else:
   if 2<t<5.5:W=plus(W,(-74,-26))
   if t<=2 or t>=10:W=plus(W,(-86,-41))
  if far:z*=.88
 elif mode=='dive':
  z=(.89 if far else 1.43)+.035*cos(n*.56+s)
  r=-8+4*sin(.43*n+s)
  dst=tip(n,k,not far) if far or target is None else target
  W=minus(dst,rot((166.43*z,(-1.22 if far else 1.22)*z),r))
  el=(.6*X+.4*W[0],.48*Y+.52*W[1]-(72+22*sin(n*.44))*s)
  openhand=True
 elif mode=='stand':
  el=(X+s*78,Y+137);W=(X+s*63,Y+234)
  r=90-6*s+4*sin(.28*n);z=.8
 elif mode=='flail':
  t=.32*n+s*1.72
  el=(X+s*(132+19*sin(t)),Y-43+80*cos(t))
  W=(el[0]+s*(106+22*sin(t-.4)),el[1]-83+101*cos(t-.71))
  r=ang(el,W)+18*sin(t);z=.87+.39*cos(t);openhand=True
 else:
  if far:el=(X+94,Y+102);W=(X+181,Y+73);r=-25;z=.89
  else:el=(X-149,Y+51);W=(X-252,Y+13);r=191;z=1.12
 return el,W,r,z,openhand
def arms(n,k,mode,far,tilt,height,target):
 s=1 if far else -1
 # The nearer shoulder is dropped during a dive, clearing the jaw for tracking.
 A0=rot(((65 if k else 85)*s,(-198 if not k else -219)*height),tilt)
 if mode=='dive':A0=(145,-136 if far else 15)
 el,W0,r,z,openhand=armplan(n,k,mode,far,A0,minus(target,(0,8*sin(.24*n))) if mode=='dive' and target else None)
 if mode=='dive' and not target:
  W0=(W0[0],W0[1]-8*sin(.24*n))
 if mode=='dive' and target and far:W0=(W0[0],W0[1]-8*sin(.24*n))
 widths=(42,34,26*z) if k else (50,41,28*z)
 colors=(TURQ,'#01647a','#71ffce') if k else (RED,'#9e1536','#ff6c52')
 a=limb(A0,el,W0,widths,colors,s,k,True)
 if not k:
  jade=O(-4,0,13,'none',35,N,13)+O(-4,0,13,'none',35,JADE,8)+L('M-15 -7Q-16 -31 -5 -33',3.2,'#ddffb3')
  a+=G(jade,*W0,z,z,ang(el,W0))
 palm=reach(n,k,not far) if openhand else fist(k)
 hand=G(palm,*W0,z,-z if far and openhand else z,r)
 if not k:
  hand+=G(L('M-5 -36Q24 -7 -3 35',13,N)+L('M-5 -36Q24 -7 -3 35',8,JADE)+L('M-1 -31L5 -20',3,'#eeffb3'),*W0,z,z,ang(el,W0))
 return a,hand
def body(n,k=0,mode='run',mood='fury',target=None):
 loc,tilt,angle,h=stance(n,k,mode)
 A1,F1=arms(n,k,mode,True,tilt,h,target)
 A2,F2=arms(n,k,mode,False,tilt,h,target)
 a=A1+F1+legs(n,k,mode,True,loc,tilt)
 a+=G(P('M-85 -49Q-115 44 -34 73L49 57Q92 22 73 -47Z','#30233e' if k else '#201931',N,6),0,-1,1 if k else 1.2,1,tilt)
 a+=legs(n,k,mode,False,loc,tilt)
 a+=G(jacket(k),0,0,1,h,tilt)
 a+=G(P('M-40 -212L-16 -322L64 -330L76 -231L33 -169Z',A,N,5)+P('M-28 -222L-21 -275L69 -281L62 -220L49 -196L11 -206Z',B),0,0,1,h,tilt)
 x,y=minus(eyes(n,k,mode),loc)
 f=G(face(n,k,mood),x,y,1.01-.05*k,.95+(h-1)*.43,angle)
 a+=A2+f+F2 if mode!='dive' else A2+F2+f
 return G(a,*loc)
