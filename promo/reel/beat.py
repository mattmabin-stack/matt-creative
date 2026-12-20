"""Funky 120 BPM beat for the portfolio showreel, synthesized with numpy.
Beats line up with the scene cuts in index.html (B = 500 ms).
python3 beat.py out.wav [seconds]"""
import sys, wave
import numpy as np

SR = 44100
BEAT = 0.5
LEN = float(sys.argv[2]) if len(sys.argv) > 2 else 26.0
N = int(SR * (LEN + 0.5))
L = np.zeros(N); R = np.zeros(N)
rng = np.random.default_rng(7)
SWING = 0.035  # seconds late for off 16ths

def t16(beat, pos):
    t = beat * BEAT + pos * BEAT / 4
    if pos % 2 == 1:
        t += SWING
    return t

def put(sig, t, gl=1.0, gr=None):
    gr = gl if gr is None else gr
    i = int(t * SR)
    if i >= N: return
    s = sig[: N - i]
    L[i:i + len(s)] += s * gl; R[i:i + len(s)] += s * gr

def tt(d): return np.arange(int(d * SR)) / SR

def hp(x, k=1):
    for _ in range(k):
        x = np.diff(x, prepend=0)
    return x

def lp(x, a):  # one-pole lowpass via cumulative trick (approx, short signals)
    y = np.empty_like(x); acc = 0.0
    for i, v in enumerate(x):
        acc += a * (v - acc); y[i] = acc
    return y

# ---------- instruments ----------
def kick(v=1.0):
    t = tt(0.45)
    f = 48 + 110 * np.exp(-t * 28)
    ph = 2 * np.pi * np.cumsum(f) / SR
    s = np.sin(ph) * np.exp(-t * 7.5)
    s[:120] += np.linspace(1, 0, 120) * 0.6 * rng.standard_normal(120)
    return np.tanh(s * 1.6) * v

def snare(v=1.0):
    t = tt(0.28)
    n = hp(rng.standard_normal(len(t))) * 0.5
    body = np.sin(2 * np.pi * 190 * t) * np.exp(-t * 30)
    clap = np.zeros(len(t))
    for d in (0, 0.009, 0.018):
        i = int(d * SR); clap[i:] += n[: len(t) - i] * np.exp(-t[: len(t) - i] * 45)
    return (n * np.exp(-t * 18) * 0.7 + body * 0.6 + clap * 0.5) * v

def hat(v=1.0, open_=False):
    d = 0.32 if open_ else 0.05
    t = tt(d)
    n = hp(rng.standard_normal(len(t)), 3) * 0.25
    return n * np.exp(-t * (9 if open_ else 70)) * v

def bass(freq, dur, v=1.0):
    t = tt(dur)
    s = np.zeros(len(t))
    for k in range(1, 14):  # filter-envelope feel: upper harmonics die fast
        s += np.sin(2 * np.pi * freq * k * t) / k * np.exp(-t * (2 + k * 5.5))
    env = np.minimum(1, t / 0.004) * np.exp(-t * 3)
    env[-200:] *= np.linspace(1, 0, 200)
    return np.tanh(s * env * 1.8) * v

def keys(freqs, dur, v=1.0):  # electric-piano stab
    t = tt(dur)
    s = np.zeros(len(t))
    for f in freqs:
        s += np.sin(2 * np.pi * f * t) + 0.35 * np.sin(2 * np.pi * 2 * f * t) * np.exp(-t * 6)
        s += 0.18 * np.sin(2 * np.pi * 7 * f * t) * np.exp(-t * 40)
    env = np.minimum(1, t / 0.003) * np.exp(-t * 7)
    env[-300:] *= np.linspace(1, 0, 300)
    return s / len(freqs) * env * (1 + 0.15 * np.sin(2 * np.pi * 5 * t)) * v

def pad(freqs, dur, v=1.0):
    t = tt(dur)
    s = sum(np.sin(2 * np.pi * f * t * (1 + d)) for f in freqs for d in (-0.003, 0.003))
    env = np.minimum(1, t / 0.6) * np.minimum(1, (dur - t) / 0.8)
    return s / (2 * len(freqs)) * env * v

def swoosh(dur=0.35, v=1.0):  # rising noise into a cut
    t = tt(dur)
    n = rng.standard_normal(len(t))
    lo = lp(n, 0.05); s = n - lo  # highpassed
    return s * (t / dur) ** 2.2 * v * 0.35

def crash(v=1.0):
    t = tt(1.8)
    return hp(rng.standard_normal(len(t)), 2) * 0.18 * np.exp(-t * 2.2) * v

def nf(name):
    notes = {'C': -9, 'C#': -8, 'D': -7, 'D#': -6, 'E': -5, 'F': -4, 'F#': -3, 'G': -2, 'G#': -1, 'A': 0, 'A#': 1, 'B': 2}
    return 440 * 2 ** ((notes[name[:-1]] + 12 * (int(name[-1]) - 4)) / 12)

EM9 = [nf(n) for n in ('E3', 'G3', 'D4', 'F#4', 'B4')]
A13 = [nf(n) for n in ('A2', 'G3', 'C#4', 'F#4', 'B4')]
CHORDS = [EM9, A13]
RIFF = [  # (16th pos, note, length in 16ths, vel)
    [(0, 'E2', 2, 1), (3, 'E2', 1, .55), (6, 'E3', 1, .8), (7, 'D3', 1, .7), (8, 'E2', 2, 1), (10, 'G2', 1, .8), (11, 'A2', 2, .85), (14, 'B2', 1, .7), (15, 'D3', 1, .6)],
    [(0, 'A2', 2, 1), (3, 'A2', 1, .55), (6, 'A3', 1, .8), (7, 'G3', 1, .7), (8, 'A2', 2, 1), (10, 'C#3', 1, .8), (11, 'D3', 2, .85), (14, 'E3', 1, .7), (15, 'G3', 1, .6)],
]
CUTS = [4, 9, 13, 16, 19, 22, 26, 34, 38, 41, 46]
END = 46

# ---------- arrangement ----------
# intro (beats 0-4): pad + hats + rising swoosh, kick on the M lock
put(pad(EM9, 2.2, .5), 0, .9, .7)
for b in range(4):
    for p in range(4):
        put(hat(.35 + .2 * (p % 2 == 0)), t16(b, p), .6, .9)
put(kick(.8), 0.62 * 1)  # M lines lock
put(swoosh(1.2, .9), 4 * BEAT - 1.2)

# groove (beats 4-46)
for bar in range(1, 12):
    b0 = bar * 4
    if b0 >= END: break
    ch = CHORDS[bar % 2]
    breakdown = 34 <= b0 < 41
    cats = b0 >= 41
    # drums
    if cats:  # four on the floor under the category words
        for b in range(4):
            if b0 + b < END: put(kick(), (b0 + b) * BEAT)
    elif not breakdown:
        for p, v in ((0, 1), (6, .8), (8, 1), (11, .7)):
            put(kick(v), t16(b0, p))
    else:
        put(kick(.9), t16(b0, 0))
    for p, v in ((4, 1), (12, 1), (7, .22), (14, .25), (15, .18)):
        if breakdown and v < .5: continue
        if b0 + p / 4 < END: put(snare(v), t16(b0, p), .95, 1)
    for p in range(16):
        if b0 + p / 4 >= END: break
        if p == 14: put(hat(.6, True), t16(b0, p), .7, 1)
        else: put(hat(.75 if p % 4 == 2 else (.5 if p % 2 == 0 else .3)), t16(b0, p), .65, 1)
    # bass
    if not breakdown:
        for p, n, ln, v in RIFF[bar % 2]:
            if b0 + p / 4 < END:
                put(bass(nf(n), ln * BEAT / 4 * .95, v * .8), t16(b0, p))
    else:
        put(bass(nf('E2') if bar % 2 == 0 else nf('A2'), BEAT * 3.5, .7), b0 * BEAT)
    # chord stabs on the off-beats, little delay between ears
    for p in ((2, 7, 10) if not breakdown else (0,)):
        if b0 + p / 4 < END:
            k = keys(ch, .32 if not breakdown else 1.8, .55)
            put(k, t16(b0, p), 1, .6); put(k * .5, t16(b0, p) + .012, .3, .8)
            put(k * .18, t16(b0, p) + .375, .5, .2)  # dotted-8th echo
    if breakdown:
        put(pad(ch, 4 * BEAT, .35), b0 * BEAT, .8, .8)

# s8 (beats 26-34): a cut every beat, add a clap on each one
for b in range(26, 34):
    put(snare(.35), b * BEAT, .8, .8)
# fill into the end card
for i, p in enumerate(range(8, 16)):
    put(snare(.25 + .06 * i), t16(44, p), .9, .9)
# swooshes into each cut, crash on the big ones
for c in CUTS:
    put(swoosh(.35, .6), c * BEAT - .35)
for c in (4, 26, 41):
    put(crash(.8), c * BEAT, 1, .85)

# end card hit + tail
e = END * BEAT
put(kick(1.1), e); put(crash(1.2), e); put(snare(.8), e)
put(keys(EM9, 2.6, .9), e, 1, .7); put(keys(EM9, 2.6, .5), e + .015, .4, 1)
put(bass(nf('E2'), 2.4, 1), e)
put(pad(EM9 + [nf('E5')], LEN - e + .4, .45), e + .1, .8, .9)
for i, d in enumerate((.375, .75, 1.125)):
    put(keys(EM9, .4, .4 * .55 ** i), e + d, 1 if i % 2 else .4, .4 if i % 2 else 1)

# ---------- mix ----------
mix = np.stack([L, R], 1)
mix = mix[: int(SR * LEN)]
fade = int(SR * 1.2)
mix[-fade:] *= np.linspace(1, 0, fade)[:, None]
mix = np.tanh(mix / np.abs(mix).max() * 1.6) / np.tanh(1.6) * 0.89
with wave.open(sys.argv[1], 'wb') as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes((mix * 32767).astype('<i2').tobytes())
print('wrote', sys.argv[1], LEN, 's')
