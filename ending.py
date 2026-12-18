"""Flight, smile and theft. The bill rotates about the exact point touching the stalks."""
from produce import *
from goose import goose,birdhead
import hall,aunt,masthead
from takes import spines,wind,burst,detritus
from recoil import ricochet, crate, wingbeat, launch, feathers, sprinter
def landing(n):
 t=n-668
 a=hall.counter()+alpha(rect(0,0,1920,1080,I),.17)
 a+=glaze('ov',(971,443,780),'#fbe978',(0,0,1920,1080),.64)
 if t<24:
  a+=alpha(detritus(n,.53),S(24,7,t))
  a+=alpha(rays(n,943,513,.75,I,1.36),S(22,6,t))
 # At rest the two would-be winners peer over the counter.
 for k in range(2):
  d=1-k*2;tick=t-4*k
  x=960-d*(594-50*sin(n*.137))
  y=1047-652*S(27,41,tick)
  if 19<t<40:
   y-=exp(-.28*(tick-31)**2)*122
   rear,front=crate(k,18+.11*t)
   drop=423*(S(27,20,t)+S(31,40,t))
   a+=G(rear,1920*k,drop,d,1)
  if tick>26:
   expr='shock' if t<75 else 'yell'
   lean=kf(t,(41,0),(65,6),(75,15),(76,-23),(85,4))
   s=1.46+.28*jig(t-76)
   if n<708:a+=G(P('M-105 -39Q-124 81 -169 197H151L101 -10Z','#223548' if k else '#211a37',I,5),x,y+325*s,s*d,s,d*lean)
   b=G(aunt.jacket(k),-7,325)+aunt.face(n,k,expr,.55 if t<61 else 1-k*2)
   b+=G(leaf(k),-56,-133,.58,.62,-74+13*sin(n*.347))
   a+=G(b,x,y,s*d,s*(1+.18*S(73,77,t)),d*lean)
  if 19<t<40:a+=G(front,1920*k,drop,d,1)
 def fall():
  # Scale and green post-impact rebounds, with a common contact at f693.
  return kf(t,(0,1380),(7,996),(14,762),(17,711),(21,676),(24,670),(26,703),(28,668),(32,680))
 sy=fall();sx=960-921*S(14,0,t)
 sz=1.02+.09*jig(t-13)
 roll=-44*S(14,0,t)+12*jig(t-13)
 a+=alpha(O(961,967,471,I,46),S(4,14,t))
 pressure=exp(-.89*(t-25)**2)+.34*exp(-.6*(t-31)**2) if t>=25 else 0.
 if t>=25:sy=680+55*pressure-21*exp(-.58*(t-27)**2)
 scaleArt=scale()
 if pressure>.021:
  dip=round(106*pressure)
  scaleArt+=P(f'M-417 23Q0 {30+dip} 409 27L407 81 Q-20 {96+dip} -405 77Z','#538794',I,7)
  scaleArt+=L(f'M-383 53 Q0 {68+dip} 377 57',8,'white')
  scaleArt+=P(f'M-416 23Q0 {31+dip} 409 27 L379 10 H-388Z','#d2e9db')
 a+=G(scaleArt,sx,sy,sz,sz*(1-.17*pressure),roll)
 a+=alpha(O(966,sy,169,B,28),S(17,24,t)*S(69,62,t))
 if n>=706:a+=glaze('pay',(966,868,207),'#b5ff5d',(662,599,620,490),.9*S(713,706,n))
 x=kf(t,(0,925),(13,1138),(25,961),(30,950),(33,960))
 y=kf(t,(0,285),(5,201),(15,201),(21,365),(25,581),(28,456),(32,557),(34,551))
 v=kf(t,(0,.61),(8,1.18),(25,1.44),(28,1.27),(32,1.31))
 rot=kf(t,(0,-20),(12,196),(25,363),(27,348),(32,360))
 # Twin beak arcs close above and below the same stem, then the neck retracts.
 if n<729:
  vv=v*(1-.39*pressure)
  if t>=25:
   y=sy-vv*97.4+18*pressure-101*max(0,(t-25)*(31-t)/9)-29*max(0,(t-31)*(35-t)/4)
   rot=360+13*jig(t-25)
  elif t>=21:y=365+7.8*(t-21)**2
  a+=G(bunch(n,False),x,y,v*(1+.29*pressure),vv,rot)
 if n>=708:
  f=n-729
  z=kf(f,(-21,1.31),(-9,1.59),(-4,1.71),(0,1.65),(2,1.81),(5,1.78),(18,1.81),(24,2.15))
  grab=kf(f,(-21,2240),(-12,1461),(-6,1361),(-3,1291),(0,960),(4,984),(8,959),(16,1038),(19,823),(26,-1056))
  yy=kf(f,(-21,667),(-12,585),(-6,533),(0,550),(3,513),(7,378),(17,495),(23,481))
  ang=kf(f,(-21,-11),(-12,0),(-3,10),(0,0),(6,12),(15,-3),(25,11))
  cx=grab+175*z*cos(radians(ang))+18*z*sin(radians(ang))
  cy=yy+175*z*sin(radians(ang))-18*z*cos(radians(ang))
  neck=P('M-92 -5Q-153 40 -130 182C-74 392 -371 251 -430 439L-447 685H151Q41 516 35 337C32 197 84 128 47 14Z',F,I,6)
  neck+=P('M-95 7Q-133 101 -81 214Q-57 315 -201 344L-364 460L-359 520L53 517L61 414Q-11 309 -19 130Q-26 20 -95 7Z','#ccdbcc')
  neck+=hatch(Random(4),-118,92,-109,189,41,19,23,2.4,'#799795')
  angleB=kf(f,(0,0),(6,106),(13,120),(19,99),(26,98))
  sprig=G(bunch(n,False),175,18,-v/1.65,v/1.65,angleB) if f>=0 else ''
  art=neck+birdhead(n,kf(f,(-11,0),(-4,1.2),(0,.28),(8,.11)),exp(-.8*(f+9)**2),sprig,0)
  a+=G(art,cx,cy,-z,z,ang)
  if 0<=f<6:
   a+=alpha(spines(n,grab,yy,.47,Y),S(6,0,f))
 if 25<=t<32:
  a+=wash(n,x,sy+11,119*(t-24),51)
  a+=alpha(spines(n,x,619,.56),S(30,25,t))
 if n>=744:
  a+=alpha(rays(n,815,510,.97,I,1.04),S(742,748,n))
  a+=alpha(wind(n,1.5,-1),S(747,756,n))
 return zoom(a,961,522,1.016+.29*S(19,3,t)+.142*S(36,45,t)+.094*S(56,70,t),-9*S(15,0,t)+1.92*jig(t-25))
def robbery(n):
 t=n-756
 a=hall.street(1.57*t/24,1)
 a+=alpha(rect(0,0,1920,1080,I),.27)+rays(n,960,444,.78,I,1.39)
 gx,gy,gz,r,tx,ty=wingbeat(t)
 for k in (0,1):
  d=1-2*k;u=t-4*k;start=32+6*k
  if t>=start:
   a+=launch(n,k,tx,ty)
   continue
  x=960+d*(-513+132*sin(.18*u+k))
  z=kf(t,(0,.43),(11,.83),(27,.69),(44,.99))
  y=537+378*z
  a+=O(x,y,240*z,I,29*z)
  dip=exp(-.41*(t-start+2)**2)
  y-=z*(333-119*dip)
  runner=sprinter(n,k)
  a+=G(runner,x,y,z*d*(1+.17*dip),z*(1-.31*dip),d*(-.7-7*sin(n*.15)-16*dip))
 a+=O(gx-64,1010,gz*271,I,34)
 a+=G(goose(n,1,True),gx,gy,-gz,gz,r)
 if 44<=t<48:a+=alpha(spines(n,tx,ty,.31,Y),S(48,44,t))
 a+=feathers(t)
 a+=alpha(detritus(n,.97,1),.83)
 a+=alpha(rays(n,960,572,.8,wh,1.29),.54+.28*sin(t*.45))
 if t>=54:a+=alpha(spines(n,959,519,3,I),S(54,59,t))
 return zoom(a,960,524,1.04+S(50,60,t)*.34,3*sin(t*.18)+3.2*jig(t-45))
def card(n):
 t=n-816
 a=burst(n,'#ec2419',1012,491)
 a+=alpha(rect(0,0,1920,1080,'#eb4216'),.46)
 a+=alpha(masthead.dots(1920,1080,88),.83)
 a+=spines(n,960,493,1.71,'#ffbe15')
 for k in (0,1):
  d=1-2*k
  a+=G(fish(n),960-760*d,798+83*cos(2*k+.197*n),d*.96,.96,34*d)
  a+=G(leaf(k),960+708*d,270+35*sin(.19*n),1.83,1.76,-d*36)
 s=1.1+.29*jig(t-2)+.18*S(17,0,t)
 a+=G(masthead.title(),951,427+30*cos(.17*t),s,s,-6+4*jig(t-2))
 # The bird makes a last bid on the price itself.
 x=kf(t,(0,879),(13,987),(22,916),(27,801),(34,-540))
 y=kf(t,(0,1342),(8,832),(15,856),(23,829),(28,825),(35,957))
 z=1.15
 if 9<=t<37:
  gx=x+324+788*S(23,9,t)
  a+=G(P('M-76 -49L-97 53L-138 147L-288 365H131L56 51Z',F,I,5)+birdhead(n,.16+1.7*exp(-.3*(t-24)**2)),gx,y-55,-1.59,1.59,-7)
 if t<=34:a+=G(masthead.sticker(),x,y,z,z,-9+7*sin(.34*t))
 if 23<=t<=28:a+=alpha(spines(n,x+153,y,.47),S(28,23,t))
 return a
def pay(n):
 if n<668:return ricochet(n)
 if n<756:return landing(n)
 if n<816:return robbery(n)
 return card(n)
