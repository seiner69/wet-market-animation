"""Render the complete film, its short cut and a self-contained review player."""
import argparse
import os
from pathlib import Path
import shutil
import subprocess
import sys
import zipfile

root = Path(__file__).resolve().parent
TITLE = "菜市场 · 失控版 · 声音重制"
SOURCE_FILES = (
    "README.md", ".gitignore", "requirements.txt", "tests/test_project.py",
    "docs/images/market.jpg", "docs/images/tug.jpg",
    "draw.py", "press.py", "publish.py", "rebuild.py", "resound.py",
    "camera.py", "ink.frag", "review.py", "review.html", "masthead.py",
    "quill.py", "torn.py", "pens_base.py", "pens_a.py", "pens_b.py", "pens_c.py",
    "pens_d.py", "focus.py", "perform.py", "stage.py", "takes.py", "aunt.py",
    "hall.py", "produce.py", "goose.py", "ending.py", "air_swing.py",
    "wildface.py", "rushbody.py", "bendink.py", "whirlpool.py", "spincloth.py",
    "st_fingers.py", "tug.py", "strain.py", "spring.py", "orbit.py", "recoil.py",
    "instruments.py", "music.py", "mixstage.py", "inertia.py", "stallroom.py",
    "wetfoley.py", "troupe.py",
)


def run(*args):
    subprocess.run([sys.executable, "-B", *map(str, args)], cwd=root, check=True)


def pack(out):
    """Include only the files needed to reproduce the film from source."""
    archive = out / "菜市场_源码.zip"
    files = [root / name for name in SOURCE_FILES]
    for f in files:
        if not f.is_file() or f.resolve() != f:
            raise ValueError(f"未找到独立源文件 {f.name}")
    with zipfile.ZipFile(archive, "w", zipfile.ZIP_DEFLATED) as z:
        for f, name in zip(files, SOURCE_FILES):
            z.write(f, "market/" + name)


def short_cut(video, audio, dest):
    # The image starts at frame 336. Trim the original PCM before AAC encoding.
    subprocess.run([
        "ffmpeg", "-nostdin", "-hide_banner", "-v", "error", "-y",
        "-ss", "14", "-i", str(video), "-i", str(audio),
        "-map", "0:v:0", "-map", "1:a:0", "-t", "20",
        "-af", "atrim=start_sample=672000:end_sample=1632000,asetpts=PTS-STARTPTS,"
               "afade=t=in:d=0.058,afade=t=out:st=19.80:d=0.20",
        "-c:v", "libx264", "-preset", "fast", "-crf", "16", "-tune", "animation",
        "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "320k", "-movflags", "+faststart",
        "-metadata", "title=" + TITLE + " · 抢菜段", str(dest),
    ], check=True)


def main():
    p = argparse.ArgumentParser(description="逐帧绘制并导出《菜市场》")
    p.add_argument("--out", type=Path, default=Path("release"), help="成片输出目录")
    p.add_argument("--work", type=Path, default=Path("build"), help="逐帧缓存目录")
    p.add_argument("-j", type=int, default=4, help="绘制并行进程数")
    p.add_argument("--nvenc", action="store_true", help="使用 NVIDIA H.264 编码 1080p 正片")
    p.add_argument("--music", action="store_true", help="强制重新合成音乐和拟音")
    p.add_argument("--resume", action="store_true", help="复用已经完成的帧")
    p.add_argument("--finish-only", action="store_true", help="使用已有的 1080 与 720 编码文件")
    p.add_argument("--use-covers", type=Path, help="直接复用指定目录中的两张封面")
    p.add_argument("--pack", action="store_true", help="额外导出不含生成媒体的源码包")
    a = p.parse_args()
    out, work = a.out.resolve(), a.work.resolve()
    if out == work or root in (out, work) or a.j < 1:
        p.error("缓存、输出与源码目录须分开，并行进程数须为正整数")
    if a.finish_only and a.music:
        p.error("更换配乐请用 --resume --music 或 resound.py，避免沿用旧视频中的声音")
    if not shutil.which("ffmpeg"):
        p.error("找不到 ffmpeg，请将其加入 PATH")
    out.mkdir(exist_ok=True, parents=True)
    work.mkdir(exist_ok=True, parents=True)
    os.environ.update(SIGHT_TMP=str(work), PYTHONUTF8="1", OPENBLAS_NUM_THREADS="1",
                      OMP_NUM_THREADS="1", MARKET_STEMS=str(out / "分轨"))
    mix = root / "market.wav"
    if not a.finish_only:
        if a.music or not mix.is_file() or not a.resume:
            run("music.py")
        if not a.resume:
            os.environ["REDO"] = "1"
        run("draw.py", 1920, a.j, "0-863")
        run("press.py", *([] if a.resume else ["--force"]), "0-863")
        run("publish.py", "--dir", work, *(["--nvenc"] if a.nvenc else []))
    for filename in (mix, work / "720.mp4", work / "1080.mp4"):
        if not filename.is_file():
            p.error(f"缺少 {filename.name}，请先运行完整构建")
    for key, label in [("720", "轻量版"), ("1080", "1080p")]:
        shutil.copyfile(work / (key + ".mp4"), out / f"菜市场_{label}.mp4")
    shutil.copyfile(mix, out / "菜市场_原声与拟音.wav")
    short_cut(work / "1080.mp4", mix, out / "菜市场_抢菜段20秒.mp4")
    if a.use_covers:
        for name in ("封面_3x4.jpg", "封面_4x3.jpg"):
            shutil.copyfile(a.use_covers / name, out / name)
    else:
        run("masthead.py", out)
    run("review.py", out)
    if a.pack:
        pack(out)
    print("导出完成", out)


if __name__ == "__main__":
    main()
