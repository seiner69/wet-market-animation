"""菜市场 • Original dry close-up prop sounds, 24 fps, 48 kHz.

render() builds an independent 2 x 1,728,000 float32 stem. No external samples,
imports from the score, file writes, ambient bed, dialogue or reverb.
Cue positions are absolute film frames. Synthesis intervals are in seconds.
"""
from functools import lru_cache
import numpy as np
from scipy import signal

SR = 48_000
SPF = SR // 24
TAU = np.pi * 2


def clock(d):
    return np.arange(max(3, round(d * SR))) / SR


def gate(t, attack, release):
    a = np.minimum(t / attack, 1)
    b = np.minimum((t[-1] - t) / release, 1)
    return (a*a*(3-2*a)) * (b*b*(3-2*b))


def peak(x):
    return x / max(1.e-10, np.max(np.abs(x)))


@lru_cache(maxsize=128)
def butter(lo, hi):
    return signal.butter(2, (lo, hi), fs=SR, btype='bandpass', output='sos')


def band(x, lo, hi):
    return signal.sosfilt(butter(lo, hi), x)


# Each object has a separate, inharmonic set of modes, given as
# (natural frequency, relative velocity, 1/e decay time in milliseconds).
TRAY = ((206, 1, 71), (381, .81, 82), (596, .46, 59), (882, .33, 106),
        (1470, .26, 82), (1961, .29, 78), (3286, .16, 44), (5534, .09, 26))
CRATE = ((144, .82, 29), (252, .75, 26), (427, .61, 19), (729, .47, 14),
         (1141, .46, 17), (1583, .22, 13), (2493, .13, 11))
SHELL = ((771, .34, 8), (1627, .77, 7), (2184, .58, 8), (3672, .71, 6),
         (5366, .53, 4), (6947, .33, 3))
STEM = ((419, .71, 12), (725, .57, 15), (1026, .63, 11), (1788, .42, 8),
        (2799, .25, 7), (3774, .19, 6))
SKIN = ((116, .91, 24), (184, .69, 18), (271, .37, 19), (418, .29, 15),
        (673, .18, 9))
BILL = ((548, .57, 16), (928, .83, 14), (1295, 1, 19), (2431, .51, 14),
        (4123, .48, 11), (6287, .19, 8))


class Foley:
    def __init__(self):
        self.audio = np.zeros((2, 36 * SR), np.float64)
        self.rng = np.random.default_rng(415927)
        self.rand = self.rng.uniform

    def put(self, frame, pan, amp, x):
        # The far ear follows by at most 0.28 ms. Keep the centre mono-compatible.
        p = np.clip(pan, -.94, .94)
        start = round(frame * SPF)
        x = peak(x) * amp
        for ch, side in enumerate((-1, 1)):
            i = start + round(max(0, -side * p) * 13)
            gain = np.sqrt(.5 + .47 * side * p)
            self.audio[ch, i:i+len(x)] += gain * x

    def noise(self, t, lo, hi):
        x = band(self.rng.standard_normal(len(t)), lo, hi)
        return x / max(1.e-9, np.sqrt(np.mean(x*x)))

    def rub(self, f, p, g, dur, lo, hi, attack=.003, decay=4., flutter=60):
        # Soft sliding contacts. A delay inside the fibre bundle produces combing.
        t = clock(dur)
        x = self.noise(t, lo, hi)
        dist = int(self.rand(9, 38))
        x[dist:] -= .37 * x[:-dist]
        mod = np.clip(.68 + .33 * self.noise(t, flutter*.31, flutter), .03, 1.4)
        env = gate(t, attack, min(dur*.52, .056)) * np.exp(-decay*t/dur)
        self.put(f, p, g, env * mod * np.tanh(x*.76))

    def modes(self, f, p, g, obj, pitch=1., length=1., bend=0., grit=.24):
        t = clock(max(a[2] for a in obj) * .0055 * length)
        x = np.zeros_like(t)
        for freq, vel, ms in obj:
            v = vel * self.rand(.61, 1.28) * self.rng.choice((-1, 1))
            tau = ms * .001 * length
            # Damped plate detuning during compression, then free decay.
            tt = t + bend * .018 * (1 - np.exp(-t/.018))
            w = TAU * pitch * freq * self.rand(.997, 1.003)
            x += v * np.exp(-t/tau) * np.sin(w*tt)
        x += grit * self.noise(t, 501, 8100) * np.exp(-t/.004)
        self.put(f, p, g, x*gate(t, .00021, .006))

    def grain(self, f, p, g, d, count, lo, hi, rate=1, length=.65):
        # A scored crackle consists of individual buckling events, not hiss.
        # The impulse weights have a long tail. Some deformations jump twice.
        t = clock(d)
        ex = np.zeros_like(t)
        frac = self.rng.random(count)**rate
        ix = np.floor(frac * (len(t)-1)).astype(int)
        force = self.rng.standard_normal(count) * self.rand(.15, 1., count)**1.6
        force *= .64 + .32 * np.cos(15*frac + self.rand(0, TAU))
        np.add.at(ex, ix, force)
        delay = max(2, round(length * 41))
        ex[delay:] -= .52 * ex[:-delay]
        impulse = clock(.007 * length)
        ir = self.noise(impulse, lo, hi) * np.exp(-impulse/(.00129*length))
        x = signal.oaconvolve(ex, ir, mode='full')[:len(t)]
        x *= gate(t, .00042, min(.023, d*.27))
        self.put(f, p, g, np.tanh(peak(x)*1.36))

    def drops(self, f, p, g, d, n, pitch=1., spread=.35, slime=0.):
        # Short dispersive pressure pulses from collapsing air cavities.
        # Larger, more viscous bubbles have a shallower upward sweep.
        for _ in range(n):
            u = self.rng.random()**1.42
            freq = pitch * np.exp(self.rand(5.62, 8.05))
            freq *= (1 + .42*u) / (1 + .47*slime)
            tau = self.rand(.0038, .0092) * (820/freq)**.49 * (1+.56*slime)
            t = clock(tau*5.2)
            bend = self.rand(.15, .54) / (1 + 1.8*slime)
            ph = TAU * freq * (t + bend * (t - tau*(1 - np.exp(-t/tau))))
            lip = np.sin(ph) + .18*np.sin(2.15*ph+.26)
            lip += self.rng.standard_normal(len(t)) * .15 * np.exp(-t/.0012)
            x = lip * np.exp(-t/tau) * gate(t, .00044, .004)
            pan = p + self.rand(-spread, spread) * (.42+.58*u)
            self.put(f+u*d*24, pan, g*self.rand(.31, 1.)*(1-.71*u), x)

    def water(self, f, p, g, d, direction):
        # Crest rolls from the weight of the first sheet out to the foam.
        self.rub(f, p, g*.93, d*.55, 93, 543, .004, 3.3, 84)
        self.rub(f+.11, p, g*.71, d*.66, 410, 2244, .007, 2.9, 184)
        for j in range(5):
            u = j/4
            s = p + direction*(u-.24)
            self.rub(f + d*10*u, s, g*(.39-.19*u), d*.58,
                     1045, 7151, .016, 1.3, 138)
            self.grain(f + d*10*u, s, g*.22, .17, 106, 914, 9752, 1.25)
        self.drops(f+.19, p, g*.21, d*.94, round(124*d), 1, .66)

    def wet(self, f, p, g, pitch=1., size=1.):
        # Adhesion, a broad skin contact and fine beads leaving the surface.
        self.modes(f, p, g*.62, SKIN, 1.49*pitch, .71*size, .28, .46)
        self.rub(f+.032, p, g, .063*size, 280, 1824, .0006, 5., 215)
        self.grain(f+.11, p, g*.59, .051*size, 79, 629, 5210, 1.6, .89)
        self.drops(f+.14, p, g*.24, .079*size, 13, pitch, .23, .89)

    def husk(self, f, p, g, scale=1.):
        # Hard shell buckles, then small triangles click against each other.
        self.modes(f, p, g*.7, SHELL, .77*scale, 1.41, .04, .47)
        self.grain(f, p, g, .049, 35, 1295, 9716, 1.52, .48)
        for dt in (.094, .23, .35, .61, 1.2):
            self.modes(f+dt*self.rand(.83, 1.11), p+self.rand(-.21,.21),
                       g*.55*np.exp(-dt*1.7), SHELL, scale*self.rand(.79, 1.44),
                       self.rand(.36,.94), .09, .31)

    def leaves(self, f, p, g, d):
        # Flapping edges and separate creases in raised veins.
        self.rub(f, p, g*.65, d, 358, 4100, d*.08, 1.32, 94)
        self.grain(f+.03, p, g, d, round(690*d), 905, 7820, 1.3, .98)
        self.grain(f+.15, p*.74, g*.64, d*.8, round(522*d), 207, 1694, 1.27, 1.52)

    def plate(self, f, p, g, pitch, hold):
        # Contacted steel has dramatically shorter modal decay under a hand.
        self.modes(f, p, g*.85, TRAY, pitch, hold, -.091, .43)
        self.modes(f+.091, p, g*.43, SKIN, .93, 1.18, .13, .097)
        self.rub(f+.019, p, g*.53, .039, 250, 1888, .00062, 3.4, 115)
        self.grain(f+.14, p, g*.31, .041, 24, 1447, 6108, 1.82, .43)
        self.modes(f+.51, -.4*p, g*.23, TRAY, 1.13, hold*.55, .043, .49)

    def shoulder_and_fish(self):
        # The jacket shears across the shoulder, then two overlapping padded masses.
        self.rub(214.92, -.19, .153, .106, 814, 4974, .029, 1.3, 78)
        self.modes(216, -.16, .47, SKIN, .98, 1.57, .48, .17)
        self.rub(216, -.14, .44, .129, 129, 913, .0017, 4.4, 93)
        self.rub(216.08, -.02, .28, .18, 1042, 5627, .001, 3.68, 144)
        self.grain(216.2, .03, .27, .085, 105, 331, 2258, 1.7, 1.51)
        self.modes(216.64, .06, .19, SKIN, 1.14, .86, .12, .24)

        self.water(240, -.36, .5, .55, .91)
        self.water(243.85, .25, .256, .33, -.63)
        self.wet(247.1, -.31, .36, .74, 1.35)
        self.water(249.33, -.46, .22, .36, .61)
        for f, p, g, m in ((253.4,-.29,.22,1.13),(257.38,.16,.41,.86),
                            (261.7,-.11,.23,1.11),(268.2,.35,.18,1.28),
                            (275,.24,.39,.78)):
            self.wet(f, p, g, m)
            self.water(f+.46, -.48, g*.58, .29, .58)
        self.water(279.89, -.32, .29, .46, 1.04)
        self.grain(284.4, .45, .14, .134, 86, 1588, 9877, 1.16, .58)

    def eggs_and_film(self):
        # The heel reaches the big egg after a series of little bed rattles.
        for j, f in enumerate((288.68,294.4,299.78,303.68,310.58,314.83,320.44,324.83)):
            p = (-1)**j*.53
            self.modes(f,p,.123,SHELL,self.rand(.41,.81),1.38,-.03,.19)
            self.grain(f+.14,p,.107,.076,19,765,7482,1.45,.39)
        self.modes(301, -.07, .45, CRATE, 1.89, .68, -.21, .14)
        self.husk(301.02, -.09, .52)
        self.husk(301.42, .21, .31, 1.25)
        self.husk(302.18, -.36, .193, .92)
        self.grain(303.17, .23, .19, .137, 52, 1188, 5916, .78, .71)

        # Low folds growing louder, followed by a narrow high-pressure lens rub.
        for f,p,g,d in ((319.4,.68,.067,.15),(325.59,.55,.13,.17),
                        (328.57,.34,.17,.16),(330.53,.12,.26,.13),
                        (332.43,.07,.24,.21),(334.42,-.05,.32,.18),
                        (336.36,-.17,.29,.159),(338.31,-.41,.21,.142),
                        (340.1,-.69,.13,.132)):
            self.grain(f,p,g,d,round(810*d),1864,11624,.94,.42)
            self.grain(f+.09,p,g*.73,d*.8,round(580*d),458,2545,1.22,1.04)
        self.rub(332.74,.22,.207,.225,261,1244,.052,.92,64)
        self.rub(334.4,-.21,.251,.243,784,4681,.021,1.46,72)


    def springs(self):
        self.plate(357, -.51, .54, .97, .35)
        self.plate(362, .53, .64, 1.07, .31)
        self.plate(366, .02, .961, .78, .42)
        self.modes(366.48, -.18, .31, CRATE, .92, 1.61, .24, .53)
        self.modes(367.18, .14, .24, TRAY, 1., .88, -.31, .1)
        # Steel spring unloads; progressively shorter rattles of the tray stop.
        for j, f in enumerate((368.06,368.78,369.21,369.55,369.79)):
            self.modes(f,.17*(-1)**j,.149*.75**j,TRAY,
                       1.1+j*.031,.26,.03,.34)
        self.drops(366.34, -.04, .087, .252, 21, 1.1, .68)
        self.leaves(368.51, .03, .154, .154)

    def slow_motion(self):
        self.modes(420.18, .14, .128, SHELL, .39, 3.62, .09, .16)
        self.rub(420.31, .12, .112, .118, 330, 1964, .008, 2., 38)
        self.grain(423.55, .05, .124, .142, 25, 948, 5594, 1., 1.4)
        self.grain(427.16, .16, .087, .146, 15, 608, 3128, .82, 1.75)
        self.husk(431.57, .19, .192, .65)
        self.wet(432.58, .17, .21, .71, 2.7)
        self.drops(432.93, .06, .156, .151, 9, .61, .22, 1.66)
        self.drops(433.7, -.13, .079, .199, 13, .81, .32, 1.1)
        # The broad fish cheek seals first. A short suction release trails the slap.
        self.wet(445, -.62, .49, .74, 1.58)
        self.grain(445, -.55, .254, .034, 43, 1200, 8109, 1.62, .89)
        self.rub(445.31, -.64, .204, .176, 119, 638, .014, 2.64, 53)
        self.drops(446.55, -.51, .123, .128, 12, .62, .32, .92)
        self.grain(447.28, -.5, .089, .117, 41, 861, 3120, 1.26, 1.44)

    def split(self):
        # Fingers close in stereo around the stalk, followed by the leaf blades.
        self.leaves(526.89, -.17, .18, .102)
        for f,p in ((527.998,-.31),(528.164,.31)):
            self.modes(f,p,.38,SKIN,1.43,.77,.21,.16)
            self.modes(f+.06,p,.25,STEM,1.02,1.17,.11,.39)
            self.grain(f,p,.337,.068,103,672,6232,1.97,.81)
            self.leaves(f+.16,p,.28,.154)
        self.leaves(530.72,-.17,.177,.137)

        # Fibres fail one at a time. Increase the rate and the stress, then stop.
        pulls = (602.06,603.13,605.81,608.5,609.64,611.63,613.39,615.71,
                 617.93,618.55,619.57,620.11,621.3,621.99,622.46,622.98)
        for i, f in enumerate(pulls):
            u = i/(len(pulls)-1)
            p = (-1)**i * (.05+.22*u)
            g = (.112+.14*u) * (1.34 if i in (1,5,8,12) else .81)
            self.modes(f,p,g*.81,STEM,.65+.73*u,.64+.21*u,.18,.39)
            self.grain(f,p,g,.029-.01*u,17+i,768,8576,1.62,.87-.44*u)
            if i < 13:
                self.grain(f+.12,-p,g*.5,.063,33,287,2387,.66,1.4)
                self.rub(f+.05,p,g*.31,.074,324,1952,.021,2.1,132)
        self.leaves(607.4, .09, .081, .27)
        self.leaves(617.87, -.11, .117, .15)
        # Preserve the two-frame vacuum before the paper tie and stem split.
        self.modes(626, .014, .51, STEM, .61, 1.66, .25, .41)
        self.grain(626, -.05, .63, .04, 117, 911, 10122, 2.2, .49)
        self.grain(626.013, .04, .55, .054, 55, 216, 1934, 1.88, 1.15)
        for d in (-1,1):
            self.modes(626.22+.04*d,d*.2,.26,STEM,1.+d*.28,.95,-.26,.33)
            self.grain(626.34,d*.36,.29,.084,176,413,7194,1.77,1.07)
            self.leaves(626.9,d*.61,.194,.192)
            self.drops(627.22,d*.41,.063,.127,8,1.03,.3)

    def baskets(self):
        # Ribbed tomato bin, compression of soft produce, several rolling fruits.
        self.modes(654, -.72, .54, CRATE, .89, 1.57, -.11, .21)
        self.rub(654.07, -.73, .36, .12, 150, 1348, .001, 3.9, 108)
        self.grain(654.12, -.69, .28, .072, 49, 605, 4272, 1.46, .99)
        self.wet(654.8, -.65, .21, .66, 1.31)
        for f in (655.24,655.62,657.35,658.3,660.48,662.6,663.46):
            self.modes(f, self.rand(-.87,-.37), self.rand(.089,.19),
                       CRATE, self.rand(.85,1.62), .74, .16, .18)
        self.leaves(655.71, -.65, .179, .27)
        # Right basket contains fish and standing water rather than rolling fruit.
        self.modes(656.6, .73, .53, CRATE, 1.16, 1.31, -.14, .33)
        self.water(656.65, .64, .41, .296, -.38)
        self.wet(657.66, .66, .29, .79, 1.21)
        self.modes(659.26, .69, .18, CRATE, 1.23, .86, -.06, .27)
        self.drops(660.48, .69, .088, .217, 13, 1.02, .42)
        self.modes(663.83,-.74,.205,CRATE,.74,1.,-.07,.19)
        self.wet(665.61,.69,.183,.89,1.)

    def last_customer(self):
        self.plate(693, 0, .555, .93, .68)
        self.modes(693.04, .06, .23, STEM, .77, 1.63, .06, .35)
        self.leaves(693.09, -.08, .27, .137)
        self.drops(693.18, .09, .091, .123, 9, 1.71, .42)
        self.plate(699, -.06, .197, 1.03, .42)
        self.plate(703, .07, .104, 1.09, .34)
        self.modes(729, .07, .38, BILL, 1., 1., .05, .21)
        self.modes(729.22, .06, .22, BILL, 1.32, .54, .09, .41)
        self.grain(729.12, 0., .21, .035, 29, 1581, 7356, 1.3)
        self.modes(729.17, -.03, .165, STEM, .94, 1.44, 0., .46)
        self.leaves(729.36, -.06, .19, .132)
        self.leaves(731.74, .1, .119, .093)


def render():
    f = Foley()
    f.shoulder_and_fish()
    f.eggs_and_film()
    f.springs()
    f.slow_motion()
    f.split()
    f.baskets()
    f.last_customer()
    x = band(f.audio, 65, 14800)
    # Let even the high-pass filter tail clear before the silent frames.
    x[:,623*SPF:624*SPF] *= np.cos(np.linspace(0,np.pi/2,SPF))**2
    x[:,624*SPF:626*SPF] = 0
    return x.astype(np.float32)
