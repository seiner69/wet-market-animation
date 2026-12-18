"""Early gags. Different timing for heel plant, compression and free flight."""
from stage import *
import aunt as A
import numpy as np
from bendink import stroke
def peak(t,c,w):return exp(-((t-c)/w)**2)
def flying(n,k,mode,mood):
 # Keep the original cadence in the feet and the true frame number for the face.
 u=n-4*k if n<240 else n
 actor=A.body(u,k,mode,mood)
 if u!=n:actor=actor.replace(A.face(u,k,mood),A.face(n,k,mood))
 co='#0bccbc' if k else '#ec142f'
 dark='#132d41' if k else '#6b0c32'
 r=Random(2023+11*k+n//2)
 punch=peak(n,216.25,1.92)
 lift=peak(n,223+3*k,3.82)
 lurch=peak(n,191,4.7)+peak(n,201,3.3)
 # In free flight, the hem and soles rotate behind the ribcage.
 hair=peak(n,248,4.6)+peak(n,311,4.3)+.45*peak(n,319,3)
 air=hair+.81*lift*k
 fly=peak(n,213,4.1)+.67*lift+.53*peak(n,281,6.1)
 spring=peak(n,301,1.95)-.65*peak(n,305,2.19)
 run=S(165,177,n)*S(222,208,n)
 load=.76*punch+.49*fly+.31*lurch+.46*run+.78*air+.61*abs(spring)
 def pose(x,y):
  # Hold the soles at the local benchmark during contact.
  pressure=np.clip((y-55)/266,0,1);free=1-pressure**2*(3-2*pressure)
  belly=np.exp(-((y+116)/92)**2)
  weight=np.exp(-((y+213)/174)**2)
  ls=1+free*(.64*fly-.46*punch+.31*lurch-.21*spring+.13*run*np.sin(y*.024+.42*n))
  X=x*ls+free*(belly*(107*punch-56*fly+48*run*sin(n*.53))+weight*(76*spring-57*punch))
  Y=y+free*((y-40)*(-.18*fly+.24*punch-.37*spring-.13*lurch)+26*run*np.sin(x*.017+n*.61)+9*load*np.sin(.056*x+.029*y-.73*n))
  if mode!='ready':
   X+=fly*np.minimum(0.,x-3)*.43
   Y+=.17*(fly+lurch)*np.minimum(0.,x)*np.sin(.023*x+.32*n)
  if air>.007:
   d=np.hypot(X,Y)
   m=air*((.56+.64*max(peak(n,248,1.29),peak(n,310.8,1.1))) if n>240 else .86)
   w=m*(np.clip(d/430.,.0,1.52)**1.7-.31)+.16*m*np.sin(.019*Y+.29*n)
   u,v=np.cos(w),np.sin(w)
   X,Y=u*X-v*Y,u*Y+v*X
   X=X*(1+.28*air*np.sin(.45*n+.009*Y))
  return X,Y
 tail=''
 if n<240 or n>270 and n<288:
  for j in range(26):
   x,y=r.uniform(-111,44),r.uniform(-226,-20)
   dx=r.uniform(97,376)*load
   p,q=pose(x,y);a,b=pose(x-dx*.53,y-29*cos(j*24))
   z=r.uniform(4,42)*min(1.,load)
   tail+=P(f'M{p} {q-z} Q{a} {b-2*z} {p-dx} {q+43*sin(j)} Q{a+9} {b+z} {p} {q+z}Z',[I,co,dark,I,co][j%5])
 else:
  for j in range(21):
   ang=r.uniform(0,tau)
   rad=r.uniform(217,454)*(.83+air*.17)
   length=air*r.uniform(.14,1.46)
   if length<.067:continue
   v=[(rad*cos(ang+length*i/14),rad*sin(ang+length*i/14)) for i in range(15)]
   tail+=L('M'+xy(v),r.uniform(1.8,7.7),[I,co,I,'#fff1a3'][j%4])
 return tail+stroke(actor,pose,1+.054*load)
