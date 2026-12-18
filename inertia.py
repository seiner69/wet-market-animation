"""Market, 24 fps. A dry stereo stem for moving cloth and displaced air.

The knots are sampled and simplified screen tracks (x in the 1920px render,
depth expressed as proximity to the lens, speed/drag as relative energy).
They come from air_swing, strain.Coil, rushbody and recoil.launch.  Stereo
trajectories are attached to the moving part, not to a scene's camera pan.
All sources are made here, with no music, sampled effects or noise bed.
"""
import numpy as np
from scipy.interpolate import PchipInterpolator
from scipy.signal import butter, sosfilt, lfilter

SR = 48000
SPF = SR // 24
DURATION = 36


def _unit(x):
    return x / (1.e-8 + np.sqrt(np.mean(x * x)))


def _band(x, f, mode='lowpass', order=2):
    return sosfilt(butter(order, f, btype=mode, fs=SR, output='sos'), x)


def _pile(gen, length, rate):
    """A sparse train of short pressure impulses, rather than a noise loop."""
    x = np.zeros(length)
    count = max(6, int(length * rate / SR))
    ids = gen.integers(0, length, count)
    amp = gen.uniform(.48, 1.08, count) * gen.choice((-1., 1.), count)
    np.add.at(x, ids, amp)
    return x


def _modes(excitation, modes, scale):
    # Nonperiodic strokes excite a bank of broad, short-lived modes.
    y = np.zeros_like(excitation)
    for freq, q, gain in modes:
        omega = 2 * np.pi * freq * scale / SR
        r = np.exp(-.5 * omega / q)
        y += gain * _unit(lfilter([1., 0., -1.], [1., -2*r*np.cos(omega), r*r], excitation))
    return _unit(y)


def _curl(gen, n, frequency):
    # Slowly wandering pressure rolling off the moving sleeve.
    knots = np.arange(-1., n*frequency/SR + 2.)
    return np.interp(np.arange(n)*(frequency/SR), knots, gen.uniform(-1., 1., len(knots)))


def _fibres(gen, n, fabric):
    """Short densities of threads snag then release at unequal intervals."""
    x = np.zeros(n)
    tick = 0
    while tick < n:
        span = int(gen.uniform(.009, .035)*SR)
        pos = gen.uniform(0., 1., int(gen.integers(11, 48))) ** 1.47
        ids = tick + (span * pos).astype(int)
        a = gen.uniform(.35, 1.) * gen.choice([-1., 1.], len(ids)) * (1. - pos)
        np.add.at(x, ids[ids<n], a[ids<n])
        tick += int(gen.uniform(.005, .015 if fabric else .021)*SR)
    shell = [(1350, 1.54, .64), (2390, 1.8, .82), (3840, 2.08, .92), (6640, 1.72, .72)]
    cotton = [(940, 1.25, .87), (1590, 1.58, .87), (2690, 1.4, .64), (4670, 1.85, .37)]
    y = _modes(x, shell if fabric else cotton, gen.uniform(.94, 1.09))
    return _unit(_band(y, (812., 8320.), 'bandpass'))


def _sweep(gen, kind, f, screen_x, near, drag):
    """Make the air, cloth and short reflections for a single moving part."""
    fabric = kind in ('shell', 'flickB')
    hem = kind in ('flickR', 'flickB')
    sole = kind in ('soleR', 'soleB')
    palm = kind == 'palm'
    # The approach and the return have different sign and slope. Keep
    # pressure arriving early on approach, late on departure. A small extra
    # term tracks the lateral crossing even for nearly level paths.
    pan = .944*np.tanh((screen_x-960.)/541.)
    distance = (1.-near) + .34*pan*pan
    radial = -SR*np.gradient(distance)
    rate = 1. + (.31 if sole or palm else .225)*np.tanh(radial*.228)
    rate *= 1. + .12*(drag-.54) + .041*_curl(gen,len(f),26.)
    pos = np.cumsum(rate) + 1736.
    n = int(pos[-1]) + 6
    px = np.arange(n)
    source = lambda a: np.interp(pos, px, a)
    size = (.69 if palm else .79 if sole else 1.46 if hem else 1.)
    size *= (1.12 if fabric or kind == 'soleB' else .94)*gen.uniform(.94,1.09)
    pressure = _pile(gen, n, 1180.)
    gust = _modes(pressure, [(146,1.35,.74),(226,1.97,1.),(383,1.42,.83),(579,1.4,.31)], size)
    wake = _modes(_pile(gen, n, 3050.), [(440,1.92,.72),(713,2.4,.78),(1220,1.68,.63),(1970,1.12,.38)], size)
    gust = source(_unit(_band(gust,(78,585),'bandpass')))
    wake = source(_unit(_band(wake,(258,3720),'bandpass')))
    ripple = source(_fibres(gen,n,fabric))
    if sole or palm:
        # Low, very short pressure swell as a large surface eclipses the lens.
        swell = _modes(_pile(gen, n, 387.), [(106,2.2,.74),(155,1.85,.57),(201,1.81,.23)], 1.)
        gust += (.66 if palm else .47)*source(_unit(_band(swell,(62,276),'bandpass')))*near**2
    flutter = _curl(gen, len(f), 45. if fabric else 31.)
    seam = _curl(gen, len(f), 73.)
    low = .27 if hem else 1.02 if palm else .86 if sole else .68
    rough = 1.21 if hem else .17 if palm else .28 if sole else .57 if fabric else .49
    mix = low*gust*(.83+.2*flutter)
    mix += wake*(.36+.29*drag)*(.86+.26*seam)
    mix += rough*ripple*(.31+.77*near)*(.91+.46*flutter+.17*seam)
    if sole or hem:
        # A fold snaps a few milliseconds before maximum tension and drags
        # a few fibers with it. A nonperiodic taper avoids a tonal zipper.
        peak = f[np.argmax(drag)] - gen.uniform(.06,.32)
        bite = np.exp(-((f-peak)/(.19 if hem else .34))**2)
        mix += bite*(.48*gust+.49*wake+.68*ripple)
    tone = _band(np.tanh(.62*mix), (70, 9750), 'bandpass')
    air = _band(tone, 1680)
    tone = air + (.33+.67*near)*(tone-air)
    t = np.arange(len(f))/SR
    taper = np.minimum(1., np.minimum(t/.008,(t[-1]-t)/.012)).clip(0)
    env = drag*(.46+.54*near**.72)*(taper*taper*(3.-2.*taper))
    mono = tone * env
    # Equal-power travel, mild interaural delay on treble only. Bass remains
    # coherent at the centre when the phone speaker collapses L and R.
    axis = np.arange(len(f))
    bass = _band(mono, 721.)
    treble = mono-bass
    out = np.zeros((2,len(f)))
    for side in (-1,1):
        far = np.maximum(0., -side*pan)
        g = np.sqrt(.5*(1.+side*pan))
        detail = np.interp(axis-far*SR*.00032,axis,treble,left=0,right=0)
        out[(side+1)//2] = (bass + detail*(1.-.26*far))*g
    # Very short early reflections from the stalls. No long reverb tail.
    direct = out.copy()
    for delay,level,flip in ((.009,.108,1),(.017,.071,0),(.029,.047,1)):
        shift = int(SR * delay*gen.uniform(.89,1.09))
        if shift < len(f):
            above = direct[::-1] if flip else direct
            out[:,shift:] += level * _band(above[:,:-shift], 3420.)
    out *= np.minimum(1.,(t[-1]-t)/.009)**2
    return out / (1.e-8 + np.max(np.abs(out)))


def _cues():
    # Kind, dry peak, (absolute frame, image x, proximity, drag).
    # Run-up, sleeves meeting at 216, then opposing escapes.
    yield 'cotton',.157,[(168,-120,.33,0),(172,64,.51,.71),(176,415,.71,1),(181,696,.6,.37),(185,839,.51,0)]
    yield 'shell',.115,[(169,350,.27,0),(173,627,.43,.56),(177,1047,.54,1),(182,1254,.41,0)]
    yield 'flickR',.104,[(189,894,.44,0),(193.2,769,.67,1),(195,647,.44,0)]
    yield 'flickB',.086,[(196,1238,.37,0),(198.4,1120,.51,1),(201,996,.33,0)]
    yield 'cotton',.171,[(205,503,.44,0),(210,709,.57,.39),(214,796,.87,1),(216,913,.74,0)]
    yield 'flickB',.174,[(212,1096,.55,0),(215,978,.94,1),(216.8,940,.72,0)]
    yield 'shell',.187,[(217,1126,.56,0),(221,918,.69,.51),(225,651,.89,1),(230,399,.55,.63),(236,10,.18,0)]
    yield 'cotton',.194,[(217,821,.61,0),(221,1056,.85,1),(226,1321,.69,.22),(229,1190,.56,0)]
    yield 'flickR',.147,[(230,1179,.47,0),(234.8,1390,.83,1),(239,1990,.33,0)]
    # A backwards flip over the egg tray.
    yield 'shell',.166,[(306.9,914,.33,0),(309.3,663,.68,1),(312,788,.42,.19),(314,1064,.38,0)]
    yield 'flickB',.146,[(313.4,1182,.48,0),(315.6,894,.9,1),(317.4,712,.5,.16),(319,783,.49,0)]
    yield 'shell',.095,[(318,728,.41,0),(321,923,.59,1),(324,1081,.21,0)]
    # First orbit. The teal torso leads right-to-left, followed by the red one.
    yield 'flickR',.146,[(384,-123,.6,0),(388,14,.75,.54),(391.2,245,.78,1),(394,606,.42,0)]
    yield 'flickB',.105,[(387,1972,.47,0),(391,1820,.61,.49),(393.7,1498,.77,1),(396,1201,.58,0)]
    yield 'shell',.282,[(393,1580,.38,0),(396,1410,.71,.4),(399.6,962,.91,1),(402,476,.63,.67),(405,326,.27,0)]
    yield 'cotton',.102,[(397,475,.21,0),(400.8,928,.38,.87),(403,1404,.72,.57),(405,1589,.82,0)]
    yield 'flickB',.119,[(399,1278,.56,0),(401.8,715,.88,1),(403.8,474,.43,0)]
    yield 'cotton',.308,[(403.4,1620,.53,0),(405.9,1381,.91,.56),(408,932,.97,1),(410.7,555,.61,.56),(414.2,227,.29,0)]
    yield 'shell',.084,[(406,411,.3,0),(409,907,.53,1),(412,1340,.61,.64),(415,1511,.47,0)]
    yield 'flickR',.169,[(408,1054,.74,0),(410.9,858,.79,1),(414,257,.48,0)]
    # Grab and recoil. Leave a hole at the egg crack and at the fish contact.
    yield 'shell',.195,[(413.7,1416,.38,0),(417.4,1098,.74,1),(419.2,960,.76,.29),(420,942,.75,0)]
    yield 'flickR',.129,[(421.4,890,.42,0),(424.9,803,.77,1),(427,722,.64,0)]
    yield 'flickB',.115,[(427.9,1043,.57,0),(430.5,1109,.86,1),(431.7,1132,.81,0)]
    yield 'shell',.176,[(434,1211,.87,0),(437,1341,.77,1),(440,1500,.41,.44),(443,1614,.24,0)]
    yield 'cotton',.19,[(445.5,537,.76,0),(447.8,310,.89,1),(450,247,.41,.32),(451.6,351,.32,0)]
    # Second orbit, reverse pitch travel. Red passes close, then blue.
    yield 'cotton',.32,[(449.9,263,.46,0),(453.6,686,.72,.54),(456,1142,.97,1),(457.6,1509,.61,.78),(460.8,1587,.31,0)]
    yield 'flickB',.102,[(452,1495,.42,0),(455.8,787,.76,1),(458.4,361,.33,0)]
    yield 'flickR',.167,[(455.8,763,.49,0),(458.7,1320,.89,1),(461.3,1477,.37,0)]
    yield 'shell',.325,[(459.4,369,.45,0),(461,730,.81,.6),(463.1,1100,.94,1),(465,1531,.64,.61),(467.3,1711,.32,0)]
    # The huge palm reaches 5.16x at 471; its centre reverses at 474.
    yield 'palm',.535,[(465.4,1554,.16,0),(468,1282,.64,.56),(470.3,1024,.98,1),(471.2,864,1,.96),(473.8,706,.65,.49),(477.2,986,.22,0)]
    yield 'flickB',.183,[(467,1797,.24,0),(469.7,1541,.87,1),(471.4,1126,.85,.29),(473.5,866,.48,0)]
    yield 'shell',.154,[(475.8,850,.67,0),(478.7,1163,.69,1),(481.4,1379,.4,.55),(484,1448,.19,0)]
    yield 'flickR',.109,[(486,541,.31,0),(489,604,.58,1),(492,658,.32,0)]
    yield 'flickB',.123,[(490.2,1439,.36,0),(494,1324,.63,1),(496.8,1207,.54,0)]
    yield 'cotton',.179,[(496,276,.48,0),(499.1,439,.85,1),(502,558,.54,0)]
    yield 'palm',.523,[(498.5,631,.12,0),(500.7,705,.58,.47),(502.8,698,1,1),(503.7,818,.87,.46),(504.99,964,.55,0)]

    # Two tugs. The other aunt's loose arm leads her head by 2–3 frames.
    yield 'flickR',.196,[(537,258,.52,0),(539.1,503,.96,1),(541,456,.59,0)]
    yield 'cotton',.204,[(540.4,790,.38,0),(544,534,.75,.71),(546.6,299,.94,1),(549,256,.55,.31),(551,346,.48,0)]
    yield 'shell',.171,[(541,1411,.31,0),(545,1318,.71,.96),(547.9,1518,.6,.54),(550,1744,.41,0)]
    yield 'flickB',.157,[(547,1257,.47,0),(549.2,1439,.71,1),(551.5,1707,.3,0)]
    yield 'flickB',.201,[(554,1651,.41,0),(557.6,1347,.89,1),(560,1443,.56,0)]
    yield 'shell',.212,[(560,1087,.38,0),(563.5,1297,.7,.53),(566.7,1584,.92,1),(569.5,1688,.71,.39),(571,1597,.55,0)]
    yield 'cotton',.178,[(561,412,.41,0),(565,605,.76,1),(568,442,.62,.36),(571,184,.27,0)]
    yield 'flickR',.154,[(568,548,.29,0),(570,265,.81,1),(573.9,112,.34,0)]
    # Overhead. Each sole moves across the screen after its maximum enlargement.
    yield 'shell',.151,[(575.8,1571,.22,0),(579.5,1698,.69,1),(582.6,1450,.35,0)]
    yield 'soleR',.524,[(578.6,455,.17,0),(581,351,.62,.46),(583.1,460,1,1),(584.3,658,.9,.89),(585.9,1020,.63,.7),(587.4,1370,.35,.31),(589,1604,.24,0)]
    yield 'flickR',.166,[(581,479,.4,0),(584,635,.91,1),(586.7,1136,.67,.36),(589.3,1413,.42,0)]
    yield 'cotton',.174,[(584,730,.47,0),(587.8,1160,.83,1),(591.2,1490,.71,.51),(594,1512,.33,0)]
    yield 'soleB',.54,[(587,1178,.16,0),(589,744,.43,.32),(590.2,571,.78,.69),(591.9,606,1,1),(593.6,810,.86,.88),(595,1150,.51,.59),(597.5,1632,.23,0)]
    yield 'flickB',.18,[(589.2,794,.37,0),(592.4,612,.89,1),(594,803,.71,.47),(596.2,1306,.41,0)]
    yield 'shell',.21,[(596.2,405,.37,0),(599,831,.72,.67),(601.3,1203,.91,1),(603.8,1457,.74,.44),(607.9,1792,.24,0)]
    yield 'cotton',.143,[(599,1483,.27,0),(602.7,942,.64,1),(605,561,.48,.47),(607.7,245,.25,0)]
    # Goose chase. Only the two sleeves; no bird, feathers or impacts.
    yield 'cotton',.163,[(788.9,307,.26,0),(792,534,.67,.65),(795,907,.81,1),(798.4,1035,.33,0)]
    yield 'flickR',.112,[(794.5,762,.41,0),(796.8,960,.73,1),(798.8,1078,.44,0)]
    yield 'shell',.183,[(794.1,1718,.22,0),(797.6,1384,.76,.74),(799,1186,.83,1),(800.9,1026,.6,0)]
    yield 'cotton',.186,[(802.1,1020,.33,0),(806.7,817,.93,1),(810,487,.67,.42),(812,108,.29,0)]
    yield 'shell',.198,[(804.3,1466,.46,0),(807.9,1342,.87,1),(810,1184,.77,.74),(813.9,928,.32,0)]


def render():
    """Return deterministic dry stereo, (2, 1728000), float32 at 48 kHz."""
    stem = np.zeros((2, SR * DURATION),np.float32)
    for j, (kind, peak, knots) in enumerate(_cues()):
        gen = np.random.default_rng(77010+j)
        tracks = np.array(knots)
        left, right = np.rint(tracks[[0,-1],0]*SPF).astype(int)
        frames = np.arange(left,right)/SPF
        x, near, drag = PchipInterpolator(tracks[:,0],tracks[:,1:],axis=0)(frames).T
        y = _sweep(gen,kind,frames,x,near,drag)
        stem[:,left:right] += peak*y
    # Cap the supporting passages independently across their silent boundaries,
    # preserving each sweep's attack and the relationship between channels.
    stem *= .5498 / np.max(np.abs(stem))
    for start, end in ((168,240), (306,325), (537,575), (788,815)):
        clip = stem[:,start*SPF:end*SPF]
        clip *= min(1., .20/np.max(np.abs(clip)))
    return stem
