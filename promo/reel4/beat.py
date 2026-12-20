"""Sub-heavy electronic beat for showreel v4, 115 BPM, synthesized with numpy.
Shape follows the reference: quiet intro, drop on beat 4, breakdown under the
typed "I do..." lines (beats 32-38), re-drop on the wordmark, sparse outro.
python3 beat.py out.wav"""
import sys, wave
import numpy as np

SR = 44100
BEAT = 60 / 115
TOTAL = 48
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
# F minor: F1=29, Ab1=32, C2=36, Db2=37, Eb2=39
ROOTS = [29, 29, 32, 27]  # F, F, Ab, Eb per bar
CHORD = {29: [65, 68, 72], 32: [68, 72, 75], 27: [63, 67, 70]}

# --- intro (0-4): pad, ticks as the letters pop, riser into the drop
putm(pad([hz(n) for n in CHORD[29]], at(4) + .2, .45), 0, .8, .9)
for i in range(15):
    put(tick(.7), .06 + i * .115 * 1.0 + .12, .5 + .5 * (i % 2), 1 - .5 * (i % 2))
put(riser(at(4), .8), 0)
for b in (2, 3):
    for p in range(4): put(hat(.25 + .15 * (p % 2 == 0)), at(b + p / 4), .6, .9)

def groove(b0, b1, sparse=False):
    for b in range(b0, b1):
        bar = (b - b0) // 4; root = ROOTS[bar % 4]
        if not sparse or b % 2 == 0:
            put(kick(), at(b)); duck(at(b))
        if b % 2 == 1: put(clap(.9), at(b), .95, 1)
        for p in range(4):
            if not sparse or p == 2:
                put(hat(.65 if p == 2 else .35), at(b + p / 4) + (.012 if p % 2 else 0), .7, 1)
        if b % 4 == 3: put(hat(.5, True), at(b + .5), .8, 1)
        # sub: off-beat rolling pattern
        for p, ln in ((0, .45), (.5, .2), (.75, .2)):
            if sparse and p: continue
            putm(sub(hz(root + 12), BEAT * ln, .9 if p == 0 else .7), at(b + p))
        if b % 4 in (0, 2) and not sparse:
            putm(stab([hz(n) for n in CHORD[root]], .25, .9), at(b + .5), .9, .6)
            putm(stab([hz(n) for n in CHORD[root]], .25, .35), at(b + .5) + .25, .4, .9)

# --- drop 4-32: strip, giant type, pixel m, 16 fast cuts, grid
put(impact(1), at(4)); duck(at(4), .9, .4)
groove(4, 32)
for b in range(12, 28):  # a glitch blip on every cut
    put(blip(hz(84 + (b * 5) % 12), 1), at(b), .7 if b % 2 else 1, 1 if b % 2 else .7)
put(riser(at(2), .6), at(10))  # into the pixel m
put(riser(at(1), .5), at(27))
for i in range(24):  # grid tiles popping
    put(tick(.5), at(28) + i * .038, .6 + .4 * (i % 2), 1 - .4 * (i % 2))

# --- breakdown 32-38: sub + ticks under the typing
putm(pad([hz(n) for n in CHORD[32]], at(6), .5), at(32), .9, .8)
groove(32, 38, sparse=True)
for b in range(33, 38):
    for k in range(5): put(tick(.6), at(b) + k * .05, .7, .9)
put(riser(at(2), .9), at(36))

# --- re-drop on the wordmark 38-42
put(impact(1.1), at(38)); duck(at(38), .9, .4)
groove(38, 42)

# --- outro 42-48: typed email, sparse, then out
putm(pad([hz(n) for n in CHORD[29]], at(6), .45), at(42), .8, .9)
put(kick(.8), at(42)); putm(sub(hz(29 + 12), at(1.5), .4), at(42))
for k in range(36): put(tick(.45), at(42) + k * .06, .7, .9)
putm(stab([hz(n) for n in CHORD[29]], .6, .8), at(44), .8, .8)

mix = np.stack([L + LM * SC, R + RM * SC], 1)
mix = mix[: int(SR * TOTAL * BEAT)]
f = int(SR * 1.5); mix[-f:] *= np.linspace(1, 0, f)[:, None]
mix = np.tanh(mix / np.abs(mix).max() * 1.8) / np.tanh(1.8) * .89
with wave.open(sys.argv[1], 'wb') as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes((mix * 32767).astype('<i2').tobytes())
print('wrote', sys.argv[1], round(TOTAL * BEAT, 2), 's')
