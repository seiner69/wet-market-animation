"""Hand-drawn block lettering. 100-unit skeleton, shaped into expressive cuts.
Every glyph is an original pressure drawing. A stable seed prevents type jitter.
"""
from math import hypot,sin,cos,radians
from random import Random
from functools import lru_cache
from shapely import Polygon,unary_union
from shapely.geometry.polygon import orient
from pens_base import marks as base
from pens_a import marks as first
from pens_b import marks as second
from pens_c import marks as third
from pens_d import marks as fourth

marks=base|first|second|third|fourth
letters=set(marks)
ink='#000000'
paper='#ffffff'
def handles(s,numerals=False):
 return bool(s) and all(c in letters or c==' ' for c in s) and (numerals or not s.replace(' ','').isnumeric())

def path(points):
 return 'M'+' '.join(f'{x:.1f},{y:.1f}' for x,y in points)+'Z'

def subpaths(geom):
 if geom.geom_type!='Polygon':
  return ''.join(subpaths(g) for g in geom.geoms if not g.is_empty)
 g=orient(geom)
 return path(list(g.exterior.coords)[:-1])+''.join(path(list(h.coords)[:-1]) for h in g.interiors if h.area or h.length>4)

def block(x,y,r):
 return Polygon([(x+r*cos(radians(i*45+24)),y+r*sin(radians(i*45+24))) for i in range(8)])

def width(c):
 if c.isdigit():return .62
 return {' ':.29,'！':.53,'，':.43,'。':.49,'…':.795,'？':.86}.get(c,1.)
@lru_cache(None)
def letter(c):
 # Give the separate dots enough negative space to survive a heavy outline.
 if c=='！':
  return ('M-8 -50L24 -53L7 6L-15 1L-9 -17L-15 -4Z M-20 28L5 24L2 47L-23 51Z','',.92,1,0,0)
 if c=='？':
  return ('M-47 -17L-37 -41L-16 -52L19 -54L39 -42L44 -17L32 -2L5 2L1 7L-23 7L-15 -9L12 -21L14 -31L-2 -34L-15 -28L-18 -15L-32 -14L-26 -19Z M-26 29L-1 26L-4 47L-31 51Z','',.89,.98,0,0)
 r=Random(ord(c)*103+41)
 pieces=[];glints=[]
 strokes=marks[c]
 for j,line in enumerate(strokes):
  w=line[0]
  knots=list(zip(line[1::2],line[2::2]))
  for i,((x,y),(X,Y)) in enumerate(zip(knots,knots[1:])):
   dx=X-x;dy=Y-y
   dist=hypot(dx,dy)
   if dist<.1:continue
   a,b=dx/dist,dy/dist
   # Slight swell through the turns, bigger outside tips. Keep small counters open.
   thick=w*(.969 if len(strokes)>9 else 1.17 if len(strokes)<=5 else 1.055)
   if dy>abs(dx):thick*=1.042
   def loc(u,v):return (x+a*u-thick*b*v,y+b*u+thick*a*v)
   enter=i==0;finish=i==len(knots)-2
   lo,hi=r.uniform(.38,.49),r.uniform(.43,.56)
   start=thick*(-.46 if enter else -.18)
   end=dist+thick*(.35 if finish else .18)
   taper=.07 if dist>55 else .035
   # The trailing edge of a long bar splits in two. Short bars get a chisel cut.
   q=[loc(start+.22*thick,-lo),loc(.19*dist,-.5),loc(.69*dist,-.48+taper)]
   if finish and dist>=37:
    q+=[loc(end+thick*.41,-.63),loc(end-.061*dist,-.04),
        loc(end-.12*dist,.106),loc(end+.04*thick,.118),loc(end-.17*thick,.538)]
   elif finish:q+=[loc(end+.18*thick,-hi),loc(end-.16*thick,hi)]
   else:q+=[loc(end,-hi),loc(end,hi)]
   q+=[loc(dist*.61,.472),loc(dist*.23,.495),loc(start-.065*thick,lo+.085)]
   g=Polygon(q)
   pieces.append(g if g.is_valid else g.buffer(0))
   if not finish:pieces.append(block(X,Y,thick*.5))
   if dist>57 and enter:
    pieces.append(Polygon([loc(-.46*thick,-.58),loc(.57*dist,-.281),loc(.22*dist,-.38),loc(.04*thick,-.156)]))
   if dist>34 and (j==0 or (i==0 and r.random()<.59)):
    endh=min(.6*dist,27.)
    glints.append(path([loc(.44,-.31),loc(endh,-.284),loc(endh*.38,-.188),loc(.5,-.066)]))
    if dist>51:glints.append(path([loc(endh+1,-.29),loc(endh+6,-.29),loc(endh+1,-.16)]))
 g=unary_union(pieces).simplify(.27,preserve_topology=True)
 l,t,h,b=g.bounds
 w=width(c)
 ax=(w*91.3)/(h-l)
 ay=93.5/(b-t)
 ox=-(l+h)*.5;oy=-(t+b)*.5
 if c in '，。…一':
  ay=.907
  oy=-50
 if c=='…':ax*=.95
 return subpaths(g),''.join(glints),ax,ay,ox,oy

def cells(s,size,gap,attitude):
 dims=[width(c) for c in s]
 advance=sum(dims)*size+(len(s)-1)*gap
 X=-advance/2
 p=[]
 for i,(c,w) in enumerate(zip(s,dims)):
  if c!=' ':
   form,high,ax,ay,ox,oy=letter(c)
   r=Random(ord(c)*53+i)
   sx=1.+attitude*r.uniform(-.026,.029)
   sy=1.+attitude*r.uniform(-.068,.089)
   theta=attitude*r.uniform(-5,5)
   dy=attitude*r.uniform(-.037,.034)*size
   if c in '？！':sy*=1+.061*attitude;theta+=4*attitude
   if c in '第问0123456789':theta*=.21;dy*=.35
   p.append((f'translate({X+size*w*.5:.2f},{dy:.2f}) rotate({theta:.2f}) skewX({-2-attitude*4:.2f}) scale({ax*size*sx*.01:.4f},{ay*size*sy*.01:.4f}) translate({ox:.2f},{oy:.2f})',form,high,min(ax,ay)))
  X+=w*size+gap
 return p

def layer(items,size,c,thickness=0,dx=0,dy=0):
 # Single silhouettes rather than an edge around each pen segment.
 lines=[f'<g fill="{c}" stroke="{c}" stroke-linecap="round" stroke-linejoin="round" transform="translate({dx:.2f},{dy:.2f})">']
 for pose,form,hi,scale in items:
  lines.append(f'<path transform="{pose}" d="{form}" stroke-width="{thickness*100/(size*scale):.2f}"/>')
 lines.append('</g>')
 return ''.join(lines)

def group(a,x=0,y=0):
 return f'<g transform="translate({x:.2f},{y:.2f})">'+a+'</g>'

@lru_cache(500)
def typeset(s,x,y,size,col,style=0,outline=None,stroke=0,space=0,heavy=.008):
 attitude=(.88 if style==1 else .49) if size>=67 else .22
 if style==2:attitude=.25
 if s=='让人笑话':attitude=.29
 items=cells(s,size,space+.025*size,attitude)
 rim=.16 if size>80 else .17
 if s in ('让人笑话','全 家 一 致 认 定'):rim=.116
 if size<48:rim=.103
 return group(bw(items,size,rim,.036 if size>64 else .012),x,y)

def bw(items,size,rim,drop):
 # Reinforce the lower-right edge with the same solid black as the keyline.
 return (layer(items,size,ink,size*rim,size*.46*drop,size*drop)
         +layer(items,size,ink,size*rim)
         +layer(items,size,paper,0))

@lru_cache(150)
def sound(s,size,col,angle=1,display=False):
 items=cells(s,size,.045*size,angle)
 return bw(items,size,.172 if display else .167,.069 if display else .058)
