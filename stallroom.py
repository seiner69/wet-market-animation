"""菜市场 | Distant market layer. One frame = 2000 samples.

No recorded voices or samples. Two independent sound fields under the tin roof:
a wash of filtered, slowly moving sound and several much closer resonant objects.
render() makes the isolated stereo stem. It never touches the score or its RNG.
"""
import numpy as np
from scipy import signal

SR = 48000
SPF = SR // 24
LENGTH = 36 * SR
TAU = 2 * np.pi


def _ease(u):
    v = np.clip(u, 0., 1.)
    return v*v*(3.-2.*v)


def _env(t, attack, release):
    return _ease(t/attack) * _ease((t[-1]-t)/release)


def _rms(y):
    return np.sqrt(np.mean(np.square(y)) + 1e-18)


def _noise(rng, n, lo, hi, rate=SR):
    sos = signal.butter(2, [lo, hi], 'bandpass', fs=rate, output='sos')
    y = signal.sosfilt(sos, rng.standard_normal(n))
    return y / _rms(y)


def _swell(rng, n, seconds, rate):
    """Independent, non-looping level changes at the back of a stall."""
    t = np.arange(n) / (rate * seconds)
    j = t.astype(np.int32)
    v = rng.uniform(-1., 1., j[-1]+2)
    return v[j] + (v[j+1]-v[j]) * _ease(t-j)


def _pan(dst, offset, y, position, level=1.):
    theta = (position+1.) * np.pi*.25
    dst[0, offset:offset+len(y)] += level*y*np.cos(theta)
    dst[1, offset:offset+len(y)] += level*y*np.sin(theta)


def _flurry(rng, n, rate):
    # Distant shifting resonances under a hard roof. Hundreds of overlapping
    # clusters are too short and inharmonic to carry words or a clear voice.
    y = np.zeros((2, n))
    for _ in range(round(n/rate * 45)):
        size = int(rng.uniform(.122,.396)*rate)
        pos = rng.integers(0,n-size)
        t = np.arange(size)/rate
        u = t/t[-1]
        base = rng.uniform(124,256)
        sweep = rng.uniform(-.23,.21)
        base *= 1+.08*np.sin(14*t+rng.random()*6.28) + sweep*u
        center = TAU/rate*np.cumsum(base)
        bend = rng.uniform(1.7,3.4)
        ring = rng.uniform(4.2,6.4)
        y0 = np.zeros(size)
        for j in range(1,9):
            power = np.exp(-.61*(j-bend)**2) + .55*np.exp(-.38*(j-ring)**2)
            # The frequency scatter is independent within every cluster.
            phase = center*(j+rng.uniform(-.14,.14))
            phase += rng.random()*TAU + np.cumsum(rng.standard_normal(size))*.092
            y0 += power*np.sin(phase)
        y0 *= np.sin(np.pi*u)**1.56*(1+.16*np.cos(t*rng.uniform(29,88)))
        _pan(y, pos, y0, rng.uniform(-.93,.93), rng.uniform(.51,1.17))
    return y/_rms(y)


def _arcade(rng, n):
    # A diffuse bed of stalls and awnings under the moving resonances.
    rate = SR // 4
    m = n // 4
    field = np.zeros((2, m))
    for j in range(12):
        drift = _swell(rng, m, rng.uniform(.78, 2.4), rate)
        bustle = _swell(rng, m, rng.uniform(.13, .38), rate)
        lid = _swell(rng, m, rng.uniform(.21, .65), rate)
        f = rng.uniform(228, 575)
        y = _noise(rng, m, f*.71, f*1.35, rate)
        y += .67*_noise(rng, m, f*1.85, f*2.83, rate)*(1+.41*lid)
        y += .28*_noise(rng, m, 1493, 2931, rate)*(1-.55*lid)
        y *= (.69+.46*drift)*(.83+.63*bustle)
        _pan(field, 0, y, .79*(1-2*(j%2))+.16*drift)
    for side in range(2):
        # The hiss from the awnings breathes independently of the low rumble.
        air = _noise(rng, m, 2019, 4855, rate)
        wheel = _noise(rng, m, 118, 195, rate)
        field[side] += .27*air*(1+.67*_swell(rng, m, .67, rate))
        field[side] += .57*wheel*(1+.43*_swell(rng, m, 2.6, rate))
    field = .36*field/_rms(field) + .94*_flurry(rng,m,rate)
    field = signal.resample_poly(field, 4, 1, axis=1)
    return field / _rms(field)


def _time(seconds):
    return np.arange(round(SR*seconds)) / SR


def _modes(t, modes, scale=1., attack=.0019):
    y = np.zeros_like(t)
    for j,(frequency, amplitude, decay) in enumerate(modes):
        # The striker pulls each mode up very slightly in its first milliseconds.
        phase = TAU*frequency*scale*(t-.000052*np.exp(-t*169))
        y += amplitude * np.sin(phase+j*1.33) * np.exp(-t/decay)
    return y*_env(t, attack, min(.081, .27*t[-1]))


def _bell(rng, dst, start, level, pan, speed):
    # A hand-operated bicycle bell, not a pair of tuned synth notes. The
    # clapper brushes the edge twice. Slightly split modes produce beating.
    for j,delay in enumerate((0., 3.52)):
        t = _time(1.36)
        modes = [(1559, .54, .218), (1566.2, .17, .258),
                 (2347, .84 if not j else .68, .323),
                 (2356.4, .36, .265), (3594, .37, .156),
                 (4483, .29 if not j else .47, .105),
                 (5840, .17, .055), (6933, .085, .035)]
        y = _modes(t, modes, 1.0018-.0037*j)
        y += .28*_noise(rng, len(t), 2396, 6860)*np.exp(-t*173)*_env(t,.0005,.07)
        y += .17*_modes(t, [(566,.87,.017),(907,.64,.013)], attack=.0007)
        f = start+delay
        _pan(dst, round(f*SPF), y, pan+speed*(delay/24+t), level*(1-.11*j))
        # Pawl slips just before the bell.
        u = _time(.054)
        tick = _noise(rng, len(u), 910, 4350)*_env(u,.001,.023)*np.exp(-u*112)
        _pan(dst, round((f-.35)*SPF), tick, pan, .102*level)


def _bowls(rng, dst, frame, level, pan):
    # Two nested porcelain bowls touch again as the top one settles.
    t = _time(.54)
    for j,dt in enumerate((0., 1.72, 2.35)):
        y = _modes(t, [(1084,.34,.032), (2083,.85,.077),
                       (3312,.45,.112), (4197,.32,.046),
                       (6158,.15,.023)], (1.,1.115,1.111)[j],.0011)
        y += .49*_noise(rng,len(t),850,5800)*_env(t,.0007,.055)*np.exp(-t*128)
        _pan(dst, round((frame+dt)*SPF), y, pan, level*(1.,.66,.23)[j])


def _tray(dst, frame, level, pan):
    # Only sympathetic vibration. The actual impact lives in the foley stem.
    t = _time(.72)
    y = _modes(t, [(476,.69,.128), (706,.4,.151), (832,.3,.196),
                   (1262,.39,.121), (1659,.21,.105), (1668,.18,.107),
                   (2594,.16,.081)], attack=.026)
    _pan(dst, round(frame*SPF), y, pan, level)


def _barrow(rng, dst, frame, seconds, direction, level):
    # Eccentric wheel, rough paving and axle friction. Speed decreases as
    # the trolley passes. Rotation, cart noise and squeal share this clock.
    t = _time(seconds)
    u = t / seconds
    pan = direction*.87*np.tanh(4.05*(u-.49))
    distance = 1./np.sqrt(1.+(3.35*(u-.46))**2)
    turns = 5.6*u - .82*u*u + .024*np.sin(17*u)
    roll = _noise(rng, len(t), 124, 347) + .43*_noise(rng,len(t),419,1083)
    rumble = .16*roll*(.73+.27*np.cos(TAU*turns))
    rumble += .051*_noise(rng,len(t),1180,2830)*np.cos(TAU*turns*2)**4
    ridge = np.maximum(np.cos(TAU*(turns-.24)),0.)**7
    friction = 1060.+124*np.sin(TAU*(turns-.13))+15*np.sin(169*t)
    ph = TAU/SR*np.cumsum(friction)
    squeak = np.sin(ph)+.29*np.sin(2*ph+.3)+.13*np.sin(3*ph)
    squeak += .33*_noise(rng,len(t),824,1526)
    y = rumble + .47*ridge*squeak*(.63+.3*np.sin(19*u))
    y *= distance*_env(t,.28,.43)
    _pan(dst, round(frame*SPF), y, pan, level)
    # The same two wheels hit a single seam, with the rear wheel late.
    tick = _time(.144)
    for lag, gain in ((.393,1.),(.517,.76)):
        i = round(lag*len(t))
        y = _modes(tick, [(140,.36,.041), (324,.46,.025),
                          (1470,.29,.022), (2857,.15,.047)])
        y += .4*_noise(rng,len(tick),231,1359)*np.exp(-tick*63)*_env(tick,.001,.02)
        _pan(dst, round(frame*SPF)+i, y, pan[i], level*gain)


def _roof(rng, field):
    # Short cross-aisle echoes and a diffuse, high-frequency-damped tail.
    t = _time(.48)
    common = field.sum(axis=0)*.5
    for side in range(2):
        ir = _noise(rng,len(t),297,5058)*_env(t,.054,.12)*np.exp(-t*14)
        ir *= .28 / np.linalg.norm(ir)
        for dt,strength in ((.014,.13),(.021,-.119),(.034,.08),(.047,.084)):
            ir[round((dt+rng.uniform(0.,.005))*SR)] += strength
        field[side] += signal.fftconvolve(common, ir, mode='full')[:len(common)]
    return field


def render():
    rng = np.random.default_rng(713428)
    # Work only on the two audible regions. Leave the sky sequence and
    # title card strictly silent, including the last part of the reverb.
    room = np.zeros((2,LENGTH))
    props = np.zeros_like(room)
    _bell(rng, props, 5.27, 1., .53, -.38)
    _bowls(rng, props, 30.36, .41, -.58)
    _barrow(rng, props, 84.6, 2.07, 1, .84)
    _bowls(rng, props, 270.7, .28, .57)
    _tray(props, 357.8, .19, -.39)
    _tray(props, 366.66, .25, .14)
    _barrow(rng, props, 668.6, 1.52, -1, .36)
    _bell(rng, props, 681.18, .43, -.58, .21)
    _tray(props, 694.23, .18, .18)
    for start, stop, points in (
        (0, 384, ((0,1.15),(19,1.12),(47,.58),(75,.32),(93,.77),
                  (117,1.11),(143,.61),(192,.56),(236,.39),(279,.68),
                  (324,.48),(343,.79),(361,.49),(384,.11))),
        (668, 815, ((668,.24),(681,.89),(696,1.11),(705,1.07),
                    (714,.49),(725,.16),(730,.04),(739,.04),(757,.48),
                    (777,.61),(792,.44),(815,.08)))):
        sl = slice(start*SPF,stop*SPF)
        n = sl.stop-sl.start
        t = np.arange(n)/SR
        curve = np.interp(start+t*24,*zip(*points))
        env = _env(t,.016 if not start else .34,.53)
        room[:,sl] = _arcade(rng,n) * (env*curve)
        props[:,sl] = _roof(rng,props[:,sl]) * env
    # Independent, linear gains keep quiet textures present under the bell
    # without compression or a limiter on the room.
    room *= .0091 / _rms(room)
    props *= .129 / np.max(np.abs(props))
    return (room + props).astype(np.float32)
