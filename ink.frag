#version 330
in vec2 uv;
uniform sampler2D image;
uniform vec4 mood;
uniform vec4 optics; // lens, vortex, roll, magnification
uniform vec4 gesture; // speed line strength, focal point, animation seed
uniform vec2 drift;
uniform vec4 bend;
uniform vec2 pixel;
uniform float brush;
out vec4 frag;
float hash(vec2 p) {
 vec3 p3=fract(vec3(p.xyx)*vec3(.1031,.11369,.13787));
 p3+=dot(p3,p3.yzx+19.19);
 return fract((p3.x+p3.y)*p3.z);
}
float value(vec2 p){
 vec2 i=floor(p),a=fract(p); a=a*a*(3.-2.*a);
 return mix(mix(hash(i),hash(i+vec2(1.,0)),a.x),mix(hash(i+vec2(0.,1.)),hash(i+vec2(1.)),a.x),a.y)*2.-1.;
}
vec2 warp(vec2 st){
 vec2 p=st*2.-1.;
 float r=length(p*vec2(1.,.5625));
 float width=smoothstep(.0,.8,abs(optics.y));
 vec2 box=vec2(1.,mix(.5625,.864,width));
 float r2=length(p*box);
 float z=optics.z+optics.y*exp(-r2*r2*2.18);
 float s=sin(z),c=cos(z);
 p=mat2(c,s,-s,c)*(p*box);

 p*=1.+optics.x*(r*r-1.315);
 p+=drift;
 p=p/box/optics.w;
 vec2 q=p-bend.xy;
 float falloff=exp(-dot(q,q)*9.5);
 p+=falloff*(bend.zw+vec2(q.y,-q.x)*bend.z*1.7);
 p=sign(p)*(1.-abs(1.-abs(p))); return 0.5+0.5*p;
}

void main(){
 vec2 b=uv;
 vec2 x=b*vec2(1920.,1080.);
 float n=hash(x+gesture.w*57.);
 vec2 f=x+gesture.w*43.2;
 vec2 bo=vec2(value(f*.217),value(f*.217+922.2))*.81+vec2(value(f*.051),value(f*.051+479.))*1.14;
 // Short directional pen strokes across the fast smears, with no optical blending.
 float dsh=gesture.x*gesture.x;
 float lane=value(vec2(x.x*.009,floor(x.y*.54))+gesture.w);
 bo.x+=dsh*(lane*lane*lane*18.+value(vec2(x.x*.001,x.y*.013+gesture.w))*19.);
 bo.y+=dsh*value(vec2(x.x*.005,x.y*.021+gesture.w))*6.;

 // Dry-brush split nib: long marks on the outside, a clean contact zone.
 if(brush>.001){
    vec2 from=x-vec2(960.,540.);
    vec2 normal=normalize(from+vec2(.001));
    float dist=length(from);
    vec2 tangent=normal.yx*vec2(-1.,1.);
    float h=smoothstep(104.,755.,dist)*brush;
    float wave=value(vec2(floor(dist*.47),dot(tangent,x)*.005+gesture.w*5.));
    float stub=value(vec2(dist*.046,dot(tangent,x)*.009+gesture.w*1.2));
    bo+=tangent*h*(clamp(wave*wave*wave,-.92,.95)*33.+stub*16.);
    bo+=normal*(h*3.5*lane);
 }
 vec2 w=warp(b+bo/vec2(1920.,1080.));
 vec3 c=texture(image,w).rgb;
 vec3 ink=texture(image,w+pixel*vec2(.52,.72)).rgb;
 c=min(c,ink+.25);
 c=clamp((c-.485)*1.043+.487+vec3(.009,.003,.003),0.,1.);
 c+=.029*(n-.5)+.011*value(x*.74);
 if(gesture.x>.003) {
   vec2 d=(b-gesture.yz)*vec2(1.778,1.);
   float a=(atan(d.y,d.x)+3.15)*160.;
   float j=floor(a)+gesture.w*107.;
   float h=hash(vec2(j,27.)), r=length(d);
   float k=smoothstep(.55-.39*h,1.18-.50*h,r);
   float L=1.-smoothstep(-.05,.09,abs(fract(a)-.5)-.19*k);
   float alpha=gesture.x*k*L*step(.69,h);
   c=mix(c,vec3(.026,.019,.04),alpha);
 }
 vec2 z=(b-.5)*vec2(1.77778,1.);
 float r=length(z);
 float v=1.-.22*smoothstep(.37,1.12,r);
 float light=max(0.,c.r*.34+c.g*.5+c.b*.16);
 if(mood.z>0.) {
    float m=mood.z;
    c=c*mix(vec3(1.),vec3(.63,.83,1.),m);
    c+=vec3(.01,.03,.078)*m+vec3(.094,.183,.22)*max(0.,1.-r*1.53)*light*m;
 }else{
    c=mix(c,vec3(c.r*1.21,c.g*.38,c.b*.49),-mood.z*.68);
 }
 float halftone=.5+.5*cos(dot(x,vec2(1.6,.87)))*cos(dot(x,vec2(-.87,1.6)));
 c*=1.-.114*smoothstep(.73,.95,halftone)*(1.-light);
 c*=v;
 c+=mood.y*vec3(1.,.862,.65);
 if(mood.x>0.)c*=1.-smoothstep(mood.x-.02,mood.x+.02,r);
 frag=vec4(c*mood.w,1.);
}
