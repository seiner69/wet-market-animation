"""Signal generators and instrument routines for the wet market.
Stereo synthesis library adapted from this series' earlier score.
The library uses half-seconds. The arrangement calls it in 24fps frame time.
"""
import numpy as np
from scipy import signal, ndimage, interpolate
import soundfile as sf
from pathlib import Path

FS, FPS = 48000, 24
N = FS * 36
B = 12/FPS
T = np.pi*2
r = np.random.default_rng(8718021)
drums, sub, music, lead, acts, room, void = [np.zeros((2,N),'f') for _ in range(7)]
duck = np.ones(N,'f')


def clock(d):
    return np.arange(round(d*FS))/FS


def hz(m):
    return 440*np.exp2((m-69)/12)


def S(x):
    z=np.clip(x,0,1)
    return z*z*(3-2*z)


def env(t,attack=.001,release=.02):
    return S(t/attack)*S((t[-1]-t)/release)


def path(u,*nodes):
    a,b=zip(*nodes)
    return interpolate.PchipInterpolator(a,b)(np.clip(u,a[0],a[-1]))


def filt(y,f,mode='lowpass',n=2):
    return signal.sosfilt(signal.butter(n,f,fs=FS,btype=mode,output='sos'),y)


def noise(t,a,b):
    x=filt(r.standard_normal(len(t)),(a,b),'bandpass')
    return x/(1e-9+np.std(x))


def play(bus,b,y,g=.2,p=0,wall=.19,cave=.0):
    i=round(b*24000)
    l=max(0,i)
    h=min(N,i+len(y))
    if l>=h:
        return
    k=slice(l-i,h-i)
    pan=p if np.isscalar(p) else p[k]
    for side,a in enumerate([np.sqrt(1-pan),np.sqrt(1+pan)]):
        out=(y[k]*g*a).astype('f')
        bus[side,l:h]+=out
        if wall:
            room[side,l:h]+=out*wall
        if cave:
            void[side,l:h]+=out*cave


def phase(f):
    return T/FS*np.cumsum(f)


def kick(b,g=1.,length=1.):
    t=clock(.364*length)
    # Beater, shell and sub mic, summed through a single soft knee.
    ph=phase(49+121*np.exp(-t/.023)+34*np.exp(-t/.056)+744*np.exp(-t/.0019))
    core=np.sin(ph)+.37*np.sin(1.764*ph)*np.exp(-t*18)
    y=np.tanh(1.69*core)*np.exp(-9*t/length)
    y+=.59*np.sin(T*(121*t+.24*(1-np.exp(-240*t))))*np.exp(-t*28)
    y+=(.27*noise(t,152,879)+.23*noise(t,1270,5490))*np.exp(-t*121)
    y+=.21*np.cos(T*t*2179)*np.exp(-t*420)
    play(drums,b,y*env(t,.00079,.053),g*.8,0,.115)
    j=round(24000*b)
    pull=.98*min(1,g)*np.exp(-((np.maximum(0,t-.032)/.058)**1.34))*S(t/.003)
    duck[j:j+len(t)]=np.minimum(duck[j:j+len(t)],1-pull)


def crack(b,g=1,p=-.055,n=0,mute=1.):
    t=clock(.318*mute)
    # Tune the drum just above a low G. The rim has a noisy split attack.
    ph=T*hz(55+n)*(t+.007*(1-np.exp(-t/.012))+.0011*(1-np.exp(-t/.0014)))
    top=.93*np.sin(ph)+.38*np.cos(1.59*ph)*np.exp(-t*24)+.22*np.cos(3.16*ph)
    y=top*np.exp(-24*t/mute)+.17*noise(t,183,719)*np.exp(-t*41)
    y+=(.27*noise(t,1050,3500)+.21*noise(t,3690,12900))*np.exp(-t*22/mute)
    y+=.14*np.sin(ph*6.93)*np.exp(-t*31)
    for dt in [.0061,.0134]:
        y+=.32*noise(t,950,7310)*S((t-dt)/.002)*np.exp(-np.maximum(t-dt,0)*48/mute)
    y=np.tanh(1.76*y)*env(t,.00061,.043)
    play(drums,b,y,g*.681,p,.27,.054)
    for i in [-1,1]:
        y=noise(t,1200,8240)*env(t,.003,.061)*np.exp(-t*27/mute)
        play(drums,b+.028+i*.004,y,.088*g,i*.72,.31)


def hat(b,g=.82,p=.28,length=1.):
    t=clock(.139*length)
    metal=sum(.17*np.sin(T*t*f+r.uniform(0,T)) for f in [5471,6387,7747,9514,10343,11514])
    y=(.54*noise(t,3690,6240)+.83*noise(t,5630,12290)+.39*noise(t,8000,14300)+metal)
    y=np.tanh(y)*env(t,.00077,.022)*np.exp(-t*44/length)
    play(drums,b,y,.202*g,p,.137)


def cymbal(b,g=1,p=.41):
    t=clock(1.24)
    y=.34*noise(t,473,8560)+.79*noise(t,4300,11070)+.43*noise(t,8790,15130)
    for j in range(11):
        f=r.uniform(1806,7509)
        y+=.107*np.cos(T*f*t+1.2*np.cos(t*(222+j*53)))*np.exp(-t*4.18)
    y*=env(t,.001,.22)*np.exp(-t*4.2)*(.86+.14*np.sin(46*t))
    play(drums,b,y,g*.145,p,.31,.17)


def tom(b,m,g,p):
    t=clock(.363)
    ph=T*hz(m)*(t+.0029*(1-np.exp(-92*t))+.0044*(1-np.exp(-31*t)))
    y=(np.sin(ph)+.41*np.sin(1.586*ph)+.17*np.sin(2.75*ph))*np.exp(-t*15)
    y+=.28*noise(t,260,1520)*np.exp(-t*65)+.18*noise(t,3050,7450)*np.exp(-t*130)
    play(drums,b,np.tanh(1.4*y)*env(t,.001,.042),g*.43,p,.24)


def reese(b,m,d,g=.63,end=None,wob=1.):
    """A distorted octave pair breathes over a solid sine, with a short pitch slide."""
    t=clock(B*d)
    u=t/t[-1]
    glide=0 if end is None else (end-m)*S((u-.62)/.38)
    n=m+glide+.71*np.exp(-t/.042)+1.85*np.exp(-t/.014)
    ph=phase(hz(n))
    e=env(t,.006,min(.061,B*d*.27))
    y=(np.sin(ph)+.23*np.sin(2*ph+.64)+.061*np.cos(ph*3))*e
    play(sub,b,np.tanh(1.21*y),g,0,0)
    for i in [-1,1]:
        a=(.5+.5*np.sin(T*(u*wob)+.5))**2
        q=ph*2*(1+i*.0062)+.36*np.sin(2*T*t)
        grit=np.sin(3*q+.61*np.cos(2*q))*.21+.32*np.cos(1.5*q+.72)
        x=np.sin(q+(.87+2.3*a)*np.sin(q*.5))+.59*grit
        y=filt(np.tanh(2.11*x),(107,1610),'bandpass')
        play(sub,b,y*e*(.58+.42*a),.278*g,i*.64,.098)


def tik(b,g=1,p=.37,n=0):
    t=clock(.188)
    ph=hz(93+n)*T*t
    y=1.04*np.sin(ph)*np.exp(-t*95)+.46*np.cos(ph*2.631)*np.exp(-t*121)
    y+=.39*noise(t,1280,6850)*np.exp(-t*133)
    y+=.34*np.sin(ph*.43)*np.exp(-t*38.)
    y*=env(t,.00073,.036)
    play(acts,b,y,g*.248,p,.37,.14)
    play(acts,b+.036,y,.064*g,p*.73,.21,.08)


def woosh(b,d,g,pan=.56,up=False):
    t=clock(d*B)
    u=t/t[-1]
    a=.59 if up else .45
    shape=env(t,t[-1]*a,t[-1]*(1-a))
    x=.63*noise(t,86,545)+.32*noise(t,770,2020)+.22*noise(t,2490,6730)
    x+=.31*np.sin(phase(278+(u if up else 1-u)**1.34*536))
    play(acts,b-d*a,x*shape**1.55,g,pan*np.sin((u-.5)*np.pi),.32,.14)


def whine(b,d,g,lo,hi,grind=0):
    t=clock(d*B)
    u=t/t[-1]
    f=lo*(hi/lo)**u
    ph=phase(f)
    x=np.sin(ph+.47*np.sin(2*ph))+.39*np.sin(ph*1.008)+.33*noise(t,740,4510)
    if grind:
        x*=.64+.36*np.sin(2*T*(u*grind+u*u*grind))
    y=x*env(t,d*B*.89,.052)
    play(acts,b,y,g,.55*np.cos(11*u),.35,.27)


def slam(b,g=1.,long=False):
    t=clock(1.62 if long else .67)
    ph=phase(45+112*np.exp(-t/.027)+12*np.exp(-t/.24))
    x=np.sin(ph)+.28*np.sin(2.31*ph)+.13*np.sin(3*ph)
    x+=.77*noise(t,60,390)*np.exp(-t*9)+.27*noise(t,470,3100)*np.exp(-41*t)
    y=np.tanh(1.34*x)*env(t,.002,.16)*np.exp(-t*(3.9 if long else 6.6))
    play(acts,b,y,g*.65,.0,.38,.67 if long else .21)


def scratch(b,d,g,p,oil=0):
    # Several reversals of a synthesised short vinyl groove, written in
    # displacement rather than frequency so the source runs both ways.
    t=clock(d*B)
    u=t/t[-1]
    if oil:
        pos=path(u,(0,0),(.16,.13),(.39,-.21),(.53,-.16),(.71,-.54),(.82,-.44),(1,-.85))
    else:
        pos=path(u,(0,0),(.31,.477),(.58,.08),(.74,.26),(1,.155))
    q=pos*(1.+.018*np.sin(t*46))*T*181
    x=np.sin(q+1.9*np.sin(q*2.01))+.66*np.sin(6*q+np.sin(q*3))+.31*np.cos(q*9.13)
    scrape=np.interp(pos,np.linspace(-1.4,1.4,98000),r.standard_normal(98000))
    vel=np.abs(np.gradient(pos)*FS)
    y=filt(x+.43*scrape,(227,5630),'bandpass')
    y*=env(t,.016,.042)*np.minimum(1,vel*1.63)
    play(acts,b,y,g,p*np.sin(t*10),.32,.18)


def ambience(bus,decay,pre,fc):
    t=clock(decay*1.05)
    wet=np.zeros_like(bus)
    for i in range(2):
        n=r.standard_normal(len(t))
        ir=n*np.exp(-9.12*t/decay)+filt(n,1310)*np.exp(-6.48*t/decay)
        ir*=S((t-pre)/.041)*env(t,.001,.076)
        ir/=np.linalg.norm(ir)*1.68
        for dt,g in [(.004,.213),(.018,-.14),(.032,.124),(.063,.137),(.086,-.082)]:
            ir[round((dt+pre+r.uniform(-.002,.002))*FS)]+=g
        src=filt(.73*bus[i]+.27*bus[1-i],(142,fc),'bandpass')
        wet[i]=signal.oaconvolve(src,ir)[:N]
    return wet


def loud(y):
    x=signal.lfilter([1.53512486,-2.69169619,1.19839281],[1,-1.69065929,.73248077],y)
    x=signal.lfilter([1,-2,1],[1,-1.99004745,.99007225],x)
    e=np.mean(x.reshape(2,-1,4800)**2,axis=2).sum(axis=0)
    v=np.convolve(e,np.ones(4)/4,mode='valid')
    v=v[v>1.17e-7]
    return -.691+10*np.log10(v[v>v.mean()/10].mean())



def pizz(b,m,g=.21,d=.72,p=.13):
    t=clock(d*B+.035)
    f=hz(m)
    v=T*f*(t+.00096*(1-np.exp(-59*t)))
    y=np.zeros_like(t)
    for h in range(1,min(26,int(11600/f))):
        osc=np.sin(h*v*(1+.00004*h*h)+.57*h)
        y+=osc*(.82+.61*np.sin(h*1.3))*np.exp(-(.59*h+1.63+f/129)*t)*h**-.844
    y+=.17*noise(t,240,1880)*np.exp(-49*t)+.18*noise(t,1420,5840)*np.exp(-157*t)
    y=filt(y,3300)
    y*=env(t,.003,min(.087,t[-1]*.5))
    if m<47:
        play(sub,b,y,g,p,.21,.036)
        play(sub,b,.55*np.sin(v)*np.exp(-5*t)*env(t,.003,.054),g,0,0)
    else:
        play(music,b,y,g,p,.455,.157)

def glass(b,m,g=.152,p=.06,d=2.1,pedal=.38):
    """Damped wood and a glass tine in one strike."""
    t=clock(B*d)
    h=hz(m)
    x=np.zeros_like(t)
    for j,(k,v,rho) in enumerate([(1.,1.,2.7),(1.002,.31,3.5),(2.002,.19,5.),(3.01,.107,8.),(4.057,.41,22),(7.35,.189,42)]):
        x+=v*np.sin(T*h*t*k+.17*j)*np.exp(-t*rho)
    x+=.29*noise(t,450,3050)*np.exp(-120*t)
    x=filt(x,5430)*env(t,.0018,min(t[-1]*.39,.153))
    play(music,b,x,g,p,.31,pedal)
    play(music,b+.587,filt(x,2800),g*.151,-p,.49,pedal)

def stringbed(b,notes,d,g=.056):
    t=clock(d*B)
    for j,m in enumerate(notes):
        p=np.sin(1.81*j)*.58
        for side in (-1,1):
            q=.042*side+.092*np.sin(T*t*(4.05+.32*j)+r.uniform(0,T))+.027*noise(t,2,23)
            phase0=phase(hz(m+q))+r.uniform(0,T)
            y=np.zeros_like(t)
            for k in range(1,10):
                y+=np.sin(phase0*k+.36*np.cos(4*t+k*j+.34*side))*.97**k/k**.91
            y=filt(y,2140)+.028*noise(t,280,1180)
            play(music,b,y*env(t,min(t[-1]*.45,.437),min(t[-1]*.5,.47)),g,p+.23*side,.61,.81)

def step(b,g,p,skid=False):
    for j in range(2):
        t=clock(.146+.083*j)
        f=(109+67*j)*r.uniform(.92,1.12)
        ph=T*f*(t+.0047*(1-np.exp(-147*t)))
        y=(np.sin(ph)+.44*np.sin(ph*2.13)+noise(t,129,465))*np.exp(-31*t)
        y+=(.71*noise(t,450,1690)+.28*noise(t,1648,7840))*np.exp(-67*t)
        play(acts,b+.108*j,np.tanh(y*1.314)*env(t,.0021,.027),g*(.378-.154*j),p,.29,.08)
    if skid:
        t=clock(.213)
        y=noise(t,581,5128)*(.56+.26*noise(t,16,89))*env(t,.048,.121)
        play(acts,b+.099,y,.132*g,p,.24)

def squeak(b,d,g,p):
    t=clock(d*B);u=t/t[-1]
    f=path(u,(0,405),(.12,813),(.23,901),(.49,609),(.67,1248),(.93,1088),(1,890))
    h=phase(f*(1+.019*noise(t,7,90)))
    y=(np.sin(h)+.47*np.sin(h*2.05)+.21*np.sin(h*3.21)+.285*noise(t,512,3850))
    y*=env(t,.024,.052)*(.59+.39*np.sin(88*t+.27*np.cos(266*t)))
    play(acts,b,y,.197*g,p,.35,.14)

def bob(b,g,p,f=466,down=False):
    t=clock(.243)
    h=phase(f*(.38+1.49*np.exp(-t/.028) if down else .47+1.84*S(t/.126)))
    y=(np.sin(h)+.16*np.sin(h*2.65)+.53*noise(t,535,3190)*np.exp(-87*t))
    play(acts,b,y*env(t,.003,.128)*np.exp(-13*t),g*.32,p,.46,.25)

def heartbeat(b,g=.8):
    for j,(z,f) in enumerate([(0,52),(.37,78)]):
        t=clock(.297)
        h=T*f*(t+.0034*(1-np.exp(-98*t)))
        y=np.sin(h)+.38*np.cos(h*1.68)+.52*noise(t,40,172)
        y=y*np.exp(-t*14)*env(t,.017,.074)
        play(acts,b+z,y,(.58-.24*j)*g,0,.38,.39)

ROOT=Path(__file__).resolve().parent
# The foreground is entirely physical modeling and additive synthesis. Close
# contact and short accents have their own fader so the rest can recoil.
objects=np.zeros((2,N),'f')
focus=np.ones(N,'f')

def breathe(f,before,after,drop,rise=.65,hold=.0):
    lo=max(0,int((f-before)*2000))
    hi=min(N,int((f+after)*2000))
    u=np.arange(lo,hi)/2000-f
    a=S((u+before)/max(.01,before*rise))*S((after-u)/max(.01,after-hold))
    focus[lo:hi]=np.minimum(focus[lo:hi],1.-drop*a)

def rebound(f,d,g,p,m=58,up=False):
    # Taut rubber changes pitch with the applied force. Modulate both ends
    # of the spring slightly differently for the tremor on release.
    t=clock(d/FPS+.164);u=t/(d/FPS)
    sl=path(u,(0,-4),(.13,3),(.27,12),(.59,6),(.85,10),(1,7))
    q=hz(m+sl*(-1 if up else 1)+2*np.sin(t*69)*np.exp(-4*t))
    ph=phase(q)
    x=np.sin(ph+1.04*np.cos(ph*1.494))+.2*np.sin(ph*2.18+.22)+.14*noise(t,724,2858)
    x*=env(t,.009,.145)*(.59+.33*np.cos(t*123)*np.exp(-t*2))
    play(objects,f/12,np.tanh(x*1.6),g*.307,p*np.sin(t*31)*.76,.24,.27)
    play(objects,(f+.91)/12,filt(x,1804),g*.101,-p,.24,.27)

def palm(f,g,p,material='cloth'):
    # Slightly asymmetric contact. First a dry initial slap, then compliant
    # flesh unloading against the harder surface, finally a secondary tap.
    k={'cloth':1,'lacquer':1.72,'pot':1.24,'tile':2.32,'steel':2.1,'stamp':.83}[material]
    t=clock(.288)
    strike=phase((236*np.exp(-101*t)+116*np.exp(-27*t)+71)*k)
    y=np.sin(strike)+.47*np.sin(1.54*strike)*np.exp(-t*57)+.2*np.sin(3.11*strike)*np.exp(-t*49)
    y+=noise(t,180,1073)*np.exp(-t*41)+.73*noise(t,960,4095)*np.exp(-t*94)+.28*noise(t,3300,12611)*np.exp(-t*168)
    y=np.tanh(1.158*y)*env(t,.00056,.061)*np.exp(-t*15.6)
    play(objects,f/12,y,.635*g,p*.64,.33,.18)
    play(objects,(f+.476)/12,filt(y,1810),.254*g,-p*.47,.187,.21)
    t=clock(.163)
    x=filt(noise(t,78,1188),618)
    play(objects,(f+.12)/12,np.tanh(x*1.58)*env(t,.003,.132),.249*g,p*.31,.31,.13)
    if material in ('pot','tile','steel','lacquer','stamp'):
        freq={'pot':418,'tile':1149,'steel':212,'lacquer':412,'stamp':141}[material]
        t=clock(.673)
        y=np.zeros_like(t)
        for i,ratio in enumerate([1,1.517,2.961,4.514,6.11,7.73]):
            q=T*freq*t*ratio+.21*np.sin(83*t)
            y+=np.sin(q+.63*i)*np.exp(-t*(7+2.21*i))*(.65**i)
        play(objects,f/12,np.tanh(y)*env(t,.001,.086),.189*g,p,.46,.18)

def plummet(f,g,p=0,metal=False):
    # Short bass drop with a dry, close mid-band crack. The reverse air
    # sound leads the hard stop, the local echo trails by about two frames.
    t=clock(.076)
    x=noise(t,111,2244)*S(t/.075)*env(t,.039,.005)
    play(objects,(f-1.77)/12,x,.187*g,-p,.24,.12)
    t=clock(.585)
    ph=phase(43+111*np.exp(-t/.026)+28*np.exp(-t/.16))
    y=np.sin(ph)+.292*np.sin(2*ph)+.22*np.sin(3.*ph)
    y+=.54*noise(t,49,412)*np.exp(-20*t)+.35*noise(t,605,2101)*np.exp(-71*t)
    y=np.tanh(y*1.46)*env(t,.0014,.132)*np.exp(-4.64*t)
    play(objects,f/12,y,.768*g,p*.23,.42,.31)
    t=clock(.218)
    hit=noise(t,363,1305)*.95+noise(t,1007,5391)*.41
    z=np.tanh(hit*1.34)*env(t,.001,.117)*np.exp(-25.4*t)
    play(objects,f/12,z,.47*g,p*.71,.28,.18)
    if metal:
        play(objects,(f+1.76)/12,z,.23*g,-p,.21,.19)
        palm(f+.16,g*.71,p,'steel')

def lacquer(f,p,g):
    # Bamboo ends, a second hit on the opposite lip, a scrape on glaze.
    t=clock(.102)
    q=T*(865.+r.uniform(-88,179))*t
    y=np.sin(q)+.571*np.sin(2.33*q)+.255*np.sin(3.981*q)
    y+=.75*noise(t,1860,6000)*np.exp(-121*t)
    y=np.tanh(y)*np.exp(-58*t)*env(t,.00073,.023)
    play(objects,f/12,y,g*.374,p,.46,.12)
    play(objects,(f+.77)/12,y,g*.149,-p,.39,.11)
    q=phase(1960+497*np.sin(532*t)+121*noise(t,11,610))
    x=(.56*np.sin(q)+noise(t,1210,4350))*env(t,.019,.072)
    play(objects,(f+.46)/12,x,.039*g,-p*.48,.26)

def gong(b,g=1,p=.28,high=False):
    """A curved bronze dish has different rates of decay and pitch travel at each mode."""
    t=clock(.93 if high else 1.79)
    y=np.zeros_like(t)
    f0=r.uniform(.98,1.025)*(516.1 if high else 181.31)
    for i,(ratio,amp,d) in enumerate([
            (1,.48,1.31),(1.015,.28,1.78),(1.409,.36,1.58),(1.613,.44,1.66),
            (2.447,.28,3.87),(2.695,.188,2.90),(3.316,.254,4.18),(3.781,.16,3.95),
            (4.596,.11,4.51),(4.886,.11,4.83),(5.527,.171,6.84),(6.36,.15,5.19),
            (7.96,.11,4.93),(8.113,.067,11.7),(10.47,.083,10.9),(12.325,.056,13.4)]):
        move=.193*(-1.16 if high else 1)*np.exp(-t/.135)
        wobble=.003*np.sin(t*(11.86+i*.29)+.67*i)
        ph=phase(f0*ratio*(1+move/ratio**.35+wobble))
        y+=amp*np.sin(ph+i*.75+.81*np.sin(510*t)*np.exp(-t*7))*np.exp(-t*d*(1.42 if high else 1))
    y+=.41*noise(t,2830,11300)*np.exp(-t*19)+.24*noise(t,650,3980)*np.exp(-t*13)
    y*=env(t,.002,.219)
    play(drums,b,np.tanh(y),g*(.26 if high else .373),p,.49,.24)
    play(drums,b+.033,filt(y,3410),g*.076,-p,.28,.32)

def bangu(b,g=1.,p=-.18,hi=0):
    t=clock(.194)
    ph=T*hz(79+hi)*(t+.00158*(1-np.exp(-t*127)))
    y=sum(np.sin(ph*k+i*.2)*np.exp(-t*(33+6*i))/k**.61
          for i,k in enumerate([1,1.62,2.85,3.875,5.45]))
    y+=.36*noise(t,1250,6070)*np.exp(-t*111)+.371*noise(t,402,2960)*np.exp(-t*80)
    y=np.tanh(y*1.4)*env(t,.00062,.044)
    play(drums,b,y,.36*g,p,.34,.18)
    play(drums,b+.016,y,.098*g,-p,.21)

def gongdrum(b,g,p=-.1):
    tom(b,40,g*1.08,p)
    tom(b+.008,52,.72*g,-p)
    t=clock(.64)
    x=np.sin(T*hz(37)*(t+.013*(1-np.exp(-t/.018))))
    x+=.341*np.sin(699.88*t+.55)
    x+=.36*noise(t,84,447)*np.exp(-t*21)
    play(drums,b,x*np.exp(-8*t)*env(t,.0011,.09),.395*g,0,.29,.159)

def suona(b,m,d,g=.157,p=.19,orn=0,fall=0,dark=False):
    """Bending reed, bell resonances, a finger tremor and reed chatter.
    Harmonics are evaluated in phase, with a short noise attack and a
    pitch discontinuity just before the ornament."""
    t=clock(B*d+.029);u=t/t[-1]
    attack=(2.65+1.21*orn)*np.exp(-85*t)
    vibrato=(.21*np.sin(34.48*t+.12)+.137*np.sin(39.11*t)+.025*noise(t,12,33))*S(t/.115)
    bend=fall*S((u-.69)/.31)
    if orn: bend+=1.94*orn*S((t-.057)/.014)*S((.107-t)/.023)
    f=hz(m-attack+vibrato+bend)
    ph=phase(f)
    horn=np.zeros_like(t)
    lip=(.91+.055*np.sin(36*t+.916)+.041*noise(t,24,51))
    for k in range(1,min(32,int(12800/hz(m)))+1):
        fq=k*hz(m)
        # Physical bell resonances and a softer high register.
        a=(.71+.59*np.exp(-.5*((fq-1100)/399)**2)
           +1.19*np.exp(-.5*((fq-1930)/407)**2)
           +.91*np.exp(-.5*((fq-3340)/528)**2))
        amp=a*k**(-.76)*(.71 if not k%2 else .94)
        horn+=amp*np.sin(k*ph+.214*k+.0053*k*k)*lip**(.7+k*.094)
    y=np.tanh(horn*.983)+.087*noise(t,840,4100)*np.exp(-t*24)
    y+=.021*noise(t,1400,4300)
    y*=env(t,.012,min(.066,t[-1]*.38))*(.82+.18*np.exp(-t*9))
    y=filt(y,(273,3170 if dark else 6140),'bandpass')
    play(lead,b,y,g,p,.43,.187)
    play(lead,b+.037,filt(y,2850),g*.231,-p,.37,.21)

def pipa(b,m,d,g=.173,p=.32,bend=0):
    t=clock(B*d+.028)
    ph=phase(hz(m+.331*np.exp(-t/.019)+.16*np.sin(47*t)*S(t/.21)+bend*S((t-.111)/.115)))
    x=np.zeros_like(t)
    for k in range(1,min(int(14000/hz(m)),33)):
        x+=np.sin(k*ph*(1+.000069*k**2)+.66*k)*np.exp(-t*(3.72+k*.89))*np.abs(np.sin(k*.427))**.47/k**.69
    y=x+.28*noise(t,1220,3880)*np.exp(-t*126)+.11*noise(t,3460,6100)*np.exp(-t*82)
    y*=env(t,.0013,.051)
    play(music,b,filt(y,7390),g,p,.39,.24)
    play(music,b+.345,filt(y,3010),g*.155,-p,.46,.28)

def knock(f,p=.23,g=.91,metal=False,tile=False):
    t=clock(.321)
    ph=T*(379 if metal else 137)*r.uniform(.939,1.061)*(t+.0013*(1-np.exp(-t*212)))
    x=np.zeros_like(t)
    for k,v,rho in [(1,.92,24),(1.72,.84,32),(2.61,.26,28),(3.28,.21,39),(4.71,.28,48),(6.53,.214,64)]:
        x+=v*np.cos(ph*k)*np.exp(-t*rho)
    x+=noise(t,150,670)*np.exp(-48*t)+noise(t,720,3300)*np.exp(-111*t)
    y=np.tanh(x)*env(t,.001,.026)
    z=objects if tile else acts
    play(z,f/12,y,.454*g,p,.301,.115)
    play(z,f/12+.019,filt(y,540),.163*g,-p,.25)

def ring(f,h,p,g=.3,hard=0):
    t=clock(.242 if hard else .548)
    y=np.zeros_like(t)
    for k,v,decay in [(1,.91,9.),(1.008,.571,8.8),(1.814,.29,11.5),(2.476,.173,16.),(4.213,.111,24.)]:
        y+=v*np.sin(T*h*t*k)*np.exp(-t*decay*(1+.81*hard))
    y+=.49*noise(t,1750,6810)*np.exp(-t*113)
    play(acts,f/12,y*env(t,.001,.07),g*.52,p,.29,.12)
