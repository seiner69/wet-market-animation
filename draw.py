from pathlib import Path
from concurrent.futures import ProcessPoolExecutor
import sys,os,time,cv2,resvg_py,numpy as np
import takes
D=Path(os.environ.get("SIGHT_TMP","build"))
D.mkdir(exist_ok=True,parents=True)
cv2.setNumThreads(1)
def png(a,w):
 return resvg_py.svg_to_bytes(svg_string=f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 1920 1080" width="{w}" height="{w*9//16}" stroke-linejoin="round" stroke-linecap="round">{a}</svg>',skip_system_fonts=True)
def run(args):
 n,w,redo=args
 path=D/(str(w) if w>=1920 else '')/('%04d'%n+('.png' if w>=1920 else '.jpg'))
 if path.exists() and not redo:return n,0
 start=time.time()
 a=takes.scene(n)
 s=png(a,w)
 if w<1920:s=cv2.imencode('.jpg',cv2.imdecode(np.frombuffer(s,np.uint8),1),[1,95])[1]
 path.write_bytes(s)
 return n,round(time.time()-start,3)
def frames(r):
 for q in r:
  x=[int(a) for a in q.split('-')]
  if len(x)==1:yield x[0]
  else:yield from range(x[0],x[1]+1,x[2] if len(x)>2 else 1)
if __name__=='__main__':
 w,jobs=map(int,sys.argv[1:3]);nums=list(frames(sys.argv[3:]))
 (D/str(w)).mkdir(exist_ok=True,parents=True)
 st=time.time()
 args=[(n,w,w<1920 or 'REDO' in os.environ) for n in nums]
 with ProcessPoolExecutor(jobs) as p:
  for j,(k,dur) in enumerate(map(run,args) if jobs==1 else p.map(run,args)):
   if j%20==0 or len(nums)<=30 or j+1==len(nums):print('%d/%d   %04d    %.3f    %.1fs'%(j+1,len(nums),k,dur,time.time()-st),flush=True)
