"""The two scale beeps become the pickup to the run. Timing in 24 fps frames."""
import numpy as np
from scipy import signal
from instruments import FS,N,clock,S,filt,phase,hz,env,path,T

class Players:
    def __init__(self):
        self.rand=np.random.default_rng(891)
        self.air,self.wires,self.low,self.drum=[np.zeros((2,N),np.float32) for j in range(4)]

    def put(self,bus,f,y,amp,p=0):
        start=round(f*2000);a=max(start,0);b=min(start+len(y),N)
        if a>=b:return
        x=y[a-start:b-start]
        if not np.isscalar(p):p=p[a-start:b-start]
        bus[0,a:b]+=x*amp*np.sqrt(1-p)
        bus[1,a:b]+=x*amp*np.sqrt(1+p)

    def hiss(self,t,a,b):
        x=filt(self.rand.standard_normal(t.shape),(a,b),'bandpass')
        return x/(np.std(x)+1e-6)

    def wind(self,at,m,d,amt=.23,pan=-.15,scoop=0.,flick=0.,end=0.,kind='bamboo'):
        # Breath precedes the pitched attack by several milliseconds.
        dur=d/24;t=clock(dur+.074);u=np.minimum(1.,t/dur)
        rand=self.rand
        z=rand.uniform(0,6.28)
        breath=self.hiss(t,2600,9300)
        grain=self.hiss(t,7,93)
        lift=S((t-.033)/.113)
        n=m+scoop*np.exp(-t/.031)+end*S((u-.68)/.32)
        n+=flick*S((t-.022)/.012)*S((.071-t)/.016)
        n+=lift*(.177*np.sin(T*(5.51*t+.85*t*t)+z)+.05*np.sin(41*t+.1))
        n+=grain*.041+rand.uniform(-.036,.036)
        ph=phase(hz(n))
        pressure=env(t,.021,.078)*(.81+.12*np.sin(3.7*u)+.076*np.cos(34*t+z)*lift)
        if kind=='bamboo':
            fm=.007*grain+.023*np.cos(31*t+z)
            y=.92*np.sin(ph+fm)+.46*np.sin(ph*2+.91)+.213*np.cos(ph*3.006+.02*grain)
            y+=.121*np.sin(4*ph-.12)+.081*np.sin(5*ph+1.21)
            # Membrane buzz at the top of each cycle.
            y+=.13*filt(np.tanh(4.2*np.cos(ph+.13*grain)),(2650,8600),'bandpass')
            y+=.092*breath+.059*self.hiss(t,650,2260)
            y*=pressure
            y+=.2*self.hiss(t,1550,10440)*np.exp(-t*40)*env(t,.004,.046)
        else:
            # Conical bore. The same fingering opens into the top octave.
            y=0.
            a=hz(m)
            for i in range(1,min(26,int(11500/a))):
                res=.6+1.18*np.exp(-.5*((a*i-960)/400)**2)+.77*np.exp(-.5*((a*i-2280)/610)**2)
                y+=res*np.sin(i*ph+.13*i**1.6+.007*grain*i)*i**(-.81)*pressure**(1+.07*i)
            y=filt(np.tanh(.92*y),(142,4940),'bandpass')+.072*breath*pressure
        self.put(self.air,at-.22,y,amt,pan)


    def pluck(self,f,m,d,g=.21,p=.3,bend=0.,harp=False):
        # Detuned courses; a short transmission delay at the bridge.
        r=self.rand
        t=clock(d/24+.134)
        u=t/t[-1]
        ph=phase(hz(m+.31*np.exp(-76*t)+.041*np.sin(34*t)+bend*S((u-.23)/.55)))
        strike=r.uniform(.12,.236)
        y=0.
        for k in range(1,min(27,int(12500/hz(m)))):
            a=np.sin(k*np.pi*strike)/(k**.97)
            reson= .71+.67*np.exp(-((k*hz(m)-660)/316)**2)
            q=ph*k*(1+.000041*k*k)
            h=np.exp(-t*((2.5 if harp else 4.64)+k*.66))
            y+=a*reson*h*(np.sin(q+.34)+.56*np.sin(q*(1.0038 if harp else 1.0015)+.15))
        y+=.11*self.hiss(t,2160,9220)*np.exp(-77*t)
        y+=.28*np.sin(T*t*289)*np.exp(-49*t)
        y=filt(y,(88,8650),'bandpass')*env(t,.0017,.147)
        self.put(self.wires,f,y,g,p)
        if harp:self.put(self.wires,f+.63,filt(y,3360),g*.31,-p)

    def bass(self,f,m,d,g=.3,end=0):
        # Plucked contrabass with a longer low fundamental and a short knock.
        t=clock(d/24+.021);u=t/t[-1]
        n=m+1.26*np.exp(-87*t)+(.21*np.sin(t*28)-.27)*np.exp(-6*t)+end*S((u-.54)/.46)
        q=phase(hz(n))
        y=np.sin(q)+.55*np.sin(2*q+.02)+.26*np.sin(3*q-.36)+.11*np.sin(4*q+.61)
        y+=np.exp(-20*t)*(.17*self.hiss(t,89,640)+.32*np.sin(6*q-.35)+.151*np.sin(9*q))
        y+=.19*self.hiss(t,734,2565)*np.exp(-74*t)
        y=filt(np.tanh(y*1.27),2530)*np.exp(-t*2.1)*env(t,.004,min(.086,.49*t[-1]))
        self.put(self.low,f,y,g)

    def skin(self,f,g=.51,p=0,m=49,wood=False):
        r=self.rand
        t=clock(.21 if wood else .514);h=hz(m)
        q=phase(h*(1+.39*np.exp(-t/.029)+.64*np.exp(-t/.004)))
        if wood:
            y=np.sin(q)*np.exp(-t*39)+.82*np.sin(q*1.92)*np.exp(-t*54)+.22*np.sin(q*4.21)*np.exp(-t*81)
            y+=self.hiss(t,379,1760)*np.exp(-t*121)*.51
        else:
            y=.91*np.sin(q)+.41*np.sin(q*1.584+.34)*np.exp(-t*4)+.32*np.sin(q*2.07+.03)*np.exp(-t*7)
            y+=.115*np.sin(q*3.84)*np.exp(-t*11)+self.hiss(t,83,451)*np.exp(-t*9)*.36
            y*=np.exp(-t*9.4)
            y+=.43*self.hiss(t,486,2261)*np.exp(-t*91)
        y+=self.hiss(t,3104,10712)*np.exp(-t*(186 if wood else 126))*.33
        self.put(self.drum,f,np.tanh(1.37*y)*env(t,.00062,.044),g,p)

    def answer(self,at,beat,notes,pan=.17,g=.21,kind='bamboo'):
        for j,part in enumerate(notes):
            pos,m,d,*shape=part
            attack=shape[0] if shape else (1.84 if j%4==0 else -.72)
            flick=shape[1] if len(shape)>1 else 0
            tail=shape[2] if len(shape)>2 else 0
            a=g*(1 if pos==int(pos) else .82)
            self.wind(at+beat*pos,m,beat*d,a,pan,attack,flick,tail,kind)

    def tremolo(self,at,m,steps,span,g,p):
        for j in range(steps):
            self.pluck(at+j*span+.06*np.sin(4*j),m,2.2,g*(.61+.39*j/steps),p*(-1)**j,.4)
    def rake(self,f,notes,g=.13,p=.4,s=.61):
        for i,m in enumerate(notes):
            self.pluck(f+s*i,m,11,g*(1-i*.039),p*(2*i/(len(notes)-1)-1),harp=True)

    def score(self):
        # D-A pickup. The same interval rings out when the vegetable is weighed.
        self.rake(4.77,[50,57,62,69,74],.172,.47,.75)
        self.bass(4.8,38,6.1,.357)
        for i,(f,m,n) in enumerate(((12,62,74),(24,69,81))):
            self.pluck(f+.2,m,8,.29,.43*(-1)**i,.62)
            self.wind(f+.46,n,6.6,.241,-.48*(-1)**i,-3.71,1.84,-1-i*1.8,'reed' if i==0 else 'bamboo')
            self.skin(f+7,.38,-.23*(-1)**i,76-3*i,True)
        self.bass(35,35,10,.41,-3)
        self.skin(35,.72,.02,44)
        self.tremolo(37,66,6,1.54,.13,.4)
        self.answer(48,7,[(0,74,.68,-2.3,1.8),(.88,69,.34),(1.44,66,.42)],-.39,.25,'reed')
        self.answer(62,7,[(0,76,.68,-1,2),(.88,78,.42),(1.38,81,.38)],.41,.253)
        for f,m in ((48,35),(62,40),(74,42),(88,38)):
            self.bass(f,m,7,.372);self.skin(f,.52,0,46)
        self.rake(74,[57,62,69,74,78,81],.178,.58,1.04)
        self.wind(82.6,81,8.4,.217,.23,-2,2,4.2)
        # A clipped bass answer leaves the goose room for its first call.
        for j,(f,m) in enumerate([(96,35),(104.8,42),(111,38),(118,35),(124,30)]):
            self.bass(f,m,5.6,.336)
            self.pluck(f+.66,m+24,6,.218,-.2 if j%2 else .3)
        self.wind(96,59,8,.242,-.1,-3,2,-4,'reed')
        self.tremolo(125,54,5,1.24,.17,.4)
        for f,p,n in [(132,-.3,59),(150,.3,62)]:
            self.pluck(f,n,10,.31,p)
            self.wind(f+1,n+12,5,.216,p,-1,1.95,-3.9)
            self.skin(f+7.46,.687,p*.3,43)
            self.bass(f+7.51,n-24,9,.53,1.7)
            self.skin(f+13.6,.29,-p,77,True)
            self.skin(f+15.81,.27,p,83,True)

        # Runner's refrain. One pronounced low drum per phrase, short offbeats
        # from the frame drum. Late second eighths give the figures a skip.
        for j,(f,beat,root) in enumerate([(168,9,35),(204,9,38),(240,8,40),(272,8,42),(304,8,35),(336,6,35),(360,6,42),(756,7.5,35),(786,7.5,38)]):
            notes=[(0,0,.78),(.83,12,.48),(1.57,7,.41),(2,0,.95),(3.23,7,.55)]
            if j%2:notes=[(0,0,.67),(.66,7,.55),(1.59,12,.38),(2.03,7,.75),(3,0,.73),(3.67,-2,.33)]
            for pos,v,d in notes:self.bass(f+pos*beat,root+v,d*beat,.46 if v==0 else .325,-1.4 if pos>3 else 0)
            for pos,pitch,amp in ((0,43,.52),(1.54,50,.34),(2,47,.439),(3.77,55,.249)):
                self.skin(f+pos*beat,amp,(-1)**j*.136,pitch)
            for pos in (.55,1,2.57,3,3.58):
                self.skin(f+pos*beat+.06,.207 if pos!=int(pos) else .335,.34*np.sin(pos*4),75+int(pos)*2,True)
            for pos,delta in ((.05,24),(.55,31),(1.46,36),(2.,24),(2.56,31),(3.04,24),(3.57,31)):
                self.pluck(f+pos*beat,root+delta,beat*.77,.197,-.43*(-1)**j,.44 if delta==36 else 0)
        A=[(0,74,.41,-3),( .49,81,.39), (1,83,.84,-.91,1.87,-1.6),(2,78,.73,-1,1.89),(3,76,.42),(3.55,74,.34)]
        B=[(0,71,.84,-2.5,2.2),(1,74,.44),(1.6,76,.34),(2,69,.92,2.65,1.7,-1.45),(3,66,.47),(3.59,69,.32)]
        self.answer(168,9,A,-.17,.265)
        self.answer(204,9,B,.22,.231,'reed')
        self.rake(221.5,[74,69,66,62,59],.167,.53,1.5)
        self.answer(241,8,[(0,76,.84,-4,2), (1,78,.39), (1.52,81,.45), (2,83,1.5,-1.46,2.91,-3.4)],.22,.255)
        self.answer(272,8,[(0,81,.51),(.58,78,.43),(1,76,.62,-2.4,2),(2,74,.64,1.62),(3,71,.47)],-.26,.224,'reed')
        self.answer(304,8,[(0,74,.41),(.55,81,.34),(1,83,.79,-2,1.85), (2,86,.41),(2.6,83,.3), (3,81,.71,1.47,2,-3)],.26,.263)
        self.rake(328,[57,62,66,69,74,78,81],.174,.68,.97)
        self.answer(336,6,A,-.14,.243,'reed')
        self.rake(366.6,[54,59,62,66,69,71,74,78,81,83,86],.165,.74,1.17)
        self.skin(366.31,.61,0,42)
        self.bass(366,35,9,.42,7.)
        self.wind(372,83,10,.241,.1,-4,1.,7.8)
        self.skin(380,.49,.06,42)

        # The same tune unspools in reverse over the two aerial turns.
        for j,(f,m,p) in enumerate([(390,83,-.51),(399.1,81,-.25),(406.3,74,.39),(412,71,.55),(420,66,.27),(436,62,-.29),(452,59,.43),(458,66,.23),(463,71,-.41),(469,74,-.65)]):
            self.pluck(f,m,17,.163 if j%2 else .185,p,(-1)**j*.47,True)
            if j in (0,3,6,9):self.pluck(f+1,m-12,13,.117,-p,harp=True)
        self.wind(391,78,17,.113,.25,-3.2,.5,-3)
        self.wind(450,71,15,.118,-.34,-1.91,2,-1.67)
        self.bass(478,35,22,.276,12)
        self.tremolo(483,59,13,1.44,.174,.45)
        for j in range(7):self.skin(488+3.21*j-.171*j*j,.151+.052*j,.48*(-1)**j,53-j*1.4)

        # Grab, two opposing accents and a circling fill.
        self.answer(504,8,[(0,62,.56),(.66,66,.34),(1,69,.51),(1.59,71,.32),(2,74,.81,-1,2,3.4)],.12,.216)
        for j in range(6):
            self.pluck(504+j*4,(47,54,59,62,66,69)[j],6,.21,-.27)
            self.skin(504+j*4,.31,.16*(-1)**j,45+j*2)
        for j,(f,m,p) in enumerate([(528,35,-.1),(548,38,-.43),(568,40,.43),(588,42,.08)]):
            self.skin(f+.09,.71,p*.23,42)
            self.bass(f,m,7.89,.48,4 if j%2 else -3)
            self.rake(f+.36,[m+12,m+19,m+24],.246,p,.62)
            if j==3:break
            self.bass(f+10,m+7,7.2,.369,-4)
            self.skin(f+10,.41,-p,50)
            self.skin(f+16.34,.286,p,74,True)
            self.wind(f+4.43,m+36,4.4,.226,p,-1.78,2,1.6,'bamboo' if j==2 else 'reed')
            self.wind(f+9.46,[78,78,81][j],7.1,.238,p,1.75,2.7,(-1)**(j+1)*3.4,'bamboo' if j==2 else 'reed')
            self.pluck(f+17.7,m+27,3,.16,-p)
        self.rake(578.4,[54,61,66,69,73,76,78,81],.127,.71,1.15)
        self.wind(589,83,11,.227,-.21,-4.,1.6,3.)
        for i in range(8):
            self.skin(589+i*1.51,.29+.018*i,.61*np.sin(i*1.5),60-i*2.51)
        self.tremolo(590,74,9,1.22,.149,.42)
        # Dry stop, a single crack, then a plucked cascade.
        self.skin(626.13,.726,0,41)
        self.bass(626.1,35,9,.433,-7.)
        self.rake(629.8,[47,54,59,66,71],.165,.57,.78)
        self.wind(638,81,7,.207,.28,-3.,1.9,5.2)
        self.wind(648,74,6.3,.176,-.21,-.3,1,-7.53,'reed')
        for j,m in enumerate([83,81,78,76,74,71,69,66]):
            self.pluck([658,663,668,673,678,683,686,689][j],m,8,.194,-.64+j*.17,-1.43,True)
        self.bass(693,38,9,.37)
        self.skin(693,.51,0,46)
        for j,m in enumerate([55,54,50]):
            self.pluck(715+2.98*j,m,5,.183,.3)
        self.bass(744,38,6,.318,-6)
        self.answer(756,7.5,A,-.19,.253)
        self.answer(786,7.5,B,.19,.24,'reed')
        self.rake(804.8,[59,62,66,69,71,74,78,81],.175,.62,1.36)
        self.skin(816,.61,0,43)
        self.wind(816,86,10,.23,.1,-3,2,-1,'bamboo')
        self.bass(816,38,16,.514)
        self.rake(816.1,[38,50,57,62,66,69,74,81,86],.169,.76,.64)
        self.pluck(845,50,16,.186,.0,0,True)
        self.pluck(846.3,62,15,.124,-.28,0,True)
        return self.air,self.wires,self.low,self.drum
