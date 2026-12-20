"""A1 The backpack: score, foley and voice → out/mix.wav (48 kHz stereo, exactly 15.000 s, rendered as a loop).

Everything is synthesised (no sample downloads). 128 BPM, 32 beats, E minor.
Run from anywhere: LIB must point at the Lemo-Opuscar library (build.sh sets it).
"""
import json, os, sys
import numpy as np
import soundfile as sf
import soxr

LIB = os.environ.get('LIB', '/root/lemo-opuscar')
sys.path.insert(0, os.path.join(LIB, 'core', 'audio'))
import sfx
from sfx import SR, t_, env_exp, bp, lp, hp, add, norm

HERE = os.path.dirname(os.path.abspath(__file__))
DUR, TAIL = 15.0, 3.0
BEAT = 60 / 128
B = lambda n: n * BEAT
rng = np.random.default_rng(11)
N = int((DUR + TAIL) * SR)

music = np.zeros((N, 2)); drums = np.zeros((N, 2)); fol = np.zeros((N, 2)); vox = np.zeros((N, 2)); amb = np.zeros((N, 2))

def mtof(m): return 440 * 2 ** ((m - 69) / 12)

# ------------------------------------------------------------------ instruments
def kick(v=1):
    d = .32; tt = t_(d); f = 46 + 90 * np.exp(-tt / .035)
    x = np.sin(2 * np.pi * np.cumsum(f) / SR) * env_exp(d, .11) + hp(sfx.noise(d), 3000) * env_exp(d, .003) * .25
    return x * v

def snare(v=1):
    d = .18; tt = t_(d)
    return (bp(sfx.noise(d), 1500, 7500) * env_exp(d, .045) * .8 + np.sin(2 * np.pi * 196 * tt) * env_exp(d, .03) * .6) * v

def hat(v=1, open_=False):
    d = .2 if open_ else .05
    return hp(sfx.noise(d), 7500, 4) * env_exp(d, .07 if open_ else .012) * v

def crash(v=1):
    d = 1.6; tt = t_(d)
    ring = sum(np.sin(2 * np.pi * f * tt + rng.random() * 6) for f in (3170, 4410, 5890, 7230)) * .12
    return (hp(sfx.noise(d), 4500, 2) + ring) * env_exp(d, .45) * v

def bass(m, d, v=1):
    tt = t_(d + .05); f = mtof(m)
    x = sum(a * np.sin(2 * np.pi * f * h * tt) for h, a in ((1, 1), (2, .55), (3, .32), (4, .15)))
    cutoff_env = np.exp(-tt / .09)
    x = lp(x, 900) * (.35 + .65 * cutoff_env)
    e = np.minimum(1, tt / .004) * np.exp(-tt / max(.12, d * .6)); e[int(d * SR):] *= np.linspace(1, 0, len(e) - int(d * SR))
    return x * e * v

def marimba(m, v=1):
    d = .6; tt = t_(d); f = mtof(m)
    x = np.sin(2 * np.pi * f * tt) * env_exp(d, .22) + .45 * np.sin(2 * np.pi * f * 3.93 * tt) * env_exp(d, .04)
    x += hp(sfx.noise(d), 2000) * env_exp(d, .002) * .15
    return x * v

def square(m, d, v=1, duty=.25, vib=0.):
    tt = t_(d); f = mtof(m) * (1 + vib * np.sin(2 * np.pi * 6 * tt))
    ph = np.cumsum(f) / SR % 1
    x = np.where(ph < duty, 1., -1.) * .5
    e = np.minimum(1, tt / .003) * np.minimum(1, (d - tt) / .01).clip(0)
    return lp(x, 6000) * e * v

def chip_arp(notes, step=.035, v=1):
    out = np.zeros(int((len(notes) * step + .05) * SR))
    for i, m in enumerate(notes):
        s = square(m, step * 1.2, 1, .5); a = int(i * step * SR); out[a:a + len(s)] += s[:len(out) - a]
    return out * v

# ------------------------------------------------------------------ score
CH = {0: 40, 1: 40, 2: 36, 3: 38, 4: 45, 5: 40, 6: 36, 7: 38}          # bar → bass root (E E C D Am E C D)
TONES = {40: [64, 67, 71, 74], 36: [64, 67, 72, 76], 38: [66, 69, 74, 78], 45: [64, 69, 72, 76]}
bar_of = lambda b: int(b // 4)

def inside(b, a, z): return a <= b < z
for i in range(64):                                     # 8th-note grid
    b = i / 2; t = B(b); bar = bar_of(b); root = CH[bar]
    drop = inside(b, 14, 15) ; turn = inside(b, 15, 19); stop = inside(b, 19, 20)
    if stop: continue
    # drums
    if not drop and not turn:
        if b == int(b): add(drums, kick(.8), t, 1.0)
        if b % 4 in (1, 3): add(drums, snare(.6), t, 1.0, .05)
        add(drums, hat(.32 if b != int(b) else .22), t, 1.0, .25)
        if b >= 20 and b < 28: add(drums, hat(.16), t + BEAT / 4, 1.0, .3)      # 16ths in the release
        if b % 4 == 3.5: add(drums, hat(.18, True), t, 1.0, .25)
    if turn: add(drums, hat(.2 if b != int(b) else .12), t, 1.0, .25)
    # bass: picked 8ths (pattern R R O R | R O R 5)
    if drop:
        if b == 14: add(music, bass(28, BEAT * 1.9, .9), t, 1.0)                # one held low E
        continue
    if turn:
        if b == int(b): add(music, bass(33, BEAT * .8, .7), t, 1.0)            # quarter pulse on A
        continue
    pat = [0, 0, 12, 0, 0, 12, 0, 7][i % 8]
    add(music, bass(root + pat, BEAT * .45, .66), t, 1.0)
    # marimba ostinato: quarters at the start, 8ths from the first send, back after the pop
    tones = TONES[root]
    if b < 4 and b == int(b): add(music, marimba(tones[int(b) % 3], .45), t, 1.0, -.3)
    if inside(b, 4, 14):
        n = 2 + min(4, int((b - 4) / 2))                                         # one more note per send
        add(music, marimba(tones[(i // 1) % min(n, 4)] + (12 if (i % 8) == 7 else 0), .35 + .03 * n), t, 1.0, -.3)
    if b >= 21: add(music, marimba(tones[i % 4], .4), t, 1.0, -.3)

add(drums, crash(.55), B(20), 1.0, .2)
add(drums, kick(1.0), B(20), 1.0)
# chip lead: Bit's voice, enters a beat before the first hop (J-cut)
LEAD = [(21, 71, .5), (21.5, 76, .5), (22, 79, .5), (22.5, 81, .5), (23, 83, 1), (24, 81, .5), (24.5, 79, .5),
        (25, 76, 1), (26, 79, .5), (26.5, 81, .5), (27, 83, .5), (27.5, 86, 1.5)]
for b, m, dl in LEAD: add(music, square(m, B(dl) * .9, .22, .25, .006), B(b), 1.0, .15)
# room tone (stationary, so the loop seam is inaudible)
rt = lp(sfx.brown(DUR + TAIL), 380) * .018
amb[:len(rt), 0] += rt; amb[:len(rt), 1] += np.roll(rt, 2400)

# ------------------------------------------------------------------ foley from the page's events
ev = json.load(open(os.path.join(HERE, 'events.json')))['ev']
def paper(v=1):
    d = .12; return (hp(sfx.noise(d), 900) * env_exp(d, .018) + sfx.thump(.4, 110)[:int(d * SR)] * .5) * v
def thock(v=1):
    d = .07; tt = t_(d)
    return (lp(sfx.noise(d), 600) * env_exp(d, .012) * .9 + hp(sfx.noise(d), 3500) * env_exp(d, .003) * .5 + np.sin(2 * np.pi * 260 * tt) * env_exp(d, .01) * .4) * v
def tss(v=1):
    d = .14; tt = t_(d); return bp(sfx.noise(d), 3500, 9000) * np.sin(np.pi * tt / d) ** 2 * v
def snick(v=1):
    d = .08; return bp(sfx.noise(d), 2500, 8000) * env_exp(d, .01) * v
def bitstep(heavy=0., v=1):
    return square(52 - 10 * heavy, .045, 1, .5) * (.5 + .7 * heavy) * v
for e in ev:
    t, ty = e['t'], e['type']
    if ty == 'send':
        add(fol, sfx.click(1.7, .2), t, 1.0, -.2); add(fol, sfx.whoosh(.3, .12), t + .02, 1.0, -.1)
    elif ty == 'land':
        i = e['i']; g = .45 + .07 * max(0, i)
        add(fol, paper(g), t, 1.0, -.25)
        if i >= 2: add(fol, sfx.creak(.12 + .05 * i), t + .04, 1.0, -.3)
    elif ty == 'collapse':
        add(fol, sfx.thump(.9, 58), t, 1.0); add(fol, lp(sfx.noise(.4), 900) * env_exp(.4, .08) * .35, t + .01, 1.0)
        add(fol, chip_arp([64, 60, 55, 50], .06, .25), t + .05, 1.0)
    elif ty == 'key':
        add(fol, thock(.55), t + rng.uniform(-.004, .004), 1.0, .1)
    elif ty == 'enter':
        add(fol, thock(.9), t, 1.0, .1); add(fol, sfx.clack(.8, .4), t, 1.0, .1)
    elif ty == 'rowcut':
        add(fol, tss(.16), t - .1, 1.0, -.2 + .06 * e['i'])
    elif ty == 'knifeNum':
        add(fol, snick(.4), t, 1.0, .3)
    elif ty == 'pop':
        add(fol, sfx.pop(.7), t, 1.0)
        for j in range(7): add(fol, paper(.18), t + .03 + j * .035, 1.0, -.6 + .2 * j)
    elif ty == 'jump':
        add(fol, chip_arp([60, 64, 67, 72] if e.get('n') != 2 else [62, 67, 71], .035, .3), t, 1.0, .1)
    elif ty == 'landBit':
        add(fol, square(40, .06, .35, .5), t, 1.0); add(fol, sfx.thump(.25, 90), t, 1.0)
    elif ty == 'step':
        add(fol, bitstep(e.get('heavy', 0), .16), t, 1.0, .05)
    elif ty == 'word' and t > B(29.9):
        add(fol, snick(.12), t, 1.0, -.1)                # headline words snap back in (no voice there)

# ------------------------------------------------------------------ voice
VO = {'v1': .12, 'v2': 2.06, 'v3': 4.55, 'v4': B(15), 'v5': 10.08}
vmask = np.zeros(N)
for vid, at in VO.items():
    x, sr = sf.read(os.path.join(HERE, 'voice', f'{vid}.wav'), dtype='float64')
    if x.ndim > 1: x = x.mean(1)
    x = soxr.resample(x, sr, SR)
    x = sfx.compress(norm(x, .9), thr=.22, ratio=3.2)
    x = hp(x, 90)
    add(vox, x, at, 1.0)
    a = int(at * SR); vmask[a:a + len(x)] = 1

# ducking envelope for music + drums (≈ −9 dB under voice), smoothed
from scipy.ndimage import uniform_filter1d
duck = 1 - .65 * uniform_filter1d(vmask, int(.12 * SR))

def rms(x): return np.sqrt(np.mean(x ** 2) + 1e-12)
mus = (music * .55 + drums * .6)
mus = np.stack([hp(mus[:, c], 42) for c in range(2)], 1)
mus *= duck[:, None]
# balance: voice about 10 dB above the music by RMS while voice plays
vm = vmask > 0
target = rms(vox[vm]) / (10 ** (12 / 20))
mus *= target / max(rms(mus[vm]), 1e-9)
fol *= target / max(rms(fol[fol.any(1)]), 1e-9) * 1.1
mix = mus + fol + vox + amb

# circular: tails past 15 s wrap to the start
L = int(DUR * SR)
out = mix[:L].copy(); out[:N - L] += mix[L:]
out = np.stack([sfx.limit(out[:, c], .89) for c in range(2)], 1)
os.makedirs(os.path.join(HERE, 'out'), exist_ok=True)
sf.write(os.path.join(HERE, 'out', 'mix.wav'), out.astype(np.float32), SR, subtype='FLOAT')
# band energy check: 20-120 Hz against the mean of the 120 Hz-8 kHz octaves (aim: about -3 dB or less)
S = np.abs(np.fft.rfft(out.mean(1))) ** 2; fr = np.fft.rfftfreq(L, 1 / SR)
oct_ = [(120, 250), (250, 500), (500, 1000), (1000, 2000), (2000, 4000), (4000, 8000)]
ref = np.mean([S[(fr >= a) & (fr < b)].sum() for a, b in oct_]); low = S[(fr >= 20) & (fr < 120)].sum() / 2
print(f'mix.wav {L / SR:.3f}s  peak {np.abs(out).max():.2f}  low band {10 * np.log10(low / ref):+.1f} dB vs mids')
