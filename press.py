"""Ink pass. Native 1080p, no interpolated frames. Use --wait while the cels finish rendering."""
from pathlib import Path
import moderngl as gl,numpy as np,cv2,os,sys,time,argparse,zstandard as zs
from math import sin,cos,exp
from perform import S,kf
from draw import D,frames
from concurrent.futures import ThreadPoolExecutor
cv2.setNumThreads(1)
def rig(w):
 global ctx,pr,tex,fbo,quad
 ctx=gl.create_standalone_context(require=330)
 print(ctx.info['GL_RENDERER'],flush=True)
 pr=ctx.program(vertex_shader="""#version 330
 out vec2 uv;
 void main(){
 vec2 p=vec2(gl_VertexID==1?2.:0.,gl_VertexID==2?2.:0.);
 gl_Position=vec4(p*2.-1.,0.,1.);uv=p;
 }""",fragment_shader=Path('ink.frag').read_text('utf-8-sig'))
 quad=ctx.vertex_array(pr,[])
 tex=ctx.texture((w,w*9//16),3,dtype='f1')
 tex.repeat_x=tex.repeat_y=False;tex.filter=gl.LINEAR,gl.LINEAR
 fbo=ctx.simple_framebuffer(tex.size,components=4,dtype='f1');fbo.use()
 pr['image'].value=0;pr['pixel'].value=(1/w,16/(w*9))
from camera import camera
def treatment(n):camera(n,pr)
def load(n,w,wait):
 f=D/str(w)/('%04d.png'%n)
 end=time.monotonic()+1250
 while not f.exists() and wait and time.monotonic()<end:time.sleep(.28)
 for i in range(8):
  a=cv2.imdecode(np.frombuffer(f.read_bytes(), 'u1'),1) if f.is_file() else None
  if a is not None and a.shape==(w*9//16,w,3):return cv2.cvtColor(a,cv2.COLOR_BGR2RGB)
  time.sleep(.22)
 raise RuntimeError(f)
def render(n,img):
 treatment(n)
 tex.use(0);tex.write(img,alignment=1)
 quad.render(gl.TRIANGLES,vertices=3)
 return fbo.read(components=3,alignment=1)
def write(n,w,data):
 if w==1920:
  f=D/'exposures'/f'{n:04d}.zst'
  f.with_suffix('.new').write_bytes(zs.ZstdCompressor(level=1).compress(data))
  f.with_suffix('.new').replace(f)
 arr=np.frombuffer(data,'u1').reshape(w*9//16,w,3)
 (D/f'p{n}.jpg').write_bytes(cv2.imencode('.jpg',cv2.cvtColor(cv2.resize(arr,(768,432),interpolation=cv2.INTER_AREA),cv2.COLOR_RGB2BGR),[1,94])[1].tobytes())
def main():
 p=argparse.ArgumentParser()
 p.add_argument('--wait',action='store_true');p.add_argument('--force',action='store_true')
 p.add_argument('tasks',nargs='+');a=p.parse_args();w=1920
 (D/'exposures').mkdir(exist_ok=True)
 st=time.time();rig(w)
 nums=[i for i in frames(a.tasks) if a.force or not (D/'exposures'/f'{i:04d}.zst').exists()]
 if not nums:return
 with ThreadPoolExecutor(max_workers=3) as pool:
  queue=[];job=pool.submit(load,nums[0],w,a.wait)
  for ix,n in enumerate(nums):
   img=job.result()
   if ix+1<len(nums):job=pool.submit(load,nums[ix+1],w,a.wait)
   queue.append(pool.submit(write,n,w,render(n,img)))
   if len(queue)>3:queue.pop(0).result()
   if ix%48==0 or ix+1==len(nums):print(ix+1,'/',len(nums),n,round(time.time()-st,2),flush=True)
  for j in queue:j.result()
if __name__=='__main__':main()
