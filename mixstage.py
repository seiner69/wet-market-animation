"""Stereo score and effects premix. Frame zero is the first video frame."""
from pathlib import Path
import os, numpy as np
from scipy import signal,ndimage
import soundfile as sf
from instruments import FS,N,filt,clock,S,loud,ROOT,env,phase,T
import wetfoley, inertia, stallroom
from troupe import Players

F=np.arange(N,dtype='float64')/2000.
def win(start,end,a=2,b=2):
    return S((F-start+a)/a)*S((end+b-F)/b)
def line(*pairs):
    x,y=zip(*pairs)
    return np.interp(F,x,y)
def peak(f,r):
    return np.exp(-((F-f)/r)**2)
def power(x):
    return np.sqrt(np.mean(x*x))
def expavg(x,duration):
    k=np.hanning(round(duration*FS)|1)
    return signal.oaconvolve(x,k/k.sum(),mode='same')
def follow(x,duration):
    return np.sqrt(np.maximum(0,expavg(np.mean(x*x,axis=0),duration)))
def width(x,w,cut=160):
    mid=(x[0]+x[1])*.5
    side=filt((x[0]-x[1])*.5,cut,'highpass')*w
    return np.stack((mid+side,mid-side))
def verb(x,tail,delay,hf,key):
    # A shared acoustic: tiles on the left and an open alley on the right.
    t=clock(tail*1.04)
    rng=np.random.default_rng(key);w=np.zeros((2,N))
    for i in [0,1]:
        z=rng.standard_normal(t.size)
        ir=(z*np.exp(-t*10.7/tail)+filt(z,1640)*np.exp(-t*6.33/tail))*S((t-delay)*38)
        ir*=.634/(np.linalg.norm(ir)+1e-8)
        for dt,g in [(.002,.37),(.012,-.26),(.025,.188),(.047,-.19),(.071,.116),(.105,-.077)]:
            ir[round(FS*(delay+dt+rng.uniform(-.0018,.0022)))]+=g
        src=filt(x[i]*.71+.29*x[1-i],(162,hf),'bandpass')
        w[i]=signal.oaconvolve(src,ir)[:N]
    return w

def wobble():
    """A spring under strain. It rings in answer to the lower and upper tugs."""
    y=np.zeros((2,N))
    for f,pan,base,sgn in [(539.4,-.57,142,-1),(557.65,.6,177,1),(599.3,.06,136,1)]:
        h=round(f*2000)
        t=clock(.38 if f<590 else .25);u=t/t[-1]
        ph=phase(base*2**(sgn*.51*np.sin(u*4.4)+.102*np.sin(T*35*t)))
        a=(np.sin(ph)+.41*np.sin(1.97*ph)+.21*np.sin(2.94*ph+.43))*env(t,.019,.185)
        a*=.63+.33*np.cos(T*19*t)
        for k in [0,1]:y[k,h:h+len(a)]+=.167*np.sqrt(1+pan*(k*2-1))*a
    # A wavering two-string gliss accompanies the flying mouths. A brief
    # downward bend follows each upward one, with a different start per side.
    for f,side,h0,h1,d,amp in [(217,-.45,261,614,6,.161),(247,-.53,493,176,6,.14),(305,.44,189,763,8,.171),(405,.3,552,224,6,.079),(446,-.68,290,97,5,.094),(546.1,.59,189,596,6,.167),(566.4,-.59,237,706,6,.179),(581.6,-.36,552,216,6.4,.186),(589.6,.32,718,201,6.7,.233),(632,.16,247,98,6.8,.15)]:
        t=clock(d/24);u=t/t[-1];n=round(f*2000)
        f0=h0*(h1/h0)**(S(u/.76)-.39*S((u-.81)/.19))
        q=phase(f0*(1+.027*np.sin(t*137)))
        b=np.sin(q+.86*np.sin(q*1.008))+.47*np.sin(q*2.003)+.24*np.sin(q*3.035)
        a=filt(b,2090)*env(t,.021,.076)*(.84+.15*np.sin(t*71))
        for k in (0,1):y[k,n:n+len(a)]+=amp*a*np.sqrt(1+(2*k-1)*side*np.cos(np.pi*u*.67))
    return y

def stage(cache=None):
    # Cache is optional. An ordinary command-line rebuild uses no scratch stems.
    if cache:
        loc=Path(cache)
        read=lambda k:np.load(loc/(k+'.npy'))
        A,W,B,K=map(read,('air','wires','low','drum'))
    else:
        import instruments
        read=lambda k:getattr(instruments,k)
        A,W,B,K=Players().score()
    V,P,L,D,fx,obj,duck,focus=map(read,('lead','music','sub','drums','acts','objects','duck','focus'))
    hit=wetfoley.render();wind=inertia.render();floor=stallroom.render()
    # The long gestures are left to the cloth pass. Retain a short, syncopated
    # low transient and the precise object foley on each contact.
    slow=win(384,501,3,2)
    tight=win(603,625.84,2.15,.5)
    snatch=win(705,747,6,4)
    flight=win(539,599,6,6)
    track=win(174,335,6,5)+win(755,813,4,3)
    orig=fx*(.49-.235*slow-.174*flight-.17*track-.133*win(338,382))
    orig*=1-.4*win(621,633)
    orig+=wobble()
    # Original punched-in sounds represent the comic exaggerations. Separate
    # the foreground prop sounds to keep the texture of each contact audible.
    close=hit*line((0,1.66),(334,1.75),(360,1.91),(380,1.65),(429,1.17),(445,1.25),(514,1.73),(606,1.46),(621,1.64),(626,2.06),(655,1.61),(690,1.58),(735,1.27),(864,1.4))
    wind*=1+.25*win(578,595,2,4)
    wind*=line((0,1.1),(341,1.42),(384,.99),(458,1.18),(507,1.03),(528,1.57),(576,1.38),(603,1.57),(816,1.35))
    scale=win(0,7,1,2)+win(705,710,.65,2)
    goose=sum(win(f,f+d,1,1.6) for f,d in [(116,8),(734,5),(760,5),(771,5),(790,5),(801,5),(840,9)])
    tint=line((0,.70),(8,.53),(135,.54),(186,.49),(240,.35),(257,.375),(306,.45),(356,.43),(375,.32),(398,.49),(459,.5),(509,.54),(531,.39),(572,.47),(602,.47),(614,.59),(622,.47),(626,.41),(653,.42),(677,.5),(693,.47),(707,.55),(735,.52),(780,.45),(806,.4),(817,.46),(839,.61))
    obj=obj*(tint+.25*scale+.25*goose)
    obj-=.135*filt(obj,(2900,5700),'bandpass')
    air=orig+obj+close+wind
    air=filt(air,42,'highpass',2)
    sfx=air+floor*(1.34+.5*win(5,9)+.34*win(681,702))+verb(air,.64,.0117,5930,181)*.213
    sfx+=verb(close+.73*wind+orig,.99,.028,4950,655)*(.066+.28*slow)
    # Drums and plucks advance when there is room. The reed only comes up in
    # answer to the flute; during a contact the two are pulled back together.
    V=V*line((0,.07),(31,.076),(48,.05),(70,.12),(74,.39),(92,.1),(167,.104),(194,.083),(207,.04),(235,.08),(241,.074),(268,.06),(305,.055),(323,.124),(343,.154),(358,.41),(368,.062),(501,.04),(505,.04),(530,.19),(570,.18),(601,.09),(655,.103),(746,.12),(757,.081),(803,.082),(816,.31),(825,.09))
    # Shape the bass speaker cone, leaving the sub mono.
    low=filt(B*.86+L*.221*duck,31,'highpass',3)
    low+=.123*filt(np.tanh(low*2.4),(106,430),'bandpass')
    low*=.78+.22*duck
    skin=K*.788+D*(.438-.111*track-.086*flight-.075*win(337,382))
    skin+=.059*filt(skin,164,'lowpass')
    figures=P*(.235+.44*slow+.12*win(818,862))+W*(.658+.1*snatch)
    voices=A*.904+V
    voices-=.113*filt(voices,(1720,4310),'bandpass')
    linebus=figures+voices
    room=verb(linebus+.51*skin,.88,.014,5560,612)*.38
    room+=verb(linebus+.24*skin,1.93,.029,4630,401)*(.19+.27*slow+.14*win(815,863))
    # Step the band out of the way at key moments with a short lead-in.
    under=np.ones(N)
    for f,bef,after,depth in [(12,1,3,.21),(24,1,3,.24),(105,1.3,4,.23),(139.4,1.24,4,.33),(157.38,1.3,4,.32),(216,1.7,5,.49),(240,.85,4,.37),(301,.93,4,.46),(357,.84,3,.37),(362,.9,2,.41),(366,1.3,6,.51),(420,1.3,5,.24),(432,.84,4,.4),(445,1,5,.43),(528,1.5,5,.51),(548,.81,4,.46),(568,.8,4,.46),(583,1.5,3,.3),(592,1,5,.37),(626,.5,4,.26),(655,2,5,.39),(693,.85,4,.37),(729,1.4,5,.52),(801,1,3,.32),(816,1.7,4,.16)]:
        lo=int((f-bef)*2000);hi=int((f+after)*2000)
        v=F[lo:hi]-f
        under[lo:hi]*=1-depth*S(1+v/bef)*S(1-v/after)
    under*=.73+.27*focus
    under*=1-.22*goose
    gate=1-.91*win(384,386,1.89,9.7)
    gate*=1-.995*tight
    gate*=1-.91*win(705.73,709.8,1.17,5.14)
    moves=(skin+low)*(.57+.43*under)+(linebus+room)*under
    moves*=1-.69*win(0,3.7,.09,1.67)
    moves*=1-.45*win(626,627.22,.12,2.38)
    moves*=1-.18*win(178,194)-.19*win(643,658)
    moves*=1-.26*win(581,583,2.,1.5)-.25*win(591,593,1.9,1.5)
    moves*=gate*line((0,.86),(8,1),(167,.98),(207,1.04),(271,1),(357,.95),(384,.91),(414,.93),(469,1.08),(491,1),(548,1),(593,1.1),(609,.87),(695,.86),(754,1.),(794,1.04),(814,1.),(844,.71))
    return width(moves,1.21,123),width(sfx,1.19,138)


def master(cache=None,stems=None):
    dest=Path(cache) if cache else ROOT
    saved=dest/'stage_dry.npz'
    if cache and saved.exists():
        raw=np.load(saved)
        band,sounds=raw['band'],raw['sounds']
    else:
        band,sounds=stage(cache)
        if cache:np.savez(saved,band=band,sounds=sounds)
    band*=.854
    sounds*=1.03
    for name,tx in [('band',band),('foley',sounds)]:
        print(name,[round(20*np.log10(power(tx[:,a*2000:b*2000])+1e-7)) for a,b in [(0,48),(96,168),(168,240),(240,288),(288,336),(336,384),(384,504),(504,602),(602,626),(626,668),(668,756),(756,816),(816,864)]])
    # The air goes out of the room before the tearing sound. The last bell
    # decays with the picture, leaving a short clean tail for the AAC encoder.
    stop=(1-.99*win(624.25,625.92,.88,.09))*env(F/24,.001,.516)
    stop*=S((863.67-F)/1.17)
    def eq(a):
        a=filt(filt(a,32,'highpass',3),16600)
        a-=.112*filt(a,(318,528),'bandpass')
        a+=.105*filt(a,(5630,13210),'bandpass')
        a-=.068*filt(a,(2020,4380),'bandpass')
        return a*stop
    x=eq(band);y=eq(sounds)
    # Common gain curves preserve linear summation of the exported stems.
    z=x+y
    comp=(1+(follow(z,.231)/.304)**4)**(-.117)
    z*=comp
    peak=np.max(np.abs(z),axis=0)
    soft=(1+(.86*peak)**3)**(-.139)
    gain=comp*soft
    for j in range(3):
        gain*=10**((-14.15-loud((x+y)*gain))/20.)
        top=ndimage.maximum_filter1d(np.max(abs(x+y),axis=0)*gain,size=1251)
        cut=.799/np.maximum(.799,top)
        gain*=np.minimum(1.,expavg(cut,.024))
    mix=(x+y)*gain
    print('LUFS',round(loud(mix),2),'peak',np.max(abs(mix)),'stem peaks',np.max(abs(x*gain)),np.max(abs(y*gain)))
    assert np.max(abs(mix))<.891 and np.max(abs(mix[:,-100:]))<.00001
    sf.write(dest/'market.wav',mix.T,FS,subtype='PCM_24')
    if stems:
        folder=Path(stems);folder.mkdir(exist_ok=True,parents=True)
        for name,a in [('配乐',x),('环境与动作',y)]:
            assert np.max(abs(a*gain))<1.
            sf.write(folder/(name+'.wav'),(a*gain).T,FS,subtype='PCM_24')
