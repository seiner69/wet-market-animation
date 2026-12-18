"""Self-contained chapter player with one thumbnail per timing cue."""
from pathlib import Path
from base64 import b64encode
import sys,json,cv2
TITLE='菜市场'
FPS=24
TOTAL=864
scenes=[
 [0,5,'一毛钱','秤上显示 0.10 元。两声电子提示音引出追逐的旋律。','produce.py'],
 [8,16,'先到的眼睛','金耳环探进摊位。','aunt.py'],
 [19,29,'最后一把','黄发带从另一侧同时看中了它。','takes.py'],
 [35,41,'变脸','两个人一齐咬住后槽牙。','aunt.py'],
 [48,54,'瞳孔放大','切近，左边那双眼睛占满了画面。','takes.py'],
 [60,69,'上下对视','第二双眼睛从斜线下面挤进来。','takes.py'],
 [74,89,'同一个目标','青菜落在视线相交的地方。','takes.py'],
 [96,112,'摊前对峙','红碎花对青运动服。看看谁从她俩中间路过。','aunt.py'],
 [120,129,'压低重心','两个人弯下腰，同时蹬住地面。','aunt.py'],
 [132,141,'红布鞋','第一只鞋踩扁水洼。','takes.py'],
 [150,159,'黄球鞋','另一只鞋朝相反方向蹬出水花。','takes.py'],
 [168,179,'起跑','近处路面掠过得比远处招牌更快。','hall.py'],
 [192,197,'超车','脚底离地，摊档开始往后飞。','aunt.py'],
 [211,216,'撞肩','撞上的一拍，脸压窄，眼睛竖起。下一拍腰和衣摆向后弹。','rushbody.py'],
 [240,248,'鱼摊炸开','红衣翻过鱼背，五官和衣领拉成弯月，再落回原位。','rushbody.py'],
 [256,265,'骑鱼','红布鞋踩上鱼背，带起一排浪头。','takes.py'],
 [288,296,'鸡蛋摊','黄发带从上方落下，脚底是一排鸡蛋。','takes.py'],
 [300,302,'蛋壳弹簧','鸡蛋先被踩扁，再把人弹上天。','takes.py'],
 [310,311,'空翻','头先转，嘴和脚底还没跟上。鸡蛋从四面八方飞起。','rushbody.py'],
 [324,333,'塑料袋擦镜','红色购物袋盖住镜头，掠过以后又是菜摊。','takes.py'],
 [344,353,'两头飞扑','红袖肘部折回，手掌抢先擦镜。','spring.py'],
 [357,358,'先碰左边','先听左边的秤沿，再听右边。两次拍秤相隔五帧。','spring.py'],
 [366,366,'秤盘回弹','两端压弯，菜叶拍扁，秤盘反弹。','spring.py'],
 [384,402,'第一圈','红衣与青衣沿着青菜两侧绕行。看碎花怎样沿着衣摆卷回。','air_swing.py'],
 [406,420,'抓错了','菜梗从指间漏出去，青袖抓住一枚鸡蛋。','air_swing.py'],
 [430,433,'先碎后挨拍','蛋液从指缝喷出。紧接着，一尾鱼把红衣大妈拍偏。','air_swing.py'],
 [456,457,'急转身','两个人在空中反向拧身，手掌扫过镜头，衣摆还在往回甩。','air_swing.py'],
 [480,486,'重新加速','镜头追上青菜，长街从后面转回来。','orbit.py'],
 [504,507,'玉镯擦镜','镜头从玉镯旁边穿过去，两只手逼近菜梗。','strain.py'],
 [528,535,'扣住菜梗','拇指从背面绕过，四指在前面扣紧。','st_fingers.py'],
 [548,548,'往左抽','红袖把肘收回来。青袖绷直，人的重心飞过脚尖。','strain.py'],
 [568,569,'往右抽','青袖反拽，红袖的肩、腰和脚被依次带起。','strain.py'],
 [578,583,'翻过摊顶','红布鞋与黄球鞋先后掠过。戴耳机可听到 F583 和 F592 的两次扫镜。','spincloth.py'],
 [608,618,'屏住气','两人一起鼓腮。腰已经弹回，指节还扣在拉长的菜梗上。','wildface.py'],
 [626,630,'纸带断裂','F624 和 F625 收声，F626 红纸从中间撕开。','tug.py'],
 [637,638,'脱手','每人手里只剩一片叶子。','strain.py'],
 [648,656,'弹飞','红衣翻进番茄筐，青衣栽进鱼筐，俩人脚底朝天。','recoil.py'],
 [668,682,'自由落体','电子秤先落回摊位，青菜随后转正。','ending.py'],
 [693,699,'落盘','秤盘接住青菜，弹了一下。','ending.py'],
 [706,713,'结账声','秤的两声提示音再次出现。随后有脚步从右侧靠近。','ending.py'],
 [720,731,'插队','第三位顾客一口叼住了菜梗。','goose.py'],
 [744,746,'反应慢半拍','两人终于看清是谁拿了菜。','ending.py'],
 [756,764,'追鹅','大白鹅叼着菜，趁她们发愣撒腿就跑。','goose.py'],
 [782,801,'只差一把','两双鞋再次离地。青袖指尖只够到鹅尾巴，羽毛炸开。','recoil.py'],
 [807,810,'冲出画面','鹅从镜头前面擦过去。','ending.py'],
 [816,825,'菜市场','手绘片名和一毛钱的价签。','masthead.py'],
 [835,841,'连价签也要','最后一声鹅叫。','ending.py'],
]
def make(out):
 out=Path(out)
 source=out/f'{TITLE}_轻量版.mp4'
 clip=cv2.VideoCapture(str(source))
 shots=[]
 try:
  if not clip.isOpened():raise OSError(source)
  if int(clip.get(cv2.CAP_PROP_FRAME_COUNT))!=TOTAL or abs(clip.get(cv2.CAP_PROP_FPS)-FPS)>.001:
   raise ValueError(f'请使用720p 成片，应为 {TOTAL} 帧、每秒 {FPS} 帧')
  for index,e in enumerate(scenes):
   stop=scenes[index+1][0] if index+1<len(scenes) else TOTAL
   if not e[0]<=e[1]<stop:raise ValueError(e)
   clip.set(cv2.CAP_PROP_POS_FRAMES,e[1])
   ok,p=clip.read()
   if not ok:raise OSError(f'无法读取第 {e[1]} 帧')
   image=cv2.resize(p,(192,108),interpolation=cv2.INTER_AREA)
   ok,jpg=cv2.imencode('.jpg',image,[cv2.IMWRITE_JPEG_QUALITY,84])
   if not ok:raise OSError(f'无法生成第 {e[1]} 帧缩略图')
   shots.append([*e,'data:image/jpeg;base64,'+b64encode(jpg).decode()])
 finally:
  clip.release()
 page=Path(__file__).with_name('review.html').read_text('utf-8-sig')
 page=page.replace('/*SCENES*/[]',json.dumps(shots,ensure_ascii=False))
 page=page.replace('FILM_DATA',b64encode(source.read_bytes()).decode())
 (out/f'{TITLE}_逐帧审片.html').write_text(page,'utf8')
if __name__=='__main__':make(Path(sys.argv[1]))
