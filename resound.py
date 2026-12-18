"""Replace the soundtrack without changing a compressed video packet."""
from pathlib import Path
import sys,subprocess as sp,os,shutil,tempfile,argparse
from rebuild import run,root
ff=['ffmpeg','-y','-nostdin','-v','error','-xerror']
def main():
    p=argparse.ArgumentParser()
    p.add_argument('--original',type=Path,required=True)
    p.add_argument('--out',type=Path,required=True)
    p.add_argument('--mix',action='store_true',help='Synthesize the soundtrack and delivered stems before muxing')
    p.add_argument('--stems',type=Path)
    a=p.parse_args()
    src=a.original.resolve()
    dst=a.out.resolve()
    if src==dst:raise ValueError('请选择另一个导出目录')
    dst.mkdir(parents=True,exist_ok=True)
    stems=dst/'分轨'
    if a.mix:
        os.environ['MARKET_STEMS']=str(stems)
        run('music.py')
    elif a.stems:
        stems.mkdir(exist_ok=True)
        for name in ['配乐.wav','环境与动作.wav']:shutil.copyfile(a.stems/name,stems/name)
    mix=root/'market.wav'
    if not mix.is_file():
        p.error("请先运行 python music.py，或指定 --mix")
    shutil.copyfile(mix,dst/'菜市场_原声与拟音.wav')
    with tempfile.TemporaryDirectory(dir=dst) as buf:
        for label in ('1080p','轻量版','抢菜段20秒'):
            f='菜市场_'+label+'.mp4'
            cut=label=='抢菜段20秒'
            aac=Path(buf)/('part.m4a' if cut else 'full.m4a')
            if not aac.exists():
                trim=['-af','atrim=start_sample=672000:end_sample=1632000,asetpts=PTS-STARTPTS,afade=t=in:d=0.058,afade=t=out:st=19.80:d=0.20'] if cut else []
                sp.run(ff+['-i',str(mix),*trim,'-ar','48000','-ac','2','-c:a','aac','-b:a','320k',str(aac)],check=True)
            sp.run(ff+['-i',str(src/f),'-i',str(aac),'-map','0:v:0','-map','1:a:0','-c','copy','-movflags','+faststart','-metadata','title=菜市场 · 失控版 · 声音重制'+(' · 抢菜段' if cut else ''),str(dst/f)],check=True)
            print(f)
    run('review.py',dst)

if __name__=='__main__':main()
