"""Mastering at native resolution. Both editions take the same exact source samples."""
from pathlib import Path
import subprocess as sp,sys,time,os,json
from concurrent.futures import ThreadPoolExecutor
import zstandard as zs, numpy as np,cv2,argparse
cv2.setNumThreads(1)
p=argparse.ArgumentParser()
p.add_argument('--dir',default='build')
p.add_argument('--nvenc',action='store_true')
a=p.parse_args()
dest=Path(a.dir).resolve()
frames=dest/'exposures'
def frame(i):
 src=frames/f'{i:04d}.zst'
 limit=time.monotonic()+900
 while not src.exists() and time.monotonic()<limit: time.sleep(.2)
 raw=zs.ZstdDecompressor().decompress((frames/f'{i:04d}.zst').read_bytes())
 if len(raw)!=1920*1080*3:raise RuntimeError('Expected an unscaled HD frame')
 return raw
w=1920
def encode(width):
 if a.nvenc:opts='-c:v h264_nvenc -preset p7 -tune hq -rc vbr -b:v 32M -maxrate 48M -bufsize 72M -cq 14 -spatial-aq 1 -aq-strength 6 -rc-lookahead 26 -bf 3'.split()
 else:opts='-c:v libx264 -threads 7 -preset fast -crf 15 -tune animation'.split()
 if width==1280:
  opts='-c:v libx264 -threads 4 -preset fast -tune animation -crf 18 -maxrate 7200k -bufsize 12000k'.split()
 title='菜市场 · 失控版 · 声音重制'
 return ['-map','0:v','-map','1:a','-vf',f'scale={width}:{width*9//16}:out_color_matrix=bt709:out_range=tv:flags=lanczos+accurate_rnd+full_chroma_int,format=yuv420p',*opts,'-g','48','-colorspace','bt709','-color_trc','bt709','-color_primaries','bt709','-c:a','aac','-b:a','320k','-ar','48000','-movflags','+faststart','-metadata','title='+title,str(dest/('1080.mp4' if width==1920 else '720.mp4'))]
def pipe():
 tic=time.perf_counter()
 ff=sp.Popen(['ffmpeg','-nostdin','-hide_banner','-loglevel','error','-y','-filter_threads','3','-f','rawvideo','-s','1920x1080','-framerate','24','-pix_fmt','rgb24','-i','pipe:0','-i',str(Path(__file__).resolve().parent/'market.wav'),*encode(1920),*encode(1280)],stdin=sp.PIPE,bufsize=2**23)
 stats=[];thumb=dest/'contact'
 thumb.mkdir(exist_ok=True)
 prev=None
 try:
  with ThreadPoolExecutor(max_workers=2) as ex:
   ring=[ex.submit(frame,i) for i in range(4)]
   for i in range(864):
    raw=ring.pop(0).result()
    if i+4<864:ring.append(ex.submit(frame,i+4))
    ff.stdin.write(raw)
    u=cv2.resize(np.frombuffer(raw,'u1').reshape(1080,1920,3),(384,216),interpolation=cv2.INTER_AREA)
    delta=0. if prev is None else cv2.absdiff(u,prev).mean()
    stats.append([i,round(u.mean(),2),round(u.std(),2),round(float(delta),3)])
    (thumb/f'{i:04d}.jpg').write_bytes(cv2.imencode('.jpg',cv2.cvtColor(u,cv2.COLOR_RGB2BGR),[1,94])[1].tobytes())
    prev=u
    if i%96==0:print(i,round(time.perf_counter()-tic,2),flush=True)
 finally:
  ff.stdin.close()
  code=ff.wait()
 if code:raise RuntimeError(code)
 (dest/'checks.json').write_text(json.dumps(stats))
 print('Done',round(time.perf_counter()-tic,1),flush=True)
if __name__=='__main__':pipe()
