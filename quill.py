"""Brush pen, ear, nose and mouth cels. Local origin = eye line.
The original linework uses pressure profiles and a clipped, split nib.
Each emote is redrawn to the same landmarks in three projections.
"""
from math import sin,cos,pi,hypot
from random import Random
from functools import lru_cache

K='#07050b'
S='#ffdcd9'
C='#f2b6b4'
W='#fffefc'
T='#f38f99'
TOOTH='#fffffc'
base=[K,'#72e7cb','#ff5a12','#b10957','#2a0a1f','#cbc4fe']
shine=['#9484fa','#e3ffda','#ffeb53','#ff649d','#dc3436','#7471ba']
iris=['#c3212e','#ffad16','#2c5dff','#9d5be3','#178b91','#4569f5']
def P(d,f=K,c='none',w=1.):
    return f'<path d="{d}" fill="{f}" stroke="{c}" stroke-width="{w:g}"/>'
def L(d,w=1.,c=K):
    return f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{w:g}"/>'
def O(x,y,r,f=K,h=None,c='none',w=1.):
    return f'<ellipse cx="{x:.2f}" cy="{y:.2f}" rx="{r:.2f}" ry="{r if h is None else h:.2f}" fill="{f}" stroke="{c}" stroke-width="{w:g}"/>'
def G(a,x=0,y=0,sx=1,sy=None,rot=0):
    return f'<g transform="translate({x:.2f},{y:.2f}) rotate({rot:.2f}) scale({sx:.4f},{sx if sy is None else sy:.4f})">{a}</g>'
def xy(seq):
    return ' '.join(f'{x:.1f},{y:.1f}' for x,y in seq)
def poly(seq,f=K,c='none',w=1):
    return P('M'+xy(seq)+'Z',f,c,w)
def blade(x,y,X,Y,w,c=K,k=.15,bow=.0):
    # Fast single pen flick with its thickest point close to the root.
    dx,dy=X-x,Y-y
    r=w/max(hypot(dx,dy),.01)
    m=(x+dx*k,y+dy*k)
    return poly([(x,y),(m[0]-dy*r*(.53+bow),m[1]+dx*r*(.53+bow)),(X,Y),(m[0]+dy*r*(.47-bow),m[1]-dx*r*(.47-bow))],c)
def pen(r,*args,w=1.65,c=K,shake=.22,pressure=.84,tip=.15):
    # A polyline/Bezier pressure stroke. Pairs are knots, tuples of 4 or 6 are curves.
    a=[args[0]]
    for seg in args[1:]:
        x,y=a[-1]
        u,v=seg[-2:]
        n=min(49,3+int(hypot(u-x,v-y)/3.5))
        for j in range(1,n+1):
            t=j/n;f=1.-t
            if len(seg)==2:
                X,Y=(x*f+u*t,y*f+v*t)
            elif len(seg)==4:
                X,Y=(x*f*f+seg[0]*2*f*t+u*t*t,y*f*f+seg[1]*2*f*t+v*t*t)
            else:
                X=x*f**3+3*f*f*t*seg[0]+3*t*t*f*seg[2]+u*t**3
                Y=y*f**3+3*f*f*t*seg[1]+3*t*t*f*seg[3]+v*t**3
            a.append((X+r.uniform(-shake,shake),Y+r.uniform(-shake,shake)))
    left=[];right=[]
    for j,(x,y) in enumerate(a):
        q=j/(len(a)-1)
        bx,by=a[max(0,j-1)];fx,fy=a[min(j+1,len(a)-1)]
        u,v=fx-bx,fy-by
        n=max(hypot(u,v),.1)
        width=w*(tip+pressure*(sin(q*pi)**.65))*(.64+.78*r.random())*.5
        left.append((x-v*width/n,y+u*width/n));right.append((x+v*width/n,y-u*width/n))
    return poly(left+right[::-1],c)
def hatch(r,x,y,x1,y1,dx,dy,n=6,w=.87,c=K,rough=.69):
    out=''
    for i in range(n):
        f=(i+.35*r.random())/n
        X=x+(x1-x)*f;Y=y+(y1-y)*f
        d=1.-rough*r.random()+rough*.25
        out+=blade(X,Y,X+d*dx+r.uniform(-.81,.81),Y+d*dy+r.uniform(-.8,.8),w*(.60+r.random()*.81),c,.27,.28)
    return out
def ear(r,j):
    s=P('M0 -4 C-11 -33 -28 -29 -29 -12 Q-32 1 -23 15 L-20 31 Q-19 40 -12 42 Q-1 44 4 25Z',S,K,2.1)
    s+=P('M-23 -14 Q-21 -29 -9 -11 L-5 8 L-12 24 Q-15 15 -22 -2 Q-25 -7 -23 -14Z',C)
    s+=pen(r,(-25,3),(-30,-33,-10,-23,-5,-5),(-1,2,-4,11),w=2.8)
    s+=pen(r,(-21,-14),(-11,-22,-11,-3),(-5,-3,-7,2),(-11,7),(-10,15),w=2.3)
    s+=P('M-17 -8 Q-18 -17 -21 -13 L-21 -9 Q-16 -11 -18 -1 L-16 7 L-14 4 Q-7 0 -14 -4 L-16 -4Z')
    s+=pen(r,(-18,-1),(-20,3,-15,11),(-17,21,-9,23),w=1.42)
    s+=hatch(r,-22,8,-19,19,6,3,5)
    s+=hatch(r,-27,-12,-20,-19,3,6,5)
    s+=pen(r,(-22,28),(-19,44,-7,42),(4,39),w=1.4)
    if j==1:s+=O(-12,32,3,K)+O(-13,31,1.2,W)
    return s

def teeth(r,kind,bottom=False):
    # Two rows of enamel. Gaps and overlap vary at the corners.
    s=''
    if not bottom:
        s+=P('M-47 5 C-37 -2 -23 -12 -5 -10 Q29 -14 42 -2 L46 5 Q18 2 -2 6 Q-38 2 -47 11Z','#e2757a',K,1.1)
    xs=[-45,-38,-29,-17,-2,14,27,37,44] if not bottom else [-43,-36,-27,-15,-3,11,23,35,41]
    for i in [0,7,1,6,2,5,3,4]:
        x1=xs[i];x2=xs[i+1]
        y=-8+(.00455*x1*x1)+r.uniform(-.6,.8)
        d=7+.0026*x2*x2+r.uniform(-.8,1.4)
        if i in (2,5):d+=1.7
        if i in (0,7):d+=2.6
        h=2 if i<3 else -2 if i>4 else 0
        slope=(x2+x1)*.042
        s+=P(f'M{x1} {y} Q{x1+4} {y-2} {x2} {y+slope} Q{x2+2+h} {d} {x2+h} {d} Q{x1+4} {d+2} {x1+h} {d-.4} Q{x1-1} {y+3} {x1} {y}Z',TOOTH,K,1.36)
        if i<2 or i>5:
            s+=blade(x1+1,y+2,x1+h+2,d-3,1.1,'#b7a7b3')
    return s
def mouth(r,pose,who,phase):
    wave=sin(phase*2*pi)
    if pose in ('idle','blink'):
        s=pen(r,(-23,64),(-9,58,-3,59),(8,58,22,63),w=2.45)
        s+=pen(r,(-8,71),(2,69,8,73),w=1.42)
        s+=hatch(r,-7,72,8,73,-2,3,4,.73)
        if who in (2,3,5):
            s+=P('M-14 60 Q-13 54 -6 53 Q10 50 14 54 L17 63 L12 61 L-11 62Z',W,K,1.65)
        return s
    if pose=='mad' or pose=='smirk':
        u=(1.0 if pose=='mad' else .7)
        s=pen(r,(-58,43),(-54,44),(-37,67,-18,68),(-6,73,7,73),(32,74,52,50),(56,42),(61,40),w=2.18)
        s+=pen(r,(-47,58),(-29,70,-14,70),(-3,75,14,73),(35,70,46,56),w=1.08)
        s+=pen(r,(-40,65),(-23,79,-7,78),(17,85,29,70),w=1.27)
        s+=pen(r,(-16,85),(-5,83,6,86),w=1.56)
        if pose=='mad':
            s+=pen(r,(-42,61),(-35,66,-25,66),(-11,74,-7,73),w=1.01)
            s+=pen(r,(12,72),(21,72,24,69),(29,70,39,62),w=1.09)
            s+=pen(r,(-53,50),(-51,58,-42,61),w=.97)
            s+=hatch(r,-26,31,-21,39,-10,-6,4,.89)
        s+=pen(r,(-59,41),(-57,38,-56,38),(-61,41,-54,47),w=1.26)
        s+=pen(r,(57,35),(61,37,58,43),(53,45),w=1.22)
        s+=hatch(r,-57,48,-46,57,-3,5,5,.9)
        s+=hatch(r,52,43,56,52,4,-2,4,.77)
        if pose=='smirk':
            s+=P('M-48 55 Q-12 71 24 60 Q45 56 55 47 C37 78 0 86 -30 69Z',W,K,1.56)
            s+=pen(r,(12,68),(37,68,49,55),w=1.21)
            s+=blade(33,58,38,66,1.4)
        return G(s,1.,6.*(1-u)+wave, .92*u,1.,-4.5*(1-u))
    if pose=='alert':
        s=P('M-22 61 Q-19 54 -9 54 L5 52 Q17 53 20 60 L18 68 L9 67 Q-3 64 -23 68Z',K,K,1.35)
        s+=P('M-20 62 Q-9 52 10 55 L17 60 Q-12 57 -20 62',W)
        s+=pen(r,(-11,76),(3,72,11,76),w=1.71)
        s+=hatch(r,-5,76,7,74,-3,4,5,.88)
        return G(s,0,wave)
    clenched=pose=='grit'
    H=25+wave*3 if clenched else 50+wave*4 if pose=='shock' else 55+wave*5.
    w=.92 if who==0 else .88
    if clenched:w=.96
    if pose=='shock':w=.78
    s=P(f'M-46 7 Q-45 -8 -25 -11 L-3 -8 Q31 -15 44 -2 C55 12 49 {H-6} 42 {H+3} Q40 {H+9} 24 {H+5} Q-14 {H+1} -38 {H+9} C-50 {H+9} -53 21 -46 7Z',K,K,2.74)
    s+=pen(r,(-47,16),(-49,-6,-25,-12),(-14,-14,2,-9),(23,-12,37,-8),(50,-5,49,19),w=1.75)
    s+=pen(r,(-46,H+4),(-40,H+11,-15,H+5),(4,H+4,36,H+5),(43,H+3),w=2.18)
    if not clenched:
        s+=P(f'M-42 {H+1} Q-39 {H-22} -16 {H-21} Q-8 {H-26} 5 {H-17} Q23 {H-20} 32 {H-4} L28 {H+1}Z','#f1a2ac',K,1.21)
        s+=pen(r,(-20,H-20),(-7,H-19,6,H-9),w=1.28)
        s+=hatch(r,-24,H-15,-8,H-12,2,-4,5,.74)
        s+=P('M-44 7 Q-38 28 -33 22 L-34 11Z M41 0 Q44 22 38 21 L34 6Z',W)
        s+=P('M-34 13L-41 16 -41 18 -36 16Z M38 13L42 15 42 17 36 16Z')
    s+=G(teeth(r,pose),-.4,0.8,1.03,1.11 if clenched else 1.04,-2)
    s+=G(teeth(r,pose,True),-1,H,1.065 if clenched else .934,-1.12 if clenched else -.76,1.5)
    s+=pen(r,(-42,H+14),(-47,H+1,-51,H-4),(-54,20,-47,4),w=1.56)
    s+=pen(r,(-49,H-3),(-54,H-17,-54,H-21),w=1.42)
    s+=pen(r,(48,4),(59,23,54,H-11),(51,H+7,42,H+15),w=1.71)
    s+=pen(r,(54,8),(58,23,54,H-14),w=1.48)
    s+=pen(r,(-20,H+16),(-6,H+12,4,H+14),(13,H+15,20,H+18),w=1.84)
    s+=hatch(r,-9,H+16,5,H+16,-5,6,5,.92)
    s+=hatch(r,48,2,54,13,3,-8,5,.8)
    s+=hatch(r,-49,8,-51,20,-5,-5,6,1.02)
    if clenched:
        s+=blade(-32,7,-22,10,1.51)
        s+=pen(r,(-28,14),(2,9,24,16),w=2.25)
        s+=hatch(r,-39,30,-37,38,-8,3,4,.84)
    return G(s,0.,59. if clenched else 53. if pose=='shock' else 51.,w,1.,wave*1.3)
def nose(r,angle,pose,who):
    force=pose in ('grit','mad','yell')
    if angle==1:
        s=pen(r,(9,-6),(14,-4,15,6),(23,27),(23,32),(14,34),w=1.7)
        s+=P('M8 30 Q17 28 18 20 Q19 28 15 33 L8 32Z')
        s+=pen(r,(-7,22),(-9,25,-11,30),(-6,33),w=1.43)
        s+=P('M-6 30 Q-3 28 1 24 Q7 20 6 31 L4 33 Q3 28 -6 30Z')
        s+=hatch(r,9,24,12,29,-9,4,5,.85)
        if force:s+=hatch(r,-13,3,-2,14,10,-10,8,1.36)
    else:
        s=pen(r,(-6,-3),(-4,12,-10,24),(-9,28,-4,30),w=1.46)
        s+=pen(r,(-6,31),(-4,34,3,35),w=1.38)
        s+=P('M-13 32 Q-10 28 -5 32 L-3 35 Q-10 31 -13 32 M7 34 Q11 28 17 31 L8 35Z')
        s+=pen(r,(13,23),(18,27,16,30),w=1.27)
        s+=hatch(r,-9,18,-12,29,-6,4,6,.74)
        if force:
            s+=pen(r,(5,1),(3,14,10,22),w=1.35)
            s+=pen(r,(-8,0),(-11,18,-17,24),(-18,30,-16,34),w=1.23)
            s+=hatch(r,-8,4,-11,19,-8,6,8,.96)
            s+=hatch(r,-12,12,-17,27,-2,-9,4,.76)
            s+=P('M-13 30 Q-8 26 -4 32 L-8 31 L-14 33 M8 32 Q12 25 15 32 L13 30 L8 34Z')
    if who==0:
        for x,y,k in [(-18,24,.82),(-23,30,.93),(-22,27,.42),(17,24,.7),(21,23,.72)]:
            s+=O(x,y,k)
    if force:s+=pen(r,(0,38),(2,40,9,40),w=1.27)
    return s

I=K
def f(d,c=K):return P(d,c)
def p(s,f='none',c=I,w=2.4):return f'<path d="{s}" stroke="{c}" fill="{f}" stroke-width="{w}"/>'
def i(s,f=I):return p(s,f,'none',0)
def l(s,w=1.6,c=I):return p(s,'none',c,w)
def g(s,x=0,y=0,a=0,sx=1,sy=1):return f'<g transform="translate({x},{y}) rotate({a}) scale({sx},{sy})">{s}</g>'

from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
import os
from pathlib import Path
ink='#09071a';red='#ff3b36';gold='#ffcb38';steel='#677585';lite='#c8ddd6';mint='#61ffe3';pink='#ff3184';violet='#a299ff'
palette=[red,mint,gold,'#ff69af','#ff4834',violet]
@lru_cache(None)
def font(which):
 choices = [os.getenv("NIGHT_TITLE" if which else "NIGHT_FONT", "")]
 if which:
  choices.append(os.getenv("NIGHT_FONT", ""))
 if os.name == "nt":
  folder = Path(os.environ["SystemRoot"]) / "Fonts"
  choices.extend(folder / name for name in (("STXINGKA.TTF", "msyhbd.ttc", "simhei.ttf") if which else ("msyhbd.ttc", "simhei.ttf")))
 else:
  root = Path(Path.cwd().anchor)
  choices.extend((root / "usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc",
                  root / "System/Library/Fonts/PingFang.ttc"))
 for path in choices:
  if Path(path).is_file():
   tt=TTFont(path,fontNumber=0)
   return tt.getBestCmap(),tt.getGlyphSet(),tt['head'].unitsPerEm
 raise RuntimeError('Set NIGHT_FONT and NIGHT_TITLE to CJK fonts')
@lru_cache(None)
def glyph(ch,which):
 cmap,glyphs,unit=font(which)
 gl=glyphs[cmap.get(ord(ch),'.notdef')];pen=SVGPathPen(glyphs);gl.draw(pen)
 return pen.getCommands(),gl.width/unit,unit
def text(s,x,y,size,col=ink,style=0,outline=None,stroke=0,space=0,heavy=.008):
 import torn
 if torn.handles(s,style==2):return torn.typeset(s,x,y,size,col,style,outline,stroke,space,heavy)
 n=[glyph(ch,style) for ch in s]
 width=sum(k[1]*size+space for k in n)-space
 xx=x-width/2;cells=[]
 for d,w,u in n:
  cells.append((d,xx,u))
  xx+=w*size+space
 def layer(c,v):
  return ''.join(g(p(d,c,c,v*u/size),z,y+size*(.357 if style else .382),0,size/u,-size/u) for d,z,u in cells if d)
 return (layer(outline,stroke) if outline else '')+layer(col,size*heavy)

def rect(x,y,w,h,c,r=0,line='none',lw=1.7):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{c}" stroke="{line}" stroke-width="{lw}"/>'
def alpha(a,k):return f'<g opacity="{k:.4f}">{a}</g>'
def ref(name):return f'url(#{name})'
def cut(name,d,a):return f'<defs><clipPath id="{name}">{f(d)}</clipPath></defs><g clip-path="url(#{name})">{a}</g>'
def grad(name,axis,*stops):
    if len(axis)==3:
        typ='radialGradient'
        x,y,r=axis
        geo=f'cx="{x}" cy="{y}" r="{r}"'
    else:
        typ='linearGradient'
        x,y,X,Y=axis
        geo=f'x1="{x}" y1="{y}" x2="{X}" y2="{Y}"'
    body=f'<defs><{typ} id="{name}" gradientUnits="userSpaceOnUse" {geo}>'
    for stop in stops:
        p,c,*a=stop
        body+=f'<stop offset="{p}" stop-color="{c}" stop-opacity="{a[0] if a else 1}"/>'
    return body+f'</{typ}></defs>'
def glaze(name,axis,c,box,a=.5):
    return grad(name,axis,(0,c,a),(.47,c,a*.41),(1,c,0))+rect(*box,ref(name))
