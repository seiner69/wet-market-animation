"""Resample ink paths in local coordinates before projecting the moving spine.
A surface is a callable (x, y) -> (x', y') on an array of contour vertices.
The pen remains a fixed width while the cloth under it is stretched.
"""
from fontTools.pens.basePen import BasePen
from fontTools.svgLib.path import parse_path
from fontTools.misc.transform import Transform
from math import hypot,ceil,cos,sin,pi,radians
from functools import lru_cache
import numpy as np
import xml.etree.ElementTree as ET
import re
from quill import P
class Flat(BasePen):
 def __init__(self):
  super().__init__(None);self.t=Transform();self.points=[];self.kinds=[];self.edges=[]
 def point(self,p,c='L'):
  self.points.append(p);self.kinds.append(c);self.prev=p
 def _moveTo(self,p):
  self.first=self.t.transformPoint(p)
  self.point(self.first,'M')
 def line(self,q):
  x,y=self.prev
  dx=q[0]-x;dy=q[1]-y
  n=max(1,min(84,ceil(hypot(dx,dy)/11.5)))
  for i in range(1,n):self.point((x+dx*i/n,y+dy*i/n))
  self.point(q)
 def _lineTo(self,p):self.line(self.t.transformPoint(p))
 def _closePath(self):
  if self.first!=self.prev:self.line(self.first)
  self.kinds[-1]+='Z'
 def _qCurveToOne(self,p,q):
  x,y=self.prev
  a,b=self.t.transformPoint(p);c,d=self.t.transformPoint(q)
  n=min(40,max(3,ceil((hypot(a-x,b-y)+hypot(c-a,d-b))/8.4)))
  for i in range(1,n+1):
   u=i/n;v=1-u
   self.point((x*v*v+2*a*u*v+c*u*u,y*v*v+2*b*u*v+d*u*u))
 def _curveToOne(self,p,q,r):
  x,y=self.prev
  a,b=self.t.transformPoint(p);c,d=self.t.transformPoint(q);e,f=self.t.transformPoint(r)
  n=min(48,max(4,ceil((hypot(a-x,b-y)+hypot(c-a,d-b)+hypot(e-c,f-d))/8.2)))
  for i in range(1,n+1):
   u=i/n;v=1-u
   self.point((x*v*v*v+3*a*u*v*v+3*c*u*u*v+e*u*u*u,y*v*v*v+3*b*u*v*v+3*d*u*u*v+f*u*u*u))
 def walk(self,obj,t):
  tag=obj.tag;g=obj.attrib
  if 'transform' in g:
   for op,s in re.findall(r'(\w+)\(([^)]*)\)',g['transform']):
    v=[float(c) for c in s.replace(',',' ').split()]
    if op=='translate':t=t.translate(*v)
    elif op=='rotate':t=t.rotate(radians(v[0]))
    elif op=='scale':t=t.scale(*v)
    elif op=='skewX':t=t.skew(radians(v[0]),0)
    elif op=='skewY':t=t.skew(0,radians(v[0]))
    elif op=='matrix':t=t.transform(Transform(*v))
    else:raise ValueError(op)
  if tag=='g':
   for sub in obj:self.walk(sub,t)
   return
  self.t=t;start=len(self.points)
  if tag=='path':parse_path(g['d'],self)
  elif tag=='ellipse':
   x,y,a,b=[float(g[k]) for k in ('cx','cy','rx','ry')]
   n=max(14,min(64,int(.74*max(a,b))))
   for i in range(n):
    r=2*pi*i/n;self.point(t.transformPoint((x+a*cos(r),y+b*sin(r))),'L' if i else 'M')
   self.kinds[-1]+='Z'
  else:raise ValueError(tag)
  if len(self.points)>start:
   det=abs(t.xx*t.yy-t.yx*t.xy)
   self.edges.append((start,len(self.points),g.get('fill','none'),g.get('stroke','none'),float(g.get('stroke-width',1))*det**.5))

@lru_cache(20)
def prep(svg):
 pen=Flat()
 pen.walk(ET.fromstring('<g>'+svg+'</g>'),Transform())
 return np.array(pen.points).T,[(k[0],k[1:]) for k in pen.kinds],pen.edges

def stroke(svg,fn,weight=1):
 (x,y),verbs,edges=prep(svg)
 X,Y=fn(x,y)
 s=['%s%.1f,%.1f%s'%(k,u,v,c) for (k,c),u,v in zip(verbs,X,Y)]
 return ''.join(P(''.join(s[a:b]),f,c,w*weight) for a,b,f,c,w in edges)
