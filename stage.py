from focus import *
def zoom(a,x=960,y=540,z=1,r=0,X=960,Y=540):return G(G(a,-x,-y),X,Y,z,z,r)
def unique(a,pref):return a.replace('id="','id="'+pref).replace('url(#','url(#'+pref)
def line(x,y,X,Y,w=1,c=I):return L(f'M{x} {y}L{X} {Y}',w,c)
def stagger(n,start,s=1):return s*(1+.212*jig(n-start))*S(start-4,start,n)
def question(n,first,last,words,x,y,size,ang=0,d=1):
 if first-2>n or n>=last:return ''
 return bubble(words,x,y,size,min(1.07,pop(n,first+1,last)),ang,d)
def torso():
 a=P('M-211 370L-174 169Q-164 140 -149 129L-67 85H62L153 125Q188 159 195 223L205 345Z','#ffbd15',I,6)
 a+=P('M-141 155L-112 179L-135 305L-123 280L-145 352H103L134 188L185 226L192 331H-185L-145 161M-123 111L-35 162L29 264L29 190L129 128L26 103Z','#cb5211')
 a+=P('M-88 76L-8 142L77 67L117 108L55 150L37 135L4 189L-61 130L-84 144L-107 112Z','#dc650f',I,4)
 a+=P('M-91 95L-12 171L-30 129L-66 83Z M0 176L90 100L24 134Z','#ffeb5d')
 a+=L('M-37 125L9 190L57 122M9 190L13 403',5,I)
 for d in [1,-1]:
  a+=G(P('M84 111L163 127L189 156L218 273L188 265L159 152L76 132Z',I)+L('M90 120L163 139L174 154L193 203',3,wh)+hatch(Random(61),125,153,151,189,-1,28,14,1.3),0,0,d,1)
 return a+G(P('M-26 -10L23 -10L-19 19Z',wh,I,3)+L('M-15 -3H3L-13 7Z',2),84,192,.9,1,-6)
def medal(count,scale=1,rot=0,c=yl):
 a=rect(-181,-59,362,125,I,16,I,7)+rect(-181,-68,358,125,'#981e27',13,I,8)+rect(-169,-57,335,101,'none',7,c,4)
 a+=text('第',-123,-4,59,wh)+text('问',123,-4,59,wh)+text(f'{count:02d}',0,-6,80 if count<100 else 74,c,2,heavy=.033)
 return G(a,0,0,scale,scale,rot)
def impact(n,t,s=1):return exp(-abs(n-t)*.26)*s
def skyline(x,y,w,h,col):return rect(x,y,w,h,col,3,I,4)
def doorleaf(deep=False):
 a=rect(-453,-714,906,1429,'#6d2330' if not deep else '#283649',3,I,22)+rect(-422,-672,844,1363,'#98402b' if not deep else '#365568',0,I,7)
 for i in range(2):
  a+=rect(-384,i*671-625,767,612,'#823128' if not deep else '#27394c',2,'#f29d67' if not deep else '#6c9d98',7)
  a+=rect(-351,i*671-596,701,554,'none',2,I,11)
 r=Random(77)
 for j in range(164):
  x,y=r.uniform(-392,392),r.uniform(-637,457)
  a+=blade(x,y,x+r.uniform(-7,7),y+r.uniform(66,261),r.uniform(1,5),'#591e1d' if not deep else '#253244',.23,1)
 a+=G(rect(-174,-174,348,348,'#ed1c32',6,I,5)+rect(-161,-161,322,322,'none',0,yl,5),0,-209,1,1,45)
 a+=text('福',0,-222,246,yl,1,I,5,heavy=.039)
 a+=rect(263,-48,87,303,'#af8a65',23,I,10)+rect(279,-25,55,257,'#fcd990',18,I,4)+O(305,179,19,I)+L('M305 177v31',14,I)
 a+=rect(174,68,163,48,'#ffd988',19,I,7)+L('M191 80H306',6,W)
 return a
