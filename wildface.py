"""Action cels in head-local coordinates. Time runs in absolute market frames.
The bridge of the nose stays at (0,0) as each feature follows a different lag.
"""
from stage import *
from math import *
from random import Random
import aunt as a
N,A,B,C,H=a.N,a.A,a.B,a.C,a.H

def pulse(n,center,w):
 return exp(-((n-center)/w)**2)
def cues(n,k):
 # x = pull to one side, y = pull down or pancake, eyes, gape, pressure.
 x=y=p=g=b=0.
 def flick(center,w,dx,dy,eyes,open_,scale=1):
  nonlocal x,y,p,g
  f=pulse(n,center,w)*scale
  x+=dx*f;y+=dy*f;p+=eyes*f;g+=open_*f
 if n<336:
  c=cos((n+1.5*k)*pi/6)
  if n<221:
   x=-.13-.09*c;y=.19*c;p=.16-.04*c
  flick(216,2.35,.86,-.71,1.12,.22,.66)
  flick(219.5,2.5,-.71,.86,.45,.98,.64)
  flick(227+1.3*k,4.1,-1.04,.94,1,1,.64)
  flick(232,2.8,.78,-.42,.95,.66,.61)
  flick(244,2.4,.93,-.74,.8,.29,.68)
  flick(249+1.3*k,4.1,-1.12,.79,.92,.89,.65)
  flick(264,10,-.6,.14,.64,.2,.57)
  flick(283,5,.65,-.8,.76,.21,.57)
  flick(296,4,-.64,.64,.8,.42,.61)
  flick(301+.72*k,2.1,1,-1,1,.01,.67)
  flick(305+1.2*k,3.4,-.92,.89,.91,.9,.67)
  w=S(304,310,n)*S(327,318,n)
  t=(n-311)*.37+.82*k
  x-=w*(.31+.39*sin(t));y+=w*(.21+.39*cos(t));p+=w*.61;g+=w*.74
  flick(327,3.5,.57,-.4,.73,.71,.55)
 elif n<384:
  flick(350+5*k,3.3,-.71,.3,.55,.39)
  flick(357+5*k,1.95,.43,-.68,.81,.17)
  flick(360+5*k,2.13,-.51,.44,.41,.55)
  flick(366,1.49,.52,-1.16,.97,-.31)
  flick(369,2.48,-.96,.96,.84,1.17)
  flick(375,3.5,.71,-.36,.57,.58)
 elif n<504:
  flick(396+3*k,5.1,-.6,.33,.44,.31)
  flick(412,6.1,-.61,.4,.54,.35)
  flick(420,2.55,-1.17,.52,.87,.71,1 if k else .41)
  for hit,who in ((432,1),(445,0),(469,1)):
   q=1 if k==who else .29
   flick(hit-3,2.5,-.57,-.39,.43,.22,q)
   flick(hit,1.85,1.12,-.73,1.2,.06,q)
   flick(hit+3,2.7,-1.16,1.07,.83,1.15,q)
   flick(hit+9,4,.77,.05,.56,.42,q)
  flick(487,6.2,-.63,.26,.59,.28)
  flick(497,3.6,1 if k else -.96,.75,1.06,.93)
  flick(502,1.9,-.48,-.69,.48,.11)
 elif n<648:
  flick(512,5,-.55,.33,.59,.29)
  flick(528,2.4,.87,-.86,1,.06)
  flick(532,3.3,-.93,.88,.78,.91)
  for hit,who in ((548,1),(568,0)):
   if k==who:
    flick(hit-3,2.42,.59,-.75,.78,.17)
    flick(hit+.5,2.86,-1.29,.81,.99,1.19)
    flick(hit+5.1,2.9,.87,-.16,.67,.55)
   else:
    flick(hit-7,3.5,-.54,.36,.42,.51)
    flick(hit,4.6,.32,-.71,.73,.31)
  # Local forces keep pointing away from the contested leaf during the turn.
  q=S(572,581,n)*S(609,599,n)
  apex=pulse(n,581,2.72)+pulse(n,594.2,3.04)
  t=(n-581)*tau/13.45+.86*k
  x-=q*(.65+.26*cos(t)+.35*apex)
  y+=q*(.36+.53*sin(t)+.61*apex)
  p+=q*(.72+.43*apex)
  g+=q*(.67+.48*apex)
  flick(605,2.25,.81,-.74,.83,.22)
  b=S(606,618,n)*S(627,625,n)*(1-.14*S(618,624,n))
  x+=.17*b;y-=.37*b;p+=.92*b
  flick(628.7,2.9,1.27,.87,1.08,1.23)
  flick(634,3.18,-1.08,.17,.87,.89)
  flick(641,5.32,.86,.92,.81,.94)
 elif n<668:
  flick(649+1.6*k,3.9,.8,.7,.61,.78)
  for hit,f in ((655+1.6*k,1),(664+1.6*k,.69)):
   flick(hit,1.52,.5,-.99,1,-.3,f)
   flick(hit+3,2.15,-.9,.91,.92,1.1,f)
 else:
  flick(772,5.7,-.49,.3,.6,.27)
  flick(785,4.1,.62,-.39,.71,.13)
  flick(795+k*4,3.84,-.94,.47,1,.62)
  flick(801,1.81,.83,-.66,1.01,.12)
  flick(807,4.23,-1.09,.92,.81,1.17)
 return x,y,min(1.19,p),min(1.2,g),b

def winds(n,k,x,y,p):
 # Each tuft follows a different cubic. The support of every stroke is buried
 # in the dark crown, so the tips can whip about without exposing a joint.
 hair=''
 for i in range(13):
  f=i/12
  bx=-97+161*f
  by=-68-37*sin(pi*f)
  q=.63+.33*sin(i*7.98)
  dx=q*(221*x-85*p)-33*p
  dy=q*(-142*p+61*y)+(f-.5)*62*p
  tx=bx+dx;ty=by+dy
  lag=p*(24*sin(.24*n+i*.73)+19*(f-.45))
  w=28-11*q
  u=bx+dx*.37;v=by+dy*.48+lag
  z=bx+dx*.82;h=by+dy*.75-lag
  hair+=P(f'M{bx-w} {by}C{u-w} {v} {z-w} {h} {tx} {ty}Q{z} {h+2} {u} {v}L{tx+17} {ty+18}Q{u+w} {v+w} {bx+w} {by+11}Z',a.HAIR,N,2.7)
  hair+=L(f'M{bx} {by}C{u} {v} {z-11} {h+11} {tx-3} {ty+6}',2.5,a.HL)
  hair+=blade(u,v,tx+11,ty-14,3.9,N)
  if not k and i%2==1:
   curl=O(0,1,17,a.HAIR,13,N,3.4)+L('M-13 -5Q-4 -18 10 -4Q14 4 2 8',2.7,a.HL)
   hair+=G(curl,tx+(bx-tx)*.13,ty+(by-ty)*.14,1+p,.95,degrees(atan2(dy,dx)))
 return hair

def lips(n,k,drift,stretch,pressure):
 # Lower teeth and the tongue travel with the jaw, not the upper incisors.
 h=stretch
 w=1+.35*pressure
 tx=drift
 m=P(f'M-64 14Q-61 -22 -27 -18L2 -22Q53 -27 60 8L{tx+41} {h+12}Q{tx+15} {h+35} {tx-42} {h+19}Z',a.GUM,N,4.2)
 m+=P(f'M-56 11Q-51 -8 -34 -7Q27 -17 53 4L{tx+37} {h+8}Q{tx+13} {h+22} {tx-36} {h+14}Z',N,N,1.5)
 if h>30:
  m+=G(P('M-37 7Q-38 -16 -7 -13Q26 -27 36 4Q23 22 -31 16Z','#f66273',N,2.4)+L('M-7 -13L4 -6M-29 2L-16 -7',2.4,'#a7354b'),tx,h-12,1,1,-.14*tx)
  if h>50:
   for s in (-1,1):
    m+=P(f'M{47*s} 5L{tx+34*s} {h-2}Q{(tx+86*s)*.5} {h*.52} {48*s} 16Z','#ff8797')
  if h>75:
   m+=P(f'M-24 6L-21 6Q{tx*.37-23} {h*.61} {tx-8} {h-3}Q{tx*.42-31} {h*.64} -24 6Z','#fff4da')
   m+=L(f'M31 9Q{tx*.18+37} {h*.37} {tx-1} {h+3}',1.8,H)
 for bottom in (0,1):
  row=''
  for j in range(8):
   xx=[-49,-39,-27,-15,1,15,28,38,46]
   x=xx[j];wd=xx[j+1]-x
   y=-7+.0029*x*x-.1*x+sin(j*4.3)*1.5
   lift=2.5*sin(j*1.8+.31*n)
   row+=P(f'M{x} {y}l{wd} -1L{x+wd+2} {y+13+lift}Q{x+wd-3} {y+18+lift} {x+2} {y+16+lift}Z',H if j!=5 or k or bottom else a.GOLD,N,1.6)
  m+=G(row,tx if bottom else 0,h+9 if bottom else 0,.86 if bottom else 1,-.77 if bottom else 1,-.09*tx if bottom else 1)
 m+=L('M-67 14Q-68 -10 -44 -20M41 -19L58 -14L65 -3M-48 6L-51 17',1.8,N)
 return G(m,0,0,w*.95,1)


def draw(n,k,mood,gaze):
 x,y,p,g,b=cues(n,k)
 x1,y1,p1,_,_=cues(max(n-1.7,168),k)
 r=Random(368+k)
 hx=.64*x1+.36*x
 hy=.61*y1+.39*y
 hp=.59*p1+.41*p
 dr=83*x+29*x1
 h=(18+max(0,g)*91+max(0,y)*26+13*(mood=='shock')+27*(mood=='yell'))*(1-b)+14*b
 h=max(13,h*(1-.59*max(0,-y)))
 w=85*b+34*max(-y,0)
 left=-100+min(dr,0)*.47-w
 right=94+max(dr,0)*.39+w
 chinX=10+.92*dr
 chinY=134+h+18*b
 ex=-102+min(dr,0)*.17-.14*w
 art=winds(n,k,hx,hy,hp)
 crown=a.plume(n) if k else a.perm()
 art+=G(crown,13*hx,5*hy,1.01+.18*hp,.96+.12*hp,hx*16)
 # ear and earlobe
 art+=G(ear(r,1),ex,6,1.27+.58*hp,1.14,15*hx)
 l=left;rgt=right
 if k:
  path=f'M-91 -78Q-25 -122 78 -89L93 -26C{rgt+14} -6 {rgt+28} 56 {rgt+6} 75L{chinX+59+23*b} {chinY-31}L{chinX+19} {chinY}L{chinX-28} {chinY-6}L{chinX-64-19*b} {chinY-30}L{l-9} 73C{l-29} 43 {l-9} 9 -95 -25Z'
 else:
  path=f'M-108 -59Q-19 -141 86 -74L101 -12C{rgt+25} -3 {rgt+46} 55 {rgt+12} 81Q{chinX+59+27*b} {chinY-29} {chinX+56+18*b} {chinY-18}Q{chinX-5} {chinY+19} {chinX-61-16*b} {chinY-16}L{l-9} 80C{l-38} 56 {l-19} -3 -108 -59Z'
 art+=P(path,A,N,4.4)
 art+=P(f'M-100 -26Q{l+23} 62 {l+46} 59L{l+32} 69L{chinX-33} {chinY-30}L{chinX+11} {chinY-4}L{chinX-53-18*b} {chinY-19}L{l+3} 73Q{l-8} 36 -100 -26Z',B)
 art+=P(path,'none',N,4.4)
 art+=L(f'M{chinX-38} {chinY-18}Q{chinX-9} {chinY+1} {chinX+37} {chinY-12}',2.1,N)
 for d,x0 in ((-1,l),(1,rgt)):
  c=x0-d*(19+.18*w)
  art+=O(c,49,21+.13*w,B,14+.17*w)
  art+=G(hatch(r,-21,-6,17,-11,4,13,11,1.42,C)+L('M-16 7L-6 2M-8 11L7 6',1.8,N),c,49,d*(1+.007*w),1+.009*w)
  art+=G(hatch(r,8,-35,55,-44,-2,19,10,1.8,'#882039'),0,0,d,1)
  art+=G(hatch(r,49,79,59,90,18,-5,9,1.18)+L('M45 66L55 83L61 103M28 118L39 111',1.6,N),8+dr*.21,0,d*(1+.005*w),1+h*.002,dr*-.15)
 art+=O(l+21,56,2.37,N)
 art+=P('M-69 -55L-22 -45L3 -23L2 0L-31 -11Z M64 -49L8 -17L12 -3L43 -18Z',C)
 art+=L('M-30 -60L-10 -43L-3 -30L1 -52M18 -57L5 -36M-81 -42L-60 -34M-68 -57L-57 -53',2.1)
 art+=L('M-24 -58Q-6 -53 25 -60M-19 -65L18 -69',1.64,N)
 if k:art+=a.band()+O(ex-13,47,8,a.JADE,8,N,2)+O(ex-14,44,3,H)
 else:
  art+=a.fringe()
  for xx,yy,z in [(ex-18,48,1.14),(rgt-7,55,.77)]:
   hoop=O(0,21,12,'none',23,N,10)+O(0,21,12,'none',23,a.AMBER,5.7)+L('M-11 13Q-16 31 0 44',3,'#ffffbb')+O(0,0,5.5,a.GOLD,6,N,2)
   art+=G(hoop,xx,yy,z,z,13*sin(n*.59+xx)-69*hx)
 for d in (1,-1):
  amp=p*(1+d*(.18*x+.16*cos(.19*n)))
  sx=1+.58*amp;sy=1+.52*amp-.27*max(0,-y)
  dx=24*x+d*amp*8
  dy=-21*amp-5*d*x
  art+=G(a.eye(n,k,'shock' if mood=='shock' and b<.3 else 'fury',d,gaze),dx,dy,sx,sy,-d*amp*7)
 if b>.34:
  art+=G(L('M-34 -8L-12 -5L-5 -28M3 -24L6 -2L29 -6M30 0L9 5L16 23M8 22L-2 8L-19 14',5,'#e11f33'),l+7,-45,b,b,19)
 mouthY=69+3*p+3*b
 art+=G(lips(n,k,dr*.84,h,b),10+.13*dr,mouthY,1,1)
 art+=G(P('M-5 -16L15 8L22 15L11 24L-4 24L-16 16L-17 8Z',B)+L('M-7 -17L0 0L16 11L23 12L13 19M-17 6Q-28 16 -8 22',2.5,N)+P('M-13 17Q-17 7 -3 13L4 20L-4 17L-8 18Z')+O(13,17,2.8,N,1.5)+hatch(r,-18,-2,-14,7,11,7,6,.97),9+15*x,20,1.12 if k else 1,1.29 if k else 1,-11*x)
 if p>.23:
  art+=G(drop(n),l-11-18*p,12+.6*dr,.76,1.42*p,-42+hx*33)
 return art
