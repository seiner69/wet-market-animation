"""菜市场 · original score and synchronized object sounds
Run python music.py from this folder to synthesize market.wav.
All cue times are absolute frames (24 fps), with optional sub-frame offsets.
"""
import os
os.environ['OPENBLAS_NUM_THREADS']='1'
os.environ['OMP_NUM_THREADS']='1'
from instruments import *

def b(f):return f/12
def note(f,m,d,g=.25,p=.18,v=0,j=0):
    suona(b(f),m,b(d),g,p,v,j,m<66)
def piqi(f,m,d,g=.2,p=-.32,bend=0):
    pipa(b(f),m,b(d),g,p,bend)
def call(at,beat,events,pan=.21,strength=1):
    # Call/response on a D gong pentatonic with ornamental crushed notes.
    for k,e in enumerate(events):
        pos,m,d=e[:3]
        trill=e[3] if len(e)>3 else 0
        bend=e[4] if len(e)>4 else 0
        n=at+pos*beat
        note(n,m,d*beat,.272*strength*(1.045 if not pos%1 else .89),pan,trill,bend)
        if d>.72:
            piqi(n+.12,m-12,d*beat,.191*strength,-pan*1.8)
        if d>1.19:
            glass(b(n),m-12,.074*strength,-.46,b(d*beat*1.4),.47)
def chords(f,m,d,g=.21,p=.5,slide=0):
    """Twin distorted guitar downstrokes through a low-passed cabinet."""
    t=clock(d/24+.025);u=t/t[-1]
    for side in (-1,1):
        y=0
        for k,delta in enumerate((0,7,12)):
            n=m+delta+.064*side+.22*np.exp(-t*32)+.06*np.sin(29*t+side*k)
            ph=phase(hz(n+slide*S((u-.66)*3)))
            y+=np.exp(-(k+1)*t*1.11)*(np.sin(ph+.11*k)+.44*np.cos(2*ph)+.19*np.sin(4*ph+.31*k))
        y+=.5*noise(t,820,3220)*np.exp(-t*69)
        z=filt(np.tanh(y*1.62),(129,3890),'bandpass')
        z+=.35*filt(z,(614,1740),'bandpass')
        z*=env(t,.0018,min(.067,.28*t[-1]))
        play(music,b(f+.18*side),z,.77*g,p*side,.247,.097)
def opera(f,h,seq,g=.89,p=.24):
    # Peking-opera percussion syllables, freely syncopated against the bass.
    for j,c in enumerate(seq):
        u=b(f+j*h)
        if c=='仓':
            gong(u,g*.86,-p)
            gongdrum(u,g*.88)
            cymbal(u,g*.62,p)
        if c=='台':gong(u,g*.91,p,True)
        if c=='才':
            cymbal(u,g*.79,p)
            bangu(u,g*.51,-p,1)
        if c in '撕七':
            hat(u,.8*g,-p,1.3)
            bangu(u,.83*g,p,4)
        if c in '大扎':
            bangu(u,g,-p,-2)
            if c=='大':tom(u,52,.7*g,p)
        if c in '得':
            bangu(u,g*.91,p,2)
            bangu(u+.068,g*.667,-p,5)
        if c=='冬':gongdrum(u,g,p)
def groove(f,div,root,j,a=.83):
    # Fills and ghost notes use delays of two to six milliseconds.
    pats=[(0,.75,1.5,2,2.75,3.5),(0,.5,1.75,2.25,3.5),(0,.75,1.25,2.5,2.75),(0,.5,1.5,2,3.25,3.75)]
    for k in pats[j%4]:
        st=b(f+div*k);accent=1 if k==int(k) else .78+.068*np.sin(19*k)
        kick(st,a*accent,.87 if k%1 else 1)
    for k in (1,3):
        st=b(f+div*k+.13)
        crack(st,a*1.08,-.12,n=-1+j%3)
        if j%2 or k==3:tom(st+.019,56,.44,.35)
    for i in range(16):
        if i%2 and i not in [(j+7)%16,13,15]:continue
        n=f+div*i/4
        hat(b(n+.093*(i%4)),a*[.65,.24,.88,.29][i%4],.41*(-1)**(i//2),1.76 if i==14 else .81)
    for i in (1.75,3.75):
        if j%3==1 or i<2:crack(b(f+i*div-.04),a*.23,.37,7,.5)
    p=[(0,root,1,root+7),(1.48,root+12,.42,root),(2,root,1.22,root-3),(3.4,root+7,.61,root)]
    if j%2:p=[(0,root,.49,None),(.5,root+12,1,root),(1.73,root,.41,None),(2.15,root+7,1,root),(3.42,root,.52,root+5)]
    for k,m,d,v in p:reese(b(f+k*div),m,b(div*d),.522*a,v,1.24)
    for k in (0,1.5,2.75):
        chords(f+div*k,root+12,div*(.73 if k==0 else .43),.27*a,.64,-2 if j==3 and k==2.75 else 0)
def rush(f,t,p,g=.31):
    woosh(b(f),b(t),g,p,True)
def trem(f,end,m,g=.21):
    j=0
    while f<end:
        piqi(f,m,2.7,g*(.97+.163*np.cos(j*1.45)),.28*(-1)**j,.44)
        f+=1.364
        j+=1

def horncall(f,d,p,g,m=65,down=0):
    """Anserine double reed. Modulated air supply, upper partials and an off-axis echo."""
    t=clock(d/24);u=t/t[-1]
    curve=path(u,(0,-6.4),(.08,-2),(.135,.31),(.27,1.23),(.52,.24),(.78,-1.1),(1,-7.5))
    fr=hz(m+curve+down*u+.2*noise(t,6,39)+.143*np.sin(t*153))
    ph=phase(fr)
    y=0
    for j in range(1,27):
        a=.32+1.54*np.exp(-.5*((j*fr-743)/217)**2)+1.82*np.exp(-.5*((j*fr-1484)/279)**2)+.78*np.exp(-.5*((j*fr-2291)/481)**2)
        y+=a/j**.78*np.sin(ph*j+.21*j+.42*np.sin(.5*ph)+.11*np.cos(49*t))
    y+=.11*noise(t,766,4421)
    y+=.37*np.sin(ph*.498)*S((u-.57)/.16)
    y=filt(np.tanh(y*1.29),(188,3930),'bandpass')*(.81+.15*np.sin(T*39*t))
    y*=env(t,.018,t[-1]*.29)*(.91+.13*np.sin(u*11))
    play(objects,b(f),y,g*.61,p,.344,.187)
    play(acts,b(f+1.49),filt(y,1540),g*.131,-p,.43,.33)
def till(f,g):
    # Scale relay and two different piezo tones echo the principal theme.
    knock(f,0,.68*g,True,True)
    for n,m,d in ((f+.06,86,2.1),(f+2.11,93,2.93)):
        t=clock(d/FPS)
        ph=T*t*hz(m)
        y=(np.sin(ph)+.16*np.sin(3*ph))*env(t,.0014,.027)
        play(objects,b(n),y,.32*g,.08,.52,.19)
    ring(f+.25,hz(86),-.08,.39*g)
    glass(b(f+2.36),81,.167*g,.134,.89,.267)
def spray(f,d,p,g):
    # Jet, close foam, then individual resonant droplets.
    t=clock(d/24);u=t/t[-1]
    x=(noise(t,152,931)+.81*noise(t,1680,3910)+.42*noise(t,3300,10864))
    x*=env(t,.009,t[-1]*.78)*(.83+.19*noise(t,31,120))*np.exp(-1.6*u)
    play(objects,b(f),np.tanh(x),g*.45,p,.42,.18)
    for i in range(int(26+d*1.3)):
        t=clock(r.uniform(.029,.098));u=t/t[-1]
        y=phase(r.uniform(365,2404)*(.49+1.3*S(u*1.4)))
        y=(np.sin(y)+.27*np.sin(y*2.3)+.49*noise(t,441,5090)*np.exp(-t*189))
        y*=env(t,.001,.015)*np.exp(-u*3.8)
        dt=r.uniform(.0,d)
        play(objects,b(f+dt),y,.15*g*np.exp(-dt/d),r.uniform(-.91,.91),.39,.2)
def rustle(f,d,p,g):
    t=clock(d/24)
    y=(noise(t,674,3431)*.52+noise(t,2374,8894)*.75+noise(t,7500,11426)*.38)
    y*=np.clip(.5+.51*noise(t,21,64),0,1)*np.clip(.57+.45*noise(t,40,158),.12,1)*env(t,.026,.062)
    play(acts,b(f),filt(y,8602),g*.35,p,.46,.15)
    for _ in range(13):
        z=clock(.051)
        x=noise(z,832,9330)*np.exp(-z*193)*env(z,.001,.02)
        play(objects,b(f+r.random()*d),x,.23*g,p,.29,.14)
def egg(f,g,p):
    t=clock(.14)
    y=np.sin(phase(420+261*np.exp(-t*110)))+.43*np.sin(T*t*1382)
    y+=.54*noise(t,394,1420)+.17*noise(t,1683,6102)
    play(objects,b(f),np.tanh(1.4*y)*np.exp(-t*53)*env(t,.0008,.032),.58*g,p,.335,.19)
    for j in range(6):
        t=clock(.042)
        y=noise(t,1233,6080)+.352*np.sin(T*t*971)
        play(objects,b(f+r.uniform(.14,.94)),y*np.exp(-t*145)*env(t,.00046,.014),.166*g,p,.32,.072)
def wash(f,d,g,p=.63):
    t=clock(d/24);u=t/t[-1]
    y=noise(t,93,317)+.52*noise(t,459,1298)+.19*noise(t,1586,4700)
    y*=env(t,.072,min(t[-1]*.49,.292))*(.53+.29*np.sin(46*t)+.1*noise(t,13,91))
    play(acts,b(f),np.tanh(y),g*.23,p*np.sin(T*u),.42,.19)
def coin(f,m,g,p):
    ring(f,hz(m),p,g)
    ring(f+1.11,hz(m+3),-p,g*.37,1)
    t=clock(.613)
    y=sum(np.sin(T*t*hz(m)*d)*np.exp(-t*(5+.8*i))*.58**i for i,d in enumerate((1,1.013,2.01,3.876,5.337)))
    y*=env(t,.001,.076)*(.53+.43*np.sin(phase(12+21*t)))
    play(objects,b(f),y,.21*g,p,.72,.51)
def fracture(f,g,p=.06):
    t=clock(.193)
    y=np.sin(phase(185+1317*np.exp(-t*81)))+.3*np.sin(8151*t)
    y+=.89*noise(t,177,870)+noise(t,869,5630)+.51*noise(t,3426,13200)
    y*=env(t,.0003,.109)*np.exp(-t*47)
    play(objects,b(f),np.tanh(y*1.23),g*.81,p,.38,.24)
    play(objects,b(f+.24),filt(y,1870),g*.42,-p,.36,.3)
    play(objects,b(f+1.76),filt(y,3510),g*.19,-p,.31,.41)
def tension(f,d):
    t=clock(d/24);u=t/t[-1]
    n=path(u,(0,40),(.23,55),(.61,61),(.72,67),(.95,82),(1,84))
    ph=phase(hz(n+.68*np.cos(64*t)+.083*noise(t,8,41)))
    y=np.sin(ph+.87*np.sin(ph*2))+np.sin(ph*3.009)*.24+.28*noise(t,420,2478)
    y*=env(t,.047,.035)*(.42+.44*u+.21*np.sin(phase(30+60*u)))
    play(objects,b(f),np.tanh(y),.112,.29*np.sin(u*13),.42,.18)
    for fi in [1,4.5,9,13,16,18,19,20.5]:
        lacquer(f+fi,.33*cosine(fi),.48)
def cosine(i):return np.cos(i*.674)


def market():
    # Pre-dawn pulse. A scale relay, two bright piezo notes, a tricycle at a distance.
    till(.0,1.39)
    for f,p in [(0.75,-.67),(6.65,.73)]:
        glass(b(f),86,.134,p,.75,.63)
        piqi(f,62,11,.25,p)
        ring(f+1,hz(81),p,.173)
        piqi(f+3.4,69,5,.233,-p,.7)
    pizz(0,38,.59,1.)
    tom(0,43,.83,-.08)
    cymbal(b(.22),.52,.23)
    for j,(f,p) in enumerate(((12,-.56),(24,.56))):
        rush(f-1.35,8,-p,.47)
        plummet(f,.84,p)
        bob(b(f+.61),.88,p,436+149*j)
        bangu(b(f+.24),1.1,p,j*4-3)
        note(f,74+7*j,7,.274,p*.46,j*.81,1.65-6.7*j)
        piqi(f,62+7*j,8,.21,-p)
        for h in [6,9]:
            bangu(b(f+h),.84,p*(-1)**h,h)
    # The split screen is scored as two soloists, each with a different stereo image.
    gong(b(23.93),.98,.32,True)
    chords(24,47,6,.21)
    rush(34,7,.31,.39)
    kick(b(35),.87)
    scratch(b(34.36),b(9),.229,.37)
    reese(b(35),35,b(10),.56,29)
    opera(35,2.125,'仓—大得扎七',.82)
    trem(35,47,71,.19)
    for f,m,p in ((48,71,-.56),(62,76,.56)):
        rush(f-.5,6.5,-p,.42)
        palm(f,1.04,p,'lacquer')
        kick(b(f),.79)
        tik(b(f+.29),1.05,p,3)
        gongdrum(b(f),.79,p)
        chords(f,m-24,7,.21,.64,-2)
        note(f,m,7.1,.31,p*.65,.64,-.5)
        for i,d in enumerate([.03,3.4,8.3,10.1]):
            piqi(f+d,m+[-12,-5,0,2][i],4,.184,-p)
            if i>1:bangu(b(f+d),.88,p,4-i)
    for f,m,p in ((74,81,-.46),(88,86,.46)):
        ring(f,hz(m+12),p,.437)
        coin(f+.61,m+12,.423,-p)
        rush(f-.4,6,p,.31)
        gong(b(f),.91,p,f<80)
        slam(b(f),.827)
        note(f,m,4.5,.25,p,.63,-2)
    for i in range(10):
        p=(-1)**i*.53
        f=75+1.83*i
        bangu(b(f),.491+.043*i,p,i%3-2)
        piqi(f,62+(0,4,7,9,12)[i%5],3,.116,p)
    # One full beat of air before the goose wanders through.
    whine(b(88),.56,.167,183,942,3)
    opera(96,3.6,'仓——七得—',.93)
    kick(b(96))
    reese(b(96),35,b(11),.52,28)
    piqi(96,47,13,.29,.19)
    for f in (103,112,121,128):
        pizz(b(f),47 if f!=128 else 42,.44,.49,-.08)
    call(98,4.5,[(0,71,1.14,.7), (1.35,69,.74), (2.19,66,.68), (2.97,62,.74,0,-5)],-.11,.86)
    for i,f in enumerate([105,111,118,124]):
        p=.33*(-1)**i
        bob(b(f),.49,p,231,True)
        step(b(f),.37,p)
    horncall(116.86,7.5,.0,.786,64,-1.55)
    tic=[(126,54),(127.36,52),(128.44,50),(129.51,46),(130.41,43),(131.24,40)]
    for f,m in tic:tom(b(f),m,.651,(m-46)*.058)
    trem(125,132,69,.172)
    # Two kicks into the wet street, the splash spans the cut to the tracking shot.
    for i,(f,p) in enumerate([(132,-.48),(150,.48)]):
        rush(f+1.78,10,-p,.37)
        opera(f,2.25,'大—七七仓—得七',.83,p)
        note(f,71+3*i,4.5,.256,p*.64,.71)
        piqi(f+4.52,66+3*i,4,.19,-p)
        kick(b(f+7.43),.994)
        plummet(f+7.4,.71,p)
        breathe(f+7.46,1.4,4,.44)
        spray(f+7.46,11,p,.62)
        cymbal(b(f+7.53),.74,-p)
        reese(b(f+7.61),[35,38][i],.78,.563,35+7*i)
        chords(f+7.39,47+3*i,8.38,.296)
        squeak(b(f+10.25),.513,.66,p)
        rush(f+15,7.82,p,.512)

def run():
    for i,f in enumerate((168,204)):
        groove(f,9,(35,38)[i],i,.94)
        opera(f,2.25,['仓——扎七—台—才—七得扎七—台','大—得—仓—台—大—七七台得扎七'][i],.73,.38*(-1)**i)
    call(168,9,[
        (0,71,.39,.7),(.5,74,.46),(1,78,.86,.68),(2,81,.36),
        (2.5,78,.35),(3,76,.36),(3.5,74,.47),(4,69,1.14,.7),(5.25,66,.21),
        (5.5,69,.44),(6,71,.82),(7,74,.37),(7.5,76,.42,0,1.98)],.19)
    for i in range(15):
        pitch=(59,62,66,69,71,69,66,62,54,57,62,66,69,66,62,57)[i]
        piqi(168+i*4.5,pitch,5.62,.202,-.43,1.18 if i%7==1 else 0)
    for j in range(12):
        for k in range(2):
            f=168+6*j+2.63*k
            p=(-1)**(k+1)*.42
            step(b(f),.75 if j%3==0 else .56,p,j%4==1)
            if j%4==1:rustle(f-1.49,4,p,.54)
    rush(175,7,.67,.36)
    wash(170,21,.56)
    rush(191.33,14,-.87,.69)
    breathe(192,2,6,.48)
    palm(192,.89,.27)
    rebound(192,4.8,.73,.42,51)
    scratch(b(193),b(7),.188,.63)
    squeak(b(202),b(5),.61,-.5)
    rush(215.2,10,.67,.38)
    palm(216,1.19,-.16,'tile')
    plummet(216,.93,.07)
    breathe(216,1.7,5,.62)
    for f in (216.4,218.46,221.4):egg(f,.72,.45)
    rebound(216.25,7,.91,-.31,60,True)
    gong(b(216.7),.71,-.3)
    rush(230,14,-.71,.61)
    whine(b(231),b(9),.149,870,82)
    # Fish counter: straight sixteenths break into a three-against-two fill.
    for i,f in enumerate((240,272,304)):
        groove(f,8,(40,42,35)[i],2+i,.91)
        opera(f,2,[
            '仓—扎才得—台—才七七—扎七——','七—七七冬—才七仓—得七台才台—','仓——台大—台—扎得扎得扎得才七'
        ][i],.754,-.36*(-1)**i)
    call(240,8,[
        (0,76,1.31,1,-1.5),(1.5,74,.42),(2,71,.41),(2.5,69,.44),
        (3,66,.41),(3.5,69,.41),(4,71,.91,.8),(5,74,.66),(5.75,76,.19),
        (6,78,1.44,.43,2.86),(7.5,81,.43),(8,83,.82,.32),
        (9,81,.41),(9.5,78,.39),(10,76,.43),(10.5,74,.43),(11,71,.79,.61,-5)],-.17,.98)
    for i in range(24):
        n=240+i*4
        k=(0,7,12,14,16,14,12,7)[i%8]+(52,54,47)[i//8]
        piqi(n,k,4.85,.19,.43)
    for i,f in enumerate([241.25,258,275]):
        p=(-.41,.49,-.25)[i]
        breathe(f,1.8,5,.56)
        plummet(f,.86,p,i==0)
        spray(f,18 if not i else 11,p,.37)
        bob(b(f+1.88),.65,-p,284)
        rush(f+3,9,p,.36)
        for j in range(5):
            n=f+1.63+j*1.64
            ring(n,hz(86+(j%5)*2),.61*np.sin(n),.146+.086*np.cos(j),1)
    wash(245,36,.82)
    for j in range(9):
        n=256+2.67*j
        tom(b(n),54-j*2,.532,.53*np.sin(j))
    # Short eggshell transients, then a very thin film pulled taut.
    for j,f in enumerate([288.68,294.4,299.78,303.68,310.58,314.83,320.44,324.83,328.8]):
        p=(-1)**j*.68
        egg(f,1.29 if j%3==0 else .73,p)
        bob(b(f+.17),.66,p,430+180*np.sin(j*3.92),j%3==0)
        if j in (0,4,6):
            breathe(f,1.29,4,.49)
            rush(f-1,7,p,.33)
    palm(300.28,.947,-.08,'cloth')
    rebound(301,5.4,1.17,.21,66)
    squeak(b(303.46),b(5.26),.716,-.12)
    rustle(310,14,-.55,.86)
    rustle(319,15,.45,1.16)
    rustle(325,9,-.55,.89)
    wash(329,11,.76)
    # Final lunge, faster than the pulse, cut off on the impact.
    for i,f in enumerate((336,360)):
        groove(f,6,(35,42)[i],3-i,.89)
        opera(f,2,'仓—得七七台大得才七七台' if not i else '大得扎七台—七才扎得仓',.774)
    call(336,6,[(0,71,.46),( .5,74,.41),(1,78,.73,.66),(2,81,.9),
                (3,83,1.5,.8,-2),(4.5,78,.44),(5,81,.74),(6,86,.99,.6,-4)],.13,1.11)
    rush(336,12,.85,.612)
    for i in range(9):piqi(336+3*i,[59,62,66,69,71,74,78,81,83][i],5,.203,-.4)
    whine(b(348),b(17.6),.177,88,673,10)
    rush(354,10,-.65,.51)
    palm(357,.64,-.54,'steel')
    palm(362,.72,.54,'steel')
    plummet(365.86,1.14,0,True)
    breathe(366,2.3,7.54,.751)
    palm(366.23,.92,.31,'lacquer')
    spray(366,12,-.51,.29)
    for i in range(6):
        f=366.75+r.uniform(.0,9)
        p=r.uniform(-.8,.8)
        knock(f,p,.37,True)
        egg(f+.61,.35,-p)
        lacquer(f+1.2,-p,.39)
    for j,m in enumerate((69,71,74,76,78,81,83,86)):
        piqi(370+j*1.3,m,2.74,.225,.71*(-1)**j)
    rush(379,12,.72,.59)
    plummet(380,.77,0)
    slam(b(380),.66,True)
    cymbal(b(380),1.11)
    whine(b(380),b(4),.244,1255,31)
    gong(b(380),1.16,-.13)


def bubble(f,p,m,g=.2):
    t=clock(.654)
    z=phase(hz(m)*(1+.19*np.sin(19*t))*np.exp(-.41*t))
    y=(np.sin(z)+.43*np.sin(2.343*z)+.28*np.sin(z*4.63))*np.exp(-t*4.11)*env(t,.071,.28)
    play(objects,b(f),y,g,p,.32,.65)
    play(objects,b(f+6.1),filt(y,2060),g*.28,-p,.48,.71)
def weightless():
    # The action freezes halfway through a reed note.
    t=clock(4.93)
    u=t/t[-1]
    x=np.sin(phase(47+13*np.cos(1.73*t)))+.56*np.sin(phase(97+10*np.sin(2.83*t)))
    y=filt(noise(t,95,630),(41,813),'bandpass')
    y*=.187+.057*np.sin(t*9)
    play(acts,b(384),(.73*x+y)*env(t,.41,.489),.133,.16*np.sin(4*t),.317,.57)
    for i,m in enumerate((59,66,71,74,78)):
        h=hz(m)
        y=np.sin(T*t*h*(1+.00041*np.cos(t*i*.23))+.29*np.sin(t*11))
        y+=.265*np.sin(T*t*h*2.01+.11*np.cos(t*27))
        y*=env(t,.89+.31*i,.92)*(.55+.41*np.sin(t*(3.74-.25*i)))
        play(music,b(384),y,.043,.29*(-1)**i,.611,.711)
    # Bell particles pass from the vegetable stalls to the camera.
    for j,(f,m,p) in enumerate([(393,83,-.54),(408,81,.35),(420,78,-.39),(432,74,.53),(445,71,.66),(457,69,-.52),(469,66,.43),(485,59,-.37)]):
        glass(b(f),m,.102+(.018 if j%2==0 else 0),p,2.92,.71)
        glass(b(f+4.38),m+12,.026,-p,1.86,.72)
        if j%2==0:
            t=clock(1.13)
            y=np.sin(phase(hz(m+.132*np.cos(t*19))))+.44*np.sin(phase(hz(m+19.08+.137*np.cos(t*22))))
            y*=env(t,.94,.13)
            play(music,b(f-10),y,.061,-p,.74,.82)
    for f in (389,414,463):heartbeat(b(f),.41)
    for f,p in [(420,.64),(445,-.78),(469,.63)]:
        rush(f,19,p,.131)
        wash(f-9,17,.34,-p)
    coin(396.7,89,.335,-.61)
    coin(399.4,86,.204,.46)
    coin(403.1,90,.119,-.31)
    bubble(408,-.67,65,.153)
    bubble(420,.67,50,.215)
    for i in range(7):
        m=(84,86,90,93,95,90,86)[i]
        n=429+i*1.863
        ring(n,hz(m),.61*np.sin(n),.081+.049*np.cos(i*.79))
    rustle(438,17,.64,.244)
    egg(432,.34,.47)
    bubble(448,.23,73,.13)
    coin(460.1,84,.337,.62)
    bubble(468,-.4,57,.164)
    spray(471,9,-.34,.28)
    piqi(480,47,19,.161,.37)
    trem(485,498,59,.098)
    for i in range(8):
        f=485+2.54*i-.124*i**2
        bangu(b(f),.17+i*.056,.39*(-1)**i,1.3*i-3)
    whine(b(487),b(15.7),.149,92,1174)
    rush(497.9,15,-.85,.546)
    scratch(b(498),b(6.7),.233,.48,1)
def fight():
    # Accelerando leads to a compact roll, then the hands clap shut.
    gong(b(504),1.081,.31)
    kick(b(504),.94)
    wash(504,24,.81)
    for i in range(6):
        f=504+i*4
        m=(59,62,66,69,71,74)[i]
        piqi(f,m,5.8,.228,-.43)
        tom(b(f),42+2*i,.61,.4*(-1)**i)
        bangu(b(f+2),.72,.23*(-1)**i,i)
        if i in (0,2,4):
            reese(b(f),35+i,b(7),.468,40+i)
            chords(f,47+i,5,.237)
            kick(b(f),.77)
    call(504,8,[(0,66,.86,.65),(1,69,.37),(1.5,71,.38),(2,74,.66,.23,2.64)],.14)
    rush(515.7,8,.58,.31)
    rustle(518,13,-.4,.77)
    rush(526.49,9,-.83,.52)
    breathe(528,1.28,5,.58)
    for p in (-.29,.29):palm(528+.19*p,.89,p,'cloth')
    plummet(528,1.19,0)
    egg(528.6,.61,0)
    for i,f in enumerate((528,548,568,588)):
        p=(-.09,-.56,.56,.08)[i]
        m=(35,38,40,42)[i]
        if i<3:
            opera(f,2.5,['仓—七七才大扎得','仓—七台冬—扎七','仓七七得台才台得'][i],.87,p*.53)
        else:opera(f,2.2,'仓七七得冬冬扎',.899,-.39)
        kick(b(f),.95)
        reese(b(f),m,b(7.34),.53,47+i)
        chords(f,m+12,5,.23)
        if i<3:
            piqi(f+5,m+24,4,.216,p)
            bangu(b(f+5.1),.88,-p,-3)
            kick(b(f+7.5),.71)
            crack(b(f+10),.88,-.06)
            reese(b(f+10),m+7,b(7.52),.53,m)
            piqi(f+12.5,m+19,4,.204,p)
            piqi(f+15,m+24,5,.23,-p)
            hat(b(f+12.52),.91,.42,1.64)
        if i:
            breathe(f,1.33,5,.48)
            rush(f-1.4,10,p if i<3 else -.82,.23)
            palm(f,.47,p,'lacquer')
            rebound(f+.37,6.7,1.044,p,56+3.11*i,i==2)
            rustle(f-1.6,7,p,.82)
            squeak(b(f+2.4),b(5.34),.612,-p)
            egg(f+.87,.81,-p)
        for j in range(3):ring(f+1+j*3.38,hz(m+48+j*3),.64*(-1)**j,.104,1)
    call(528,10,[(0,71,.4),(.5,74,.34),(1,78,.78,.73,-4)],-.13,1.07)
    call(548,10,[(0,69,.43),(.5,74,.39),(1,78,.82,.52,-2)],-.54,1.1)
    call(568,10,[(0,71,.42),(.5,76,.4),(1,81,.8,.76,1.72)],.54,1.1)
    call(588,7,[(0,83,1.66,1.01,3.05)],-.08,1.09)
    rush(591,19,.89,.37)
    for j in range(7):
        tom(b(588+j*2),59-3*j,.8,.61*np.cos(1.4*j))
    trem(590,602,83,.162)
    scratch(b(597.61),.394,.214,.42)
    tension(602,22.3)
    rustle(605,14,.54,.395)
    for f in [603.13,611.63,617.93,621.3]:
        knock(f,-.39,.372)
    # The paper band gives way after a little pocket of absolute quiet.
    fracture(626,.64)
    palm(626.15,.38,-.26,'lacquer')
    plummet(626.13,1.17)
    kick(b(626),1.)
    gong(b(626),.958,-.31)
    chords(626,47,7,.33,.66,-2.31)
    rustle(626,13,.4,.64)
    rustle(627,9,-.53,.82)
    for i in range(3):
        p=r.uniform(-.86,.86)
        egg(627.52+i*1.86,.18,p)
        ring(628.37+i*1.3,hz(83+i),p,.082,1)
    rebound(627,8.1,.48,-.34,57)
    rush(638,10,.38,.542)
    whine(b(632.2),.878,.093,178,1311)
    piqi(638,74,7,.231,-.4,1.53)
    note(638,81,7,.292,.3,.53,3.67)
def release():
    # The opponents tumble off screen. One unaccompanied vegetable falls.
    for i,p in enumerate((-.65,.65)):
        f=654+2.6*i
        rush(f-1.64,9,p,.419)
        palm(f,.43,p,'tile')
        step(b(f+.83),.63,p,True)
        egg(f+1,.48,p)
        plummet(f+.34,.49,p)
        gong(b(f+.023),.67,p,True)
        for j in range(2):knock(f+j*2.08,p,.27*(1-j*.48),j%2)
    kick(b(648),.81)
    note(648,74,8,.241,.23,.38,-9)
    chords(648,50,7.4,.274,-.39,-7)
    for i,f in enumerate((657,663,668,673,678,683,686,689)):
        piqi(f,(86,83,81,78,76,74,71,69)[i],5,.177,-.52+.141*i)
        if i%2==1:tik(b(f),.55,.24,-i*2)
    t=clock(1.185);u=t/t[-1]
    y=np.sin(phase(171+1415*(1-u)**.71+48*np.cos(t*35)))+.127*noise(t,1067,4840)
    play(acts,b(664),y*env(t,.167,.179)*(.74+.13*np.sin(57*t)),.127,.46*np.sin(u*7.4),.38,.22)
    rustle(670,13,.33,.64)
    rush(673,9,-.71,.251)
    rustle(686,14,-.27,.62)
    palm(693,1.16,.0,'steel')
    knock(693.28,-.26,.79,True,True)
    rebound(693.35,7.18,.919,.11,57)
    gongdrum(b(693),.71,.06)
    for i,f in enumerate((696,699.74,702.72)):
        ring(f,hz(74+i*4),.29,.27*(1-.3*i),1)
        palm(f,.45*(1-.28*i),-.2,'steel')
    till(706,1.05)
    # No dialogue. Tiny footfalls, a beak, and one isolated jaw drop.
    for j,f in enumerate((715.4,718.64,721.22)):
        p=.61-.113*j
        step(b(f),.264,p)
        pizz(b(f),[55,54,50][j],.229,.53,p)
    rush(728,5.5,-.61,.283)
    lacquer(729,.19,1.31)
    knock(729.15,.04,.79,False,True)
    rustle(729,7.1,.34,1.26)
    bob(b(729.43),.91,.38,505)
    ring(729.94,hz(85),.39,.34,1)
    horncall(734.06,5.09,.38,.61,70,-3.4)
    rush(743,5.59,-.61,.326)
    for i,p in enumerate((-.48,.48)):
        f=744+.71*i
        palm(f,.87,p)
        rebound(f,6,.91,p,60-7*i,True)
        gong(b(f),.77,p,not i)
        pizz(b(f),40+2*i,.49,.61,p)
    for j in range(6):
        bangu(b(750+j*.97),.52+j*.079,(-1)**j*.4,3-j)
    rush(755.32,6,.81,.481)
    # Chase reprise in double time. The goose now interrupts the horn phrase.
    for i in range(2):
        f=756+30*i
        groove(f,7.5,(35,38)[i],3-i,.945)
        opera(f,1.875,('仓—七七大—台—才七七得台—扎七','仓—七台大得扎七冬才七才大得扎七')[i],.79,.28*(-1)**i)
    call(756,7.5,[(0,71,.42),(.5,74,.43),(1,78,.92,.69),
        (2,81,.39),(2.5,78,.3),(3,76,.44),(3.5,74,.34),
        (4,69,.77,.74),(5,74,.86),(6,78,.51),(6.5,81,.41),
        (7,83,.77,.91,2.61)],.21,1.076)
    for j in range(16):
        n=756+3.75*j
        piqi(n,[59,62,66,69,71,69,66,62][j%8],4.5,.212,-.43)
        step(b(n),.53,.47*(-1)**j)
        if j%2==1:rustle(n,4,.4*float(np.cos(j)),.53)
    for f,p,m in ((760,.31,65),(771,.08,70),(790,-.29,67),(801,-.23,65)):
        breathe(f,1,7.18,.33)
        horncall(f,6.53,p,.83,m)
    rush(771,11,.82,.437)
    splash=792
    spray(splash,10,-.51,.66)
    rush(802.88,10,.55,.308)
    for i in range(6):
        tom(b(806+i*1.61),56-3*i,.84,.49*(-1)**i)
    rush(814.48,10,-.63,.47)
    # Title lives for two full seconds. Bell, octave strum, final answering honk.
    breathe(816,1.4,5,.42)
    plummet(816,1.21,.0,True)
    gong(b(816),1.32,-.15)
    gongdrum(b(816),1.04)
    cymbal(b(816),1.15,.47)
    kick(b(816),1.01)
    reese(b(816),38,b(13),.59,38)
    chords(816,50,12,.318,.6,-.67)
    note(816,86,10,.28,.19,.75,-2)
    for j,m in enumerate((50,57,62,66,69,74,81)):
        piqi(816+j*.46,m,14,.193,-.61+j*.2)
        if j%2:glass(b(816+j*.28),m+12,.099,.41,2.24,.69)
    horncall(840,8.1,.16,.881,66,-2.66)
    bob(b(842.16),.421,-.24,176,True)
    ring(843.34,hz(86),-.36,.141)
    piqi(845.4,62,9.5,.11,-.21)




def master():
    from mixstage import master as print_bus
    print_bus(stems=os.environ.get("MARKET_STEMS"))

def contacts():
    # Follow the moving props in the stereo image. Keep the pre-tear pause.
    bob(b(420.2),.49,.42,375,True)
    egg(432.72,.36,.33)
    rustle(432.1,4.1,.32,.53)
    bob(b(433.2),.62,.25,299,False)
    palm(445,.52,-.7,'cloth')
    knock(445.27,-.6,.35)
    bob(b(445.57),.42,-.64,258,True)
    for f,p in [(469,.62),(507,-.7)]:
        rush(f-5.5,9,p,.17)
        rustle(f-2.6,5,p,.41)
    for f,p in [(539,-.67),(558.8,.65)]:
        rebound(f-.6,6.7,.34,p,48,True)
        rustle(f+1,7,p,.37)
    for f,p in [(583,-.53),(592,.48)]:
        rush(f-4.2,7.2,p,.14)
        woosh(b(f-2.5),b(4.4),.17,-p,False)
    for f,p in [(654,-.86),(656.6,.86)]:
        knock(f,p,.41)
        rustle(f,6,p,.71)

if __name__=='__main__':
    import time
    start=time.monotonic()
    for fun in (market,run,weightless,fight,release,contacts,master):
        fun()
        print(fun.__name__,round(time.monotonic()-start,2),'s',flush=True)
