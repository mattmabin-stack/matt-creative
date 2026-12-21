"""Chill hop beat for showreel v4, 115 BPM, synthesized with numpy.
Shape follows the reference: quiet intro, drop on beat 4, breakdown under the
typed "I do..." lines (beats 32-38), re-drop on the wordmark, sparse outro.
python3 beat.py out.wav"""
import sys, wave
import numpy as np

SR = 44100
BEAT = 60 / 115
TOTAL = 72
N = int(SR * TOTAL * BEAT) + SR
L = np.zeros(N); R = np.zeros(N)
SC = np.ones(N)
LM = np.zeros(N); RM = np.zeros(N)  # sidechain gain, ducked by the kick
rng = np.random.default_rng(11)

def tt(d): return np.arange(int(d * SR)) / SR
def at(b): return b * BEAT
def put(sig, t, gl=1.0, gr=None, duck=True):
    gr = gl if gr is None else gr
    i = int(t * SR)
    if i >= N or i < 0: return
    s = sig[: N - i]
    L[i:i + len(s)] += s * gl; R[i:i + len(s)] += s * gr
def putm(sig, t, gl=1.0, gr=None):  # music bus, ducked by the kick
    gr = gl if gr is None else gr
    i = int(t * SR)
    if i >= N or i < 0: return
    s = sig[: N - i]
    LM[i:i + len(s)] += s * gl; RM[i:i + len(s)] += s * gr
def hp(x, k=1):
    for _ in range(k): x = np.diff(x, prepend=0)
    return x

def kick(v=1.0):
    t = tt(0.42)
    f = 44 + 150 * np.exp(-t * 32)
    s = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 6)
    s[:90] += np.linspace(.8, 0, 90) * rng.standard_normal(90)
    return np.tanh(s * 2.2) * v * .9
def duck(t, depth=.75, rel=.22):
    i = int(t * SR); n = int(rel * SR)
    if i >= N: return
    seg = 1 - depth * np.exp(-np.arange(min(n, N - i)) / SR / (rel / 4))
    SC[i:i + len(seg)] = np.minimum(SC[i:i + len(seg)], seg)
def clap(v=1.0):
    t = tt(0.3); n = hp(rng.standard_normal(len(t)), 2) * .35
    env = np.zeros(len(t))
    for d in (0, .011, .022, .034):
        i = int(d * SR); env[i:] = np.maximum(env[i:], np.exp(-t[: len(t) - i] * (60 if d < .03 else 14)))
    return n * env * v
def hat(v=1.0, open_=False):
    t = tt(.28 if open_ else .045)
    return hp(rng.standard_normal(len(t)), 3) * .2 * np.exp(-t * (11 if open_ else 80)) * v
def tick(v=1.0):  # typing / UI click
    t = tt(.02)
    return np.sin(2 * np.pi * 3200 * t) * np.exp(-t * 400) * .5 * v
def blip(f, v=1.0, d=.09):  # glitchy square blip
    t = tt(d)
    return np.sign(np.sin(2 * np.pi * f * t)) * np.exp(-t * 40) * .12 * v
def sub(f, d, v=1.0):
    t = tt(d)
    env = np.minimum(1, t / .01) * np.minimum(1, (d - t) / .03)
    s = np.sin(2 * np.pi * f * t) + .25 * np.sin(2 * np.pi * 2 * f * t) + .08 * np.sin(2 * np.pi * 3 * f * t)
    return np.tanh(s * 1.4) * env * v * .55
def stab(fs, d, v=1.0):  # dark minor chord stab, detuned saws softened
    t = tt(d); s = np.zeros(len(t))
    for f in fs:
        for det in (-.004, 0, .004):
            ph = (f * (1 + det) * t) % 1
            s += (2 * ph - 1)
    s /= 3 * len(fs)
    # crude lowpass by averaging
    k = 12; s = np.convolve(s, np.ones(k) / k, 'same')
    return s * np.exp(-t * 9) * np.minimum(1, t / .004) * v * .35
def pad(fs, d, v=1.0):
    t = tt(d); s = sum(np.sin(2 * np.pi * f * t * (1 + det)) for f in fs for det in (-.003, .003))
    return s / (2 * len(fs)) * np.minimum(1, t / .8) * np.minimum(1, (d - t) / .8) * v
def riser(d, v=1.0):
    t = tt(d); n = hp(rng.standard_normal(len(t)), 2) * .25
    return n * (t / d) ** 2.5 * v
def impact(v=1.0):
    t = tt(1.6)
    f = 30 + 60 * np.exp(-t * 6)
    return (np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 2.5) * .8 + hp(rng.standard_normal(len(t))) * .1 * np.exp(-t * 4)) * v

def hz(n): return 440 * 2 ** ((n - 69) / 12)

# ---- chill hop kit ----
SW = 0.06  # heavy swing on the off 16ths
def t16(b, p): return at(b + p / 4) + (SW if p % 2 else 0)
def lpf(x, k): return np.convolve(x, np.ones(k) / k, 'same')
def dkick(v=1.0):
    t = tt(.35); f = 50 + 70 * np.exp(-t * 25)
    s = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 9)
    return np.tanh(s * 1.5) * v * .8
def dsnare(v=1.0):
    t = tt(.3); n = lpf(rng.standard_normal(len(t)), 4) * .5
    return (n * np.exp(-t * 16) + np.sin(2 * np.pi * 210 * t) * np.exp(-t * 28) * .5) * v * .6
def dhat(v=1.0):
    t = tt(.06); return lpf(hp(rng.standard_normal(len(t)), 2), 2) * .18 * np.exp(-t * 55) * v
def rhodes(fs, d, v=1.0):
    t = tt(d); s = np.zeros(len(t))
    for f in fs:
        s += np.sin(2 * np.pi * f * t + .6 * np.sin(2 * np.pi * f * t) * np.exp(-t * 5))  # bell-ish FM
        s += .2 * np.sin(2 * np.pi * 2 * f * t) * np.exp(-t * 4)
    env = np.minimum(1, t / .006) * np.exp(-t * 1.6) * np.minimum(1, (d - t) / .15)
    return s / len(fs) * env * (1 + .2 * np.sin(2 * np.pi * 4.5 * t)) * v * .5
def bassn(f, d, v=1.0):
    t = tt(d); env = np.minimum(1, t / .01) * np.exp(-t * 2.2) * np.minimum(1, (d - t) / .04)
    return (np.sin(2 * np.pi * f * t) + .3 * np.sin(4 * np.pi * f * t)) * env * v * .55
def pluck(f, v=1.0):
    t = tt(.5); return np.sin(2 * np.pi * f * t) * np.exp(-t * 7) * .18 * v

# jazzy progression, 2 beats each... one chord per bar: Fmaj9, Em7, Dm9, G13 (C major / D dorian feel)
PROG = [([53, 57, 60, 64, 67], 41), ([52, 55, 59, 62, 66], 40), ([50, 53, 57, 60, 64], 38), ([55, 59, 62, 64, 69], 43)]

def bar_chord(b): return PROG[(b // 4) % 4]

def drums(b0, b1, full=True):
    for b in range(b0, b1):
        bb = b % 4
        put(dkick(), t16(b, 0)); duck(t16(b, 0), .5, .25) if bb in (0, 2) else None
        if bb == 2 and full: put(dkick(.7), t16(b, 2))
        if bb == 3 and full: put(dkick(.6), t16(b, 3))
        if bb in (1, 3): put(dsnare(), t16(b, 0), .95, 1)
        for p in range(4):
            if full or p % 2 == 0: put(dhat(.8 if p == 0 else .5), t16(b, p), .7, 1)
        if bb == 3 and full: put(dsnare(.2), t16(b, 3), .9, .9)

def music(b0, b1, bass=True):
    for b in range(b0, b1):
        ch, root = bar_chord(b)
        if b % 4 == 0:
            putm(rhodes([hz(n) for n in ch], BEAT * 3.6, .9), t16(b, 0) + .02, 1, .75)
        if b % 4 == 2:
            putm(rhodes([hz(n) for n in ch[1:4]], BEAT * 1.4, .45), t16(b, 1), .7, 1)
        if bass:
            for p, ln in ((0, 1.2), (3, .6)):
                putm(bassn(hz(root - 12 + (7 if p == 3 and b % 2 else 0)), BEAT * ln / (1 if p == 0 else 2), .9), t16(b, p))

# intro (0-8): keys + ticks, hats creep in, drums from beat 8
music(0, 8, bass=False)
for b in (4, 5, 6, 7):
    for p in range(4): put(dhat(.35 + .15 * (p % 2 == 0)), t16(b, p), .6, .9)
for k in range(10): put(tick(.4), at(4.6) + k * .07, .7, .9)  # subtitle
# sections 8-56: full groove; a soft "click" as each icon snaps shut
drums(8, 56); music(8, 56)
for si in range(6):
    s0 = 8 + si * 8
    put(dsnare(.25), t16(s0 - 1, 2)); put(dsnare(.35), t16(s0 - 1, 3))
    snap = at(s0) + 2.8 * BEAT
    put(dkick(.7), snap); put(tick(1.0), snap, 1, 1); put(tick(.8), snap + .012, .8, 1)
    for j, w in enumerate((3, 3 + 5 / 3, 3 + 10 / 3)):  # pluck on each work card
        ch, _ = bar_chord(int(s0 + w)); putm(pluck(hz(ch[(si + j) % 5] + 12), .9), at(s0 + w), .7 if j % 2 else 1, 1 if j % 2 else .7)
# fan + orbit 56-64: lighter drums
drums(56, 64, full=False); music(56, 64)
for i in range(21): put(tick(.3), at(56) + i * .04, .6 + .4 * (i % 2), 1 - .4 * (i % 2))
# end 64-72: wordmark, keys ring out, typing ticks
putm(rhodes([hz(n) for n in PROG[0][0]], BEAT * 8, .9), at(64), 1, .8)
putm(bassn(hz(41 - 12), BEAT * 3, .8), at(64)); put(dkick(.8), at(64))
for k in range(20): put(tick(.3), at(67.8) + k * BEAT * 1.2 / 20, .7, .9)

# vinyl crackle + hiss over everything
n = int(SR * TOTAL * BEAT)
crk = np.zeros(N)
idx = rng.integers(0, n, 900); crk[idx] = rng.uniform(-.25, .25, 900)
crk = lpf(crk, 3) + lpf(rng.standard_normal(N), 6) * .006
L += crk; R += np.roll(crk, 37)

mix = np.stack([L + LM * SC, R + RM * SC], 1)
mix = mix[: int(SR * TOTAL * BEAT)]
mix = np.stack([lpf(mix[:, 0], 3), lpf(mix[:, 1], 3)], 1)
f = int(SR * 1.5); mix[-f:] *= np.linspace(1, 0, f)[:, None]
mix = np.tanh(mix / np.abs(mix).max() * 1.8) / np.tanh(1.8) * .89
with wave.open(sys.argv[1], 'wb') as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes((mix * 32767).astype('<i2').tobytes())
print('wrote', sys.argv[1], round(TOTAL * BEAT, 2), 's')
