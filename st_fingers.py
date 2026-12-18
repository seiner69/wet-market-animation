"""Articulated hand model. Positive z runs away from the lens.
Coordinates are camera space in world units; no bitmaps or hand cels are sampled.
"""
from math import sin,cos
import numpy as np
import shapely as shp
from shapely.geometry import Polygon, MultiPoint

INK='#110b19'
PINK='#ffdbd7'
SHADE='#e2a6a5'
DARK='#b56875'
LIGHT='#fff1de'
F=1800.
O=np.array([960.,540.])
V=np.array([0.,0.,-1.])
def unit(v):
    return v/max(np.linalg.norm(v),1.e-7)
def project(p):
    return O+F*p[...,:2]/np.maximum(p[...,2:3],.01)
def pose(wrist,forward,side,curl,spread,roll,scale):
    w=np.array(wrist,dtype=float)
    f=unit(np.array(forward,dtype=float))
    axis=np.cross(f,V)
    if np.linalg.norm(axis)<1.e-5: axis=np.array([1.,0.,0.])
    axis=unit(axis)
    view=np.cross(axis,f)
    x=side*(axis*cos(roll)+view*sin(roll))
    z=view*cos(roll)-axis*sin(roll)
    b=np.stack((x,f,z))
    c=np.clip(curl,0,1)
    a=np.clip(spread,0,1)
    # Angle of each ray, radial deviation and joint lengths vary by digit.
    # The thumb rolls in opposition while the other fingers flex in parallel.
    data=[((44,31,8),1.72-.27*a-.42*c,(49,36,31),.25+.72*c,.10+.59*c,.16+.67*c),
          ((55,116,-2),.044+.414*a-.10*c,(51,32,28),-.095+.75*c,.101+1.21*c,.046+.77*c),
          ((17,122,-6),.001+.031*a-.048*c,(56,39,29),-.118+.96*c,.116+1.23*c,.074+.83*c),
          ((-21,117,-4),-.045-.264*a+.078*c,(52,36,27),-.01+1.02*c,.122+1.27*c,.068+.77*c),
          ((-54,105,4),-.124-.53*a+.137*c,(42,27,25),.073+1.15*c,.153+1.24*c,.097+.72*c)]
    J=[];frames=[]
    for i,(base,yaw,L,mcp,pip,dip) in enumerate(data):
        base=np.array(base,dtype=float)
        if i==0:
            base+=[-11*c,1+8*c,16*c]
        elif i>2:
            base+=[(i-2)*4*c,-2*c,11*(i-2)*c]
        h=cos(yaw)*f+sin(yaw)*x
        r=cos(yaw)*x-sin(yaw)*f
        n=z.copy()
        if i==0:
            phi=.52+1.06*c
            r,n=r*cos(phi)+n*sin(phi),n*cos(phi)-r*sin(phi)
        G=[w,w+scale*(base@b)]
        fr=[]
        for k,(ds,theta) in enumerate(zip(L,(mcp,mcp+pip,mcp+pip+dip))):
            v=h*cos(theta)+n*sin(theta)
            G.append(G[-1]+scale*ds*v)
            fr.append((r,v,n*cos(theta)-h*sin(theta)))
        J.append(G)
        frames.append(np.array(fr))
    return w,b,np.array(J),np.array(frames)
def joints(wrist,forward,side,curl,spread,roll,scale):
    return pose(wrist,forward,side,curl,spread,roll,scale)[2]

def coords(pts):
    return ' '.join('%.1f,%.1f'%(x,y) for x,y in pts)
def path(pts):
    return 'M'+coords(pts)+'Z'
def poly(pts,col):
    return f'<path d="{path(pts)}" fill="{col}"/>'
def line(pts,width,col=INK):
    # Taper both ends of a quadratic pen stroke in screen space.
    p,q,r=pts
    a=(q-p); b=(r-q)
    u=np.array([-a[1],a[0]])/max(np.linalg.norm(a),1.)
    v=np.array([-b[1],b[0]])/max(np.linalg.norm(b),1.)
    l=q+.68*width*u
    h=q-.66*width*v
    return f'<path d="M{coords([p])} Q{coords([l,r])} Q{coords([h,p])}Z" fill="{col}"/>'
def stroke(pts,width,col=INK):
    return f'<path d="M{coords(pts)}" stroke="{col}" fill="none" stroke-width="{width:.2f}"/>'
def hull(points):
    return MultiPoint(points).convex_hull
def shape(poly):
    return path(np.asarray(poly.exterior.coords))
def skin(poly,fill=PINK):
    return '<path d="'+shape(poly)+f'" fill="{fill}"/>'
def edge(poly,w,col=INK):
    return '<path d="'+shape(poly)+f'" fill="none" stroke-width="{w:.2f}" stroke="{col}"/>'
_phi=np.arange(24)*np.pi/12
_ring=np.column_stack([np.cos(_phi),np.sin(_phi)])
def disk(p,r):
    # Perspective silhouette of a sphere with tangent cone apex at camera.
    l=np.linalg.norm(p)
    a=unit(np.cross(p,np.array([0.,1.,0.])))
    b=np.cross(a,p/l)
    center=p*(1.-(r/l)**2)
    return project(center+r*np.sqrt(1.-(r/l)**2)*(_ring@np.stack([a,b])))
def roundoff(g,w):
    return g.buffer(w,quad_segs=3).buffer(-w,quad_segs=3).simplify(.42)
def palm(w,b,J,s):
    def point(x,y,z=0):
        return w+s*(np.array([x,y,z])@b)
    cross=[]
    for y,x0,x1,depth,curve,z in [(-10,-45,45,13,1,0),(12,-47,48,20,4,0),(40,-60,58,27,6,1),(83,-69,64,21,11,0),(105,-62,58,18,13,-3)]:
        t=(_ring[:,0]*(x1-x0)+(x1+x0))*.5
        q=np.column_stack([t,np.full_like(t,y),_ring[:,1]*depth+curve*_ring[:,0]**2+z])
        cross.append(project(w+s*(q@b)))
    pads=[disk(q,s*r) for q,r in zip(J[1:,1],[18.1,19.,18.,17.1])]
    thumb=[disk(point(27,44,11),s*30.),disk(J[0,1],s*23.)]
    return hull(np.vstack(cross+pads+thumb)),point

def volume(P,r,s):
    # Cross-sections at changing radii, with a fleshy pad below the distal tuft.
    sections=[disk(p,rj*s) for p,rj in zip(P,r)]
    extra=[disk(.37*p+.63*q,s*(rj*.37+rk*.63)*k) for p,q,rj,rk,k in zip(P,P[1:],r,r[1:],[.918,.93,1.03])]
    g=[hull(np.vstack((d,t))) for k in range(3) for d,t in [(sections[k],extra[k]),(extra[k],sections[k+1])]]
    return roundoff(shp.union_all(g),2*s)

def palm_art(w,b,J,s,point,weight):
    def scr(*p):
        return project(np.array([point(*q) for q in p]))
    def shape_(c,*p):
        return poly(scr(*p),c)
    def brush(width,*p,col=INK):
        return line(scr(*p),width*weight,col)
    out=[]
    add=out.append
    # Wrist underplane, hypothenar and flexor pad, with clustered hatching.
    add(shape_(SHADE,(-85,-23),(72,-21),(56,2),(23,7),(11,5),(-9,9),(-36,4),(-56,12)))
    add(shape_(DARK,(-69,-11),(41,-12),(19,-7),(-32,-3),(-37,10)))
    add(shape_(SHADE,(-89,19),(-44,13),(-26,23,14),(-47,23,19),(-48,50,16),(-29,73,21),(-48,66,19),(-51,73,18),(-31,89,16),(-61,106,13),(-77,132)))
    add(shape_(SHADE,(14,10,12),(2,19,18),(-4,33,19),(1,56,22),(15,65,24),(5,45,25),(7,33,24),(18,22,27),(25,13,27)))
    add(shape_(SHADE,(-58,107,16),(-42,86,20),(-22,91,17),(-12,97,15),(5,98,13),(14,95,12),(38,91,15),(55,79,17),(64,86,15),(41,105,15),(18,102,12),(4,109,12),(-18,104,14),(-26,106,14),(-38,96,17)))
    add(shape_(LIGHT,(11,38,24),(22,23,24),(35,20,20),(43,23,21),(24,30,24),(14,49,27)))
    add(shape_(LIGHT,(-40,36,21),(-40,27,19),(-24,27,20),(-15,38,23),(-33,32,24),(-26,55,25)))
    add(brush(3.6,(-50,3,9),(-18,13,15),(37,4,13)))
    add(brush(1.8,(-31,10,14),(-11,15,17),(9,10,20)))
    add(brush(5.4,(30,13,22),(-22,24,27),(23,80,23)))
    add(brush(2.5,(31,16,24),(11,19,27),(11,33,28)))
    add(brush(2.,(3,47,25),(13,72,22),(35,79,19)))
    add(brush(4.4,(-46,15,14),(-56,51,24),(-20,75,22)))
    add(brush(2.,(-33,28,20),(-35,55,23),(-17,60,23)))
    add(brush(4.,(-57,80,19),(-21,97,18),(34,80,18)))
    add(brush(2.,(-36,71,20),(-10,95,18),(18,86,16)))
    add(brush(2.,(-5,71,23),(0,51,23),(-16,38,23)))
    add(brush(2.7,(32,82,18),(48,78,21),(55,58,22)))
    add(brush(2.2,(-58,78,14),(-51,62,21),(-32,61,22)))
    add(brush(2.0,(-7,82,17),(22,95,20),(36,72,18)))
    add(brush(2.1,(50,62,23),(32,56,29),(21,43,27)))
    add(brush(2.3,(14,27,25),(33,9,25),(38,8,22),col=DARK))
    for k in range(6):
        add(brush(1.5,(k*2.1+4,35-k*.55,23),(k*1.84+4,42-k*.55,23),(k*1.32+10,51-k*.64,23)))
    for k in range(8):
        add(brush(1.4,(-56+k*3,71+k*1.21,21),(-48+k*3.,79+k*1.14,23),(-44+k*3.,84+k*.9,23)))
    for k in range(9):
        x=-50+1.78*k
        add(brush(1.81,(x,40-.69*k,17),(x-3,46-.32*k,17),(x+3,55-.2*k,17)))
    for k in range(6):
        add(brush(1.26,(k*2.2+16,17-k*.7,22),(k*2.2+12,22-k*.95,22),(k*2.2+9,28-k*.9,22)))
    for k in range(9):
        add(brush(1.18,(-44+k*3.5,-7,10),(-41+k*3.5,-1,12),(-33+k*3.5,4,13)))
    return ''.join(out)

def back_art(w,b,J,s,point,weight):
    # Same metacarpals as the palmar view. Retain the knuckle relief and
    # change the plane towards the extensor tendons when the wrist twists.
    def pt(*p):return project(np.array([point(*q) for q in p]))
    out=[]
    def sweep(a,c,d,w=2.2,color=INK):
        out.append(line(pt(a,c,d),w*weight,color))
    def wash(color,*points):
        out.append(poly(pt(*points),color))
    wash(SHADE,(-74,9),(-66,102),(-41,117),(-52,80),(-37,94),(-46,71),(-32,87),(-48,31),(-30,54),(-31,33),(1,45),(-37,-5))
    wash(DARK,(-89,-11),(85,-17),(77,13),(44,9),(27,17),(-35,9),(-8,22),(-44,11))
    wash(SHADE,(43,15),(48,47),(33,63),(51,53),(46,93),(69,87),(80,54))
    sweep((-45,9),(-19,4),(15,16),2.4)
    sweep((-21,14),(13,25),(27,20),1.5)
    sweep((39,30),(17,54),(39,92),2.4)
    for j,(x,y) in enumerate([(-53,100),(-19,111),(17,115),(53,108)]):
        k=x*.39
        wash(SHADE,(k,26),(x-1,y-15),(x+7,y-27),(x+5,y-10),(x+15,y-8),(x-4,y-6),(k+1,47))
        wash(LIGHT,(k+2,31),(x+4,y-20),(x+9,y-29),(x+12,y-16),(x+13,y-6),(x+6,y-13),(x-1,y-10))
        sweep((k-4,19),(k+2,43),(x,y-13),2.8)
        sweep((x-12,y-1),(x+1,y-11),(x+11,y),2.1)
        for i in range(4):
            a=x-13+i*3
            sweep((a,y-17+i),(a+1,y-13+i),(a+5,y-10+i),1.31)
    for i in range(8):
        a=-48+i*2.1
        sweep((a,44+i*1.27),(a-4,53+i*1.13),(a-1,61+i),1.3)
    return ''.join(out)

def line_parts(geom,weight,col=INK):
    if geom.is_empty:return ''
    if hasattr(geom,'geoms'):return ''.join(line_parts(g,weight,col) for g in geom.geoms)
    return stroke(np.asarray(geom.coords),weight,col)
def ink_parts(geom,col):
    if geom.is_empty:return ''
    if hasattr(geom,'geoms'):return ''.join(ink_parts(g,col) for g in geom.geoms)
    return skin(geom,col)
def detail(P,B,R,s,g,width,idx):
    from shapely.affinity import translate
    out=[]
    add=out.append
    # Fingers insert into a palm pad; fade the shadow along the radial attachment.
    gate=hull(disk(P[0],R[0]*s*.89))
    shadow=g.difference(translate(g,5.8*width,-8.7*width))
    add(ink_parts(shadow.difference(gate),SHADE))
    add(ink_parts(g.difference(translate(g,-3.22*width,3.1*width)).difference(gate),LIGHT))
    # Curved volar folds wrapping around the flexing 3D joints.
    for k in (0,1,2):
        r,v,n=B[min(2,k)]
        size=R[k]*s
        X=P[k]
        if k:
            v=unit(v+B[k-1,1])
            n=unit(n+B[k-1,2])
        view=unit(-X)
        if n@view<0:n=-n
        n=unit(n+.48*(view-v*(view@v)))
        if k==0:X=X+v*.46*size
        def xy(dx,dy,z=0.):
            return project(X+size*(dx*r+dy*v+z*n))
        def arc(lo,w,depth):
            return line(np.array([xy(-.78,lo+.16,.5),xy(.07,lo-.19,depth),xy(.78,lo+.1,.53)]),w*width)
        if idx or k:
            add(poly([xy(x,y,z) for x,y,z in [(-.87,.1,.4),(-.43,-.13,.73),(.15,-.1,.82),(.63,-.03,.6),(.86,.2,.4),(.51,-.26,.68),(.36,-.19,.71),(.28,-.29,.8),(-.56,-.31,.65)]],SHADE))
            add(arc(.08,3.02,.85))
            add(arc(-.157,1.73,.78))
            add(line(np.array([xy(-.75,-.26,.41),xy(-.47,-.4,.74),xy(-.11,-.45,.79)]),1.6*width,DARK))
        if k<2:
            add(poly([xy(x,y,z) for x,y,z in [(.2,.18,.88),(.51,.32,.73),(.67,.81,.66),(.49,.65,.71),(.43,1.16,.73),(.29,.81,.79)]],LIGHT))
            add(poly([xy(x,y,z) for x,y,z in [(-.62,.71,.61),(-.51,.55,.71),(-.63,1.48,.66),(-.79,1.74,.55),(-.91,1.4,.54),(-.83,.63,.51)]],SHADE))
        for j in range(5 if k==0 else 3):
            a=-.78+.108*j
            add(line([xy(a,-.26,.36),xy(a+.064,-.39,.41),xy(a+.22,-.76,.64)],1.14*width))
    r,v,n=B[2]
    view=unit(-P[-1])
    cosd=n@view
    rim=project(P[-1]);radius=F*R[-1]*s/P[-1,2]
    # Oval of the pulp as the end points at the lens. The boundary rolls
    # across the shaft rather than showing a complete circular joint.
    if v@view>.48:
        amt=min(1.,(v@view-.48)/.36)
        direction=unit(project(P[1])-rim)
        edgevec=np.array([-direction[1],direction[0]])
        def here(x,y):return rim+radius*(x*edgevec+y*direction)
        add(poly([here(-.76,.24),here(-.8,.66),here(-.44,.89),here(.12,.94),here(.64,.7),here(.29,.78),here(.05,.52),here(-.28,.63)],SHADE))
        add(line([here(-.88,.24),here(-.41,1.29),here(.71,.67)],2.89*width*amt))
        add(line([here(.68,.56),here(.90,.29),here(.83,-.14)],1.56*width*amt))
        add(line([here(.28,-.81),here(-.14,-1.06),here(-.57,-.72)],4.2*width*amt,LIGHT))
        for k in range(3):
            x=-.69+k*.145
            add(line([here(x,.65),here(x+.11,.84),here(x+.16,1.04)],1.25*width*amt,DARK))
    if cosd<-.08:
        X=P[-1]-v*.27*s*R[-1]
        def tip(dx,dy,dz=.735):
            return project(X+s*R[-1]*(dx*r+dy*v-dz*n))
        nail=[tip(x,y,z) for x,y,z in ((-.56,.55,.63),(-.40,.82,.59),(-.05,.9,.63),(.34,.8,.62),(.56,.5,.67),(.51,-.46,.72),(.38,-.65,.77),(.12,-.74,.81),(-.24,-.72,.82),(-.49,-.61,.68),(-.55,-.42,.68))]
        add(poly(nail,'#f3b3b3'))
        add(stroke(nail+[nail[0]],1.47*width*min(1.,(-cosd-.08)*4.4)))
        add(poly([tip(-.5,.49),tip(.03,.65),tip(.48,.43),tip(.28,.76),tip(-.15,.8),tip(-.4,.74)],LIGHT))
        add(line([tip(.54,-.12),tip(.51,-.92),tip(-.21,-.92)],1.34*width,DARK))
    return ''.join(out)


_RADII=[[24.5,21.4,18.4,17.1],[18.3,17.7,15.7,14.5],[19.7,18.1,16.3,14.9],[18.7,17.,15.2,14.1],[16.5,15.4,13.8,12.7]]

def draw(wrist,forward,side,curl,spread,roll,scale):
    w,b,J,axes=pose(wrist,forward,side,curl,spread,roll,scale)
    s=scale
    weight=F*s/w[2]
    root,point=palm(w,b,J,s)
    key='handA' if side>0 else 'handB'
    radii=_RADII
    digits=[volume(j[1:],r,s) for j,r in zip(J,radii)]
    g=roundoff(shp.union_all([root,*digits]),6.6*weight)
    def clip(g,name,art):
        ident=key+name
        return f'<defs><clipPath id="{ident}"><path d="{shape(g)}"/></clipPath></defs><g clip-path="url(#{ident})">{art}</g>'
    out=['<g stroke-linejoin="round" stroke-linecap="round">',skin(g)]
    add=out.append
    inkface=back_art if b[2]@unit(-w)<0 else palm_art
    add(clip(g,'p',inkface(w,b,J,s,point,weight)))
    for i in np.argsort(-J[:,2:,2].mean(axis=1)):
        G=digits[i]
        P=J[i,1:]
        scr=project(P)
        add(skin(G))
        # Merge each root into the palm, ink only where a ray overlaps another.
        gate=hull(disk(P[0],radii[i][0]*s*1.25))
        add(line_parts(G.exterior.difference(gate),2.8*weight))
        add(clip(G,str(i),detail(P,axes[i],radii[i],s,G,weight,i)))
    # Dry edge of the brush towards the dark side.
    from shapely.affinity import translate
    add(ink_parts(g.difference(translate(g,2.35*weight,-2.78*weight)),INK))
    add(edge(g,4.25*weight))
    add('</g>')
    return ''.join(out)


def overlay(wrist,forward,side,curl,spread,roll,scale,*,digits=(0,1,2,3,4),depth=1435,svg=None):
    """Second, optional cel pass for fingers in front of a flat property.

    Clip to the region of the hand whose swept capsule volume reaches the
    near side of the object. The original cel is reused to keep ink aligned.
    A positive depth is measured in camera space. Pass svg=draw(...) to
    avoid evaluating the projected contours a second time.
    """
    hand=(wrist,forward,side,curl,spread,roll,scale)
    J=joints(*hand)
    polys=[]
    for i in digits:
        P=J[i,1:]
        if min(P[:,2])-25.*scale>depth: continue
        R=np.array(_RADII[i])*scale
        linecoords=[]
        for k in range(3):
            for u in np.linspace(0,1,11):
                p=(1-u)*P[k]+u*P[k+1]
                r=(1-u)*R[k]+u*R[k+1]
                dz=p[2]-depth
                if dz>=r:
                    if linecoords:
                        polys.append(hull(np.vstack(linecoords)))
                        linecoords=[]
                    continue
                if dz<=0:
                    edgepts=disk(p,r+1.96*scale)
                else:
                    edgepts=O+(p[:2]+_ring*np.sqrt(r*r-dz*dz)*(1+1.96*scale/r))*F/depth
                linecoords.append(edgepts)
            if linecoords:
                polys.append(hull(np.vstack(linecoords)))
                linecoords=[]
    if not polys:return ''
    key='handA' if side>0 else 'handB'
    tag=key+'grasp'
    if svg is None:svg=draw(*hand)
    svg=svg.replace(key,key+'ink')
    clip=''.join('<path d="'+shape(g)+'"/>' for g in polys)
    return f'<defs><clipPath id="{tag}">{clip}</clipPath></defs><g clip-path="url(#{tag})">{svg}</g>'
