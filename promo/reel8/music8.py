"""Score for showreel v8: dark sci-fi chill hop, 115 BPM, 52 beats.
Modelled on Matt's reference reels (measured): sub-heavy, very little top end,
long held sub notes on F/C/A/G roots, warm muffled pads, half-time drums with
soft 16th hats. No bells, no bright plucks.
python3 music8.py out.wav"""
import sys, wave
import numpy as np

SR = 44100
BEAT = 60 / 115
TOTAL = 52
N = int(SR * TOTAL * BEAT) + SR * 3
rng = np.random.default_rng(8)
bus = {k: np.zeros((N, 2), np.float32) for k in ('drum', 'sub', 'pad', 'arp', 'fx')}

def tt(d): return np.arange(int(d * SR)) / SR
def at(b): return b * BEAT
def hz(n): return 440 * 2 ** ((n - 69) / 12)
def put(b, sig, t, pan=0.0):
    i = int(t * SR)
    if i >= N or i < 0: return
    s = sig[: N - i]
    bus[b][i:i + len(s), 0] += s * (1 - pan) ** .5 * .707 * 2 ** .5
    bus[b][i:i + len(s), 1] += s * (1 + pan) ** .5 * .707 * 2 ** .5
def lp(x, fc, order=2):  # zero-phase FFT low-pass (Butterworth-shaped)
    X = np.fft.rfft(x, axis=0); f = np.fft.rfftfreq(len(x), 1 / SR)
    g = 1 / np.sqrt(1 + (f / fc) ** (2 * order))
    return np.fft.irfft(X * (g if X.ndim == 1 else g[:, None]), len(x), axis=0)
def hp(x, fc, order=2):
    X = np.fft.rfft(x, axis=0); f = np.fft.rfftfreq(len(x), 1 / SR) + 1e-6
    g = 1 / np.sqrt(1 + (fc / f) ** (2 * order))
    return np.fft.irfft(X * (g if X.ndim == 1 else g[:, None]), len(x), axis=0)
def saw(f, t, det=0.0): return 2 * ((f * (1 + det) * t + rng.random()) % 1) - 1

# ---- drums: punchy but warm, muted top ----
def kick(v=1.0):
    t = tt(.5); f = 46 + 120 * np.exp(-t * 30)
    s = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 5.5)
    s[:60] += np.linspace(.5, 0, 60) * rng.standard_normal(60)
    return np.tanh(s * 1.8) * .95 * v
def snare(v=1.0):  # dusty, low-passed snare with a body tone
    t = tt(.35)
    n = lp(rng.standard_normal(len(t)), 3500) * np.exp(-t * 14) * .55
    body = np.sin(2 * np.pi * 185 * t) * np.exp(-t * 22) * .5
    return hp(n + body, 140) * v * .75
def rim(v=1.0):
    t = tt(.06); return lp(np.sin(2 * np.pi * 820 * t) * np.exp(-t * 90), 2500) * .35 * v
def hat(v=1.0, d=.05):
    t = tt(d); n = hp(rng.standard_normal(len(t)), 5000)
    return lp(n, 9000) * np.exp(-t * (70 if d < .1 else 14)) * .13 * v
def shaker(v=1.0):
    t = tt(.09); n = hp(lp(rng.standard_normal(len(t)), 7000), 2500)
    return n * np.sin(np.pi * np.minimum(1, t / .09)) ** 2 * .06 * v

# ---- tonal ----
def sub(n, d, v=1.0, glide_from=None):
    t = tt(d); f0 = hz(n)
    f = f0 if glide_from is None else f0 + (hz(glide_from) - f0) * np.exp(-t * 18)
    ph = 2 * np.pi * np.cumsum(np.full(len(t), f0) if np.isscalar(f) else f) / SR
    env = np.minimum(1, t / .015) * np.minimum(1, (d - t) / .08) * (0.8 + 0.2 * np.exp(-t * 3))
    return np.tanh((np.sin(ph) + .18 * np.sin(2 * ph)) * 1.3) * env * .6 * v
def pad(notes, d, v=1.0, fc=900):  # warm detuned saws, muffled, slow swell, tape wobble
    t = tt(d); wob = 1 + .0025 * np.sin(2 * np.pi * .7 * t)
    L = np.zeros(len(t)); R = np.zeros(len(t))
    for n in notes:
        f = hz(n) * wob
        for det, side in ((-.006, 0), (.006, 1), (0, 2)):
            ph = np.cumsum(f * (1 + det)) / SR
            s = 2 * ((ph + rng.random()) % 1) - 1
            if side != 1: L += s
            if side != 0: R += s
    env = np.minimum(1, t / .9) * np.minimum(1, (d - t) / .9)
    x = np.stack([L, R], 1) / (2 * len(notes)) * env[:, None]
    return lp(x, fc, 2) * v * .5
def arp_note(n, v=1.0):  # soft filtered square, dark sci-fi pulse
    t = tt(.32); f = hz(n)
    s = np.sign(np.sin(2 * np.pi * f * t)) * .6 + np.sin(2 * np.pi * f * t) * .4
    return lp(s * np.exp(-t * 9) * np.minimum(1, t / .004), 1100) * .16 * v
def drone(n, d, v=1.0):  # low sci-fi hum with slow filter movement
    t = tt(d); s = saw(hz(n), t) + saw(hz(n + 7), t, .003) * .6
    s = lp(s, 380) * (1 + .35 * np.sin(2 * np.pi * .25 * t))
    return s * np.minimum(1, t / 1.5) * np.minimum(1, (d - t) / 1.0) * .22 * v

# ---- fx ----
def swell(d, v=1.0, up=True):  # filtered noise sweep
    t = tt(d); n = rng.standard_normal(len(t))
    lo = lp(n, 700); mid = lp(n, 2200)
    k = (t / d) if up else (1 - t / d)
    s = lo * (1 - k) + mid * k
    return s * k ** 2 * .22 * v
def sub_drop(v=1.0):
    t = tt(1.8); f = 32 + 70 * np.exp(-t * 4)
    return np.tanh(np.sin(2 * np.pi * np.cumsum(f) / SR) * 1.5) * np.exp(-t * 1.6) * .8 * v
def thump(v=1.0):  # low tom-like hit for the icon snap (replaces the bells)
    t = tt(.4); f = 80 + 90 * np.exp(-t * 25)
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 9) * .45 * v
def reverse_swell(d, v=1.0):
    t = tt(d); n = lp(rng.standard_normal(len(t)), 1800)
    return n * (t / d) ** 3 * .25 * v

# ---- harmony: F - C - Am - G family, voiced low and close ----
PROG = [([53, 57, 60, 64, 67], 29),   # Fmaj9   (sub F1)
        ([48, 55, 62, 64, 67], 36),   # Cadd9   (sub C2)
        ([45, 52, 55, 60, 64], 33),   # Am9-ish (sub A1)
        ([43, 50, 55, 59, 62], 31)]   # G6/9   (sub G1)
def chord(b): return PROG[(b // 4) % 4]

DROP, FAN, END = 6, 42, 46

# intro: drone + muffled pad swelling, filtered arp creeping in, sweep into the drop
d = drone(29, at(DROP) + .6); put('fx', d, 0, -.2); put('fx', d * .8, 0.01, .2)
p = pad(PROG[0][0], at(DROP) + .4, .9, 600); bus['pad'][:len(p)] += p
for k in range(8):
    n = PROG[0][0][[0, 2, 1, 3][k % 4]]
    put('arp', arp_note(n, .25 + .08 * k), at(2 + k * .5), (-.4, .4)[k % 2])
put('fx', swell(at(2.5), 1.0), at(DROP) - at(2.5))
put('fx', thump(.6), at(2.6))   # wordmark slide-out

# main groove from the drop
for b in range(DROP, END):
    bb = b % 4; ch, root = chord(b); lighter = b >= FAN
    if bb == 0:   # one chord per bar: held sub + pad
        put('sub', sub(root, at(4) - .02, 1.0 if not lighter else .7, glide_from=chord(b - 4)[1] if b > DROP else None), at(b))
        pp = pad(ch, at(4) + .5, 1.0, 1000 if not lighter else 700)
        i = int(at(b) * SR); bus['pad'][i:i + len(pp)] += pp[: N - i]
    if not lighter:
        if bb == 0: put('drum', kick(), at(b))
        if bb == 1: put('drum', kick(.55), at(b + .75))
        if bb == 2: put('drum', snare(), at(b) + .012)
        if bb == 3 and b % 8 == 7: put('drum', kick(.5), at(b + .5))
        for k in range(4):   # 16th hats, 3 of every 4, slight swing, soft
            if k == 3: continue
            sw = .022 if k % 2 else 0
            put('drum', hat(.9 if k == 0 else .55), at(b + k / 4) + sw, .3)
        if bb == 3: put('drum', rim(.6), at(b + .5), -.3)
        # dark arp: 8ths through the chord, an octave up from the pad's middle
        for k in range(2):
            n = ch[[1, 2, 3, 2][(b * 2 + k) % 4]]
            put('arp', arp_note(n, .8 if k == 0 else .55), at(b + k / 2), (-.35, .35)[(b + k) % 2])
    else:
        for k in range(4): put('drum', shaker(.8), at(b + k / 4) + (.02 if k % 2 else 0), .2)
        if bb == 2: put('drum', snare(.5), at(b))

# section cuts: reverse swell into each section, low thump on the icon snap, soft sweep into the work shot
for si in range(6):
    s0 = DROP + si * 6
    if si: put('fx', reverse_swell(.6), at(s0) - .6, -.2)
    put('fx', thump(.8), at(s0) + 2.8 * BEAT)
    put('fx', swell(.5, .7), at(s0 + 3) - .5, .3)
put('fx', sub_drop(1.0), at(DROP))
put('fx', swell(.8, .8), at(FAN) - .8)

# end card: sub drop, pad rings out with the filter closing
put('fx', reverse_swell(1.0, 1.1), at(END) - 1.0)
put('fx', sub_drop(.9), at(END))
put('sub', sub(29, at(5), .8), at(END))
pe = pad(PROG[0][0], at(6) + 1, .9, 800); i = int(at(END) * SR); bus['pad'][i:i + len(pe)] += pe[: N - i]
for k in range(6):
    put('arp', arp_note(PROG[0][0][[1, 2, 3, 4][k % 4]], .5 - .07 * k), at(END + .5 + k * .5), (-.4, .4)[k % 2])

# ---- mix ----
kick_env = np.zeros(N, np.float32)
for b in range(DROP, FAN):
    for off in ((0,) if b % 4 == 0 else (.75,) if b % 4 == 1 else ()):
        i = int(at(b + off) * SR); n = int(.4 * SR)
        kick_env[i:i + n] = np.maximum(kick_env[i:i + n], np.exp(-np.arange(min(n, N - i)) / SR / .1))
duck = (1 - .6 * kick_env)[:, None]
# small dark room reverb on pad/arp/fx
ir_len = int(1.8 * SR); tir = np.arange(ir_len) / SR
ir = np.stack([rng.standard_normal(ir_len), rng.standard_normal(ir_len)], 1) * np.exp(-tir * 3.2)[:, None]
ir = lp(ir, 2500); ir /= np.abs(ir).sum(0) / 6
def verb(x, wet):
    n = len(x) + ir_len; F = 1 << (n - 1).bit_length()
    y = np.stack([np.fft.irfft(np.fft.rfft(x[:, c], F) * np.fft.rfft(ir[:, c], F), F)[:len(x)] for c in range(2)], 1)
    return x + y * wet
crackle = np.zeros((N, 2), np.float32)
idx = rng.integers(0, N, 500); crackle[idx, 0] = rng.uniform(-.12, .12, 500)
crackle[:, 1] = np.roll(crackle[:, 0], 29)
crackle = lp(crackle, 5000) + lp(rng.standard_normal((N, 2)), 3000) * .003
mix = (bus['drum'] * 1.0 + bus['sub'] * duck * 1.15 + verb(bus['pad'], .35) * duck * 1.1
       + verb(bus['arp'], .45) * .9 + verb(bus['fx'], .3) * .9 + crackle)
mix = lp(mix, 7500, 1)  # keep the top end dark, like the refs
mix = mix[: int(SR * TOTAL * BEAT)]
f = int(SR * 1.2); mix[-f:] *= np.linspace(1, 0, f)[:, None]
mix = np.tanh(mix / np.abs(mix).max() * 1.6) / np.tanh(1.6) * .9
with wave.open(sys.argv[1], 'wb') as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes((mix * 32767).astype('<i2').tobytes())
print('wrote', sys.argv[1], round(TOTAL * BEAT, 2), 's')
