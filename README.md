# 菜市场 · 失控版

**声音重制版 · 36 秒 · 24 帧/秒 · 立体声**

一毛钱，最后一把青菜。金耳环和黄发带隔着秤盘对上了眼，谁也没注意到旁边的大白鹅。

https://github.com/user-attachments/assets/e0b0d20e-2f46-4772-ba8e-c367e8785b20

**在线播放 · 720p**　点击播放器的扬声器图标开启声音。　[下载 1080p 原片（MP4，219 MB）](https://github.com/seiner69/wet-market-animation/releases/download/v1.0.0/wet-market-1080p.mp4)

这部短片用 Python 逐帧绘制。人物的关节、表情、衣褶和菜叶都有各自的运动轨迹。SVG 负责线条与色块，OpenGL 着色器给画面加上纸张与油墨质感。电子秤的提示音、菜梗断裂声、鹅叫和配乐由代码合成。无需下载素材包。

## 先试画三个镜头

在项目根目录运行以下命令。示例使用 Windows PowerShell 和 Python 3.11。

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe draw.py 960 1 27 618 825
```

打开 `build/0027.jpg`、`build/0618.jpg` 和 `build/0825.jpg`，可分别查看开场、拔河和片名。参数依次是宽度、并行进程数和帧号。试画只用 CPU，尚未叠加后期效果。

![两位顾客同时看中秤盘上最后一把特价青菜](docs/images/market.jpg)

*第 27 帧 · 两个人同时入画。两张示例图都取自完整渲染，帧号从 0 开始。*

![两人向相反方向拉扯青菜，菜梗在画面中央绷紧](docs/images/tug.jpg)

*第 618 帧 · 离菜梗断裂还有 8 帧。想看这一段的动作节奏，可以把上面的帧号换成 `618-630`。*

### 环境

- 推荐 64 位 Python 3.11。依赖版本见 [requirements.txt](requirements.txt)。在 Linux 和 macOS 的虚拟环境中，可用 `.venv/bin/python` 替换上面的解释器路径。
- 需要可用的中文字体。程序会尝试系统字体。遇到缺字时，给环境变量 `NIGHT_FONT` 和 `NIGHT_TITLE` 分别指定已获授权的正文字体和标题字体文件路径。字体变化会影响字形与间距。
- 完整渲染还需支持 OpenGL 3.3 的图形环境，以及已加入 PATH、支持 libx264 和 AAC 的 FFmpeg。运行 `ffmpeg -version` 可检查命令能否调用。建议预留至少 10 GB 磁盘空间。

## 生成影片

```powershell
.\.venv\Scripts\python.exe rebuild.py -j 4
```

脚本会合成声音，绘制 864 帧，做后期处理，再编码和生成审片页。内存紧张时可改用 `-j 1`。默认缓存放在 `build/`，完整混音放在根目录的 `market.wav`。可用 `--work` 和 `--out` 分别指定缓存和输出目录。请使用独立目录，重跑会覆盖同名文件。

| `release/` 中的文件 | 用途 |
| --- | --- |
| `菜市场_1080p.mp4`、`菜市场_轻量版.mp4` | 36 秒正片，分别为 1080p 和 720p |
| `菜市场_抢菜段20秒.mp4` | 从第 14 秒开始的 20 秒片段，声音单独淡入淡出 |
| `菜市场_原声与拟音.wav`、`分轨/` | 48 kHz、24 位立体声混音，另附配乐及环境与动作两条分轨 |
| `菜市场_逐帧审片.html` | 内嵌轻量版和 47 个带缩略图的章节，可在支持 H.264 的浏览器中离线查看 |
| `封面_3x4.jpg`、`封面_4x3.jpg` | 竖版和横版封面 |

### 改动后怎样重跑

- 只听声音可运行 `python music.py`。本节的 `python` 均指已安装项目依赖的解释器。
- 中途停下后用 `python rebuild.py --resume` 复用已有帧。只改过声音时用 `python rebuild.py --resume --music`。
- 如需保留已经编码的视频画面，运行 `python resound.py --original release --out release/remix --mix`。这会重新合成声音，复制三份视频的画面流，另存混音版和审片页。
- 完整构建时加 `--pack` 可额外生成 `菜市场_源码.zip`。压缩包只包含清单中的代码、文档、两张示例图和测试。

## 从哪里改

| 文件 | 内容 |
| --- | --- |
| [takes.py](takes.py)、[stage.py](stage.py)、[camera.py](camera.py) | 从帧号进入场景，调整镜头与动作时机 |
| [aunt.py](aunt.py)、[goose.py](goose.py)、[tug.py](tug.py)、[produce.py](produce.py) | 人物、鹅、拔河动作与摊位道具 |
| [quill.py](quill.py)、`pens_*.py`、[draw.py](draw.py) | 笔触、字体轮廓和 SVG 栅格化 |
| [press.py](press.py)、[ink.frag](ink.frag)、[publish.py](publish.py) | 后期处理和视频编码 |
| [music.py](music.py)、[instruments.py](instruments.py)、[wetfoley.py](wetfoley.py)、[mixstage.py](mixstage.py) | 编曲、乐器、拟音和混音 |
| [review.py](review.py)、[review.html](review.html)、[rebuild.py](rebuild.py) | 章节时间轴、审片页模板和构建入口 |

## 验证与限制

```powershell
.\.venv\Scripts\python.exe -m unittest discover -s tests -v
```

快速测试检查章节边界、五个代表帧的实际绘制和源码包清单。完整构建后，再打开审片页检查章节跳转与声音同步。第 618 帧应对应 25.75 秒。

- 改过画面、字体或着色器后请完整重建。断点续跑按已有文件判断进度，不会自动检测源码变化。
- 片长和镜头按固定帧号编排。修改帧率或总时长时，需要同步调整动作、声音和审片时间轴。
- 完整流程在 Windows 上验证。其他平台的 OpenGL 上下文、字体和编码器可能不同，最终画面和文件大小会有差异。

## 来源与权利

原片创作于 2026 年 12 月 16 日。本仓库整理自作者的《菜市场》失控版声音重制工程。1080p 原片随 [v1.0.0](https://github.com/seiner69/wet-market-animation/releases/tag/v1.0.0) 发布。源码包不含视频、音频、字体或逐帧缓存。

作者保留原创代码、画面与声音的权利。项目未附开源许可证，公开可见不代表授予再分发或商用许可。第三方依赖和所用字体遵循各自的许可条款。
