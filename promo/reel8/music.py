"""Showreel v7 score: modern product-launch style (after Matt's three references).
Measured from the references: ~105-112 BPM feel, very heavy sub (20-60 Hz loudest),
dark/warm tone (spectral centroid ~1.2-1.6 kHz), sparse hits (~3 onsets/s), notes on a
C/D/F/G/A pentatonic, steady level with a quiet tail. Cut grid stays 115 BPM.
python3 music.py out.wav"""
import sys, wave
import numpy as np

SR = 44100
BEAT = 60 / 115
TOTAL = 52
LEN = TOTAL * BEAT
N = int(SR * (LEN + 3))
rng = np.random.default_rng(5)
bus = {k: np.zeros((N, 2), np.float32) for k in ('drum', 'sub', 'pad', 'fx', 'lead')}

def tt(d): return np.arange(int(d * SR)) / SR
def at(b): return b * BEAT
def put(name, sig, t, pan=0.0):
    i = int(t * SR)
    if i >= N: return
    s = sig[: N - i]
    bus[name][i:i + len(s), 0] += s * (1 - max(0, pan))
    bus[name][i:i + len(s), 1] += s * (1 + min(0, pan))
def hz(n): return 440 * 2 ** ((n - 69) / 12)
def lp1(x, a):  # one-pole lowpass, vectorised via lfilter-free trick (exp smoothing by FFT)
    k = int(1 / a) * 4; h = np.exp(-np.arange(k) * a); h /= h.sum()
    return fftconv(x, h)[: len(x)]
def fftconv(x, h):
    n = len(x) + len(h) - 1; m = 1 << (n - 1).bit_length()
    return np.fft.irfft(np.fft.rfft(x, m) * np.fft.rfft(h, m), m)[:n]

# ---- sounds ----
def kick(v=1.0):
    t = tt(.5); f = 42 + 110 * np.exp(-t * 30)
    s = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 7)
    s[:60] += np.linspace(.5, 0, 60)
    return np.tanh(s * 1.8) * v * .85
def sub808(n, d, v=1.0):
    t = tt(d); f = hz(n) * (1 + .5 * np.exp(-t * 40))
    s = np.sin(2 * np.pi * np.cumsum(f) / SR)
    env = np.minimum(1, t / .005) * np.exp(-t * 1.1) * np.minimum(1, (d - t) / .05)
    return np.tanh(s * env * 1.6) * v * .75
def clap(v=1.0):
    t = tt(.35); n = np.diff(rng.standard_normal(len(t) + 1)) * .3
    env = np.zeros(len(t))
    for d in (0, .01, .021):
        i = int(d * SR); env[i:] = np.maximum(env[i:], np.exp(-t[: len(t) - i] * (70 if d < .02 else 13)))
    return lp1(n * env, .35) * v
def hat(v=1.0, d=.05):
    t = tt(d); n = np.diff(np.diff(rng.standard_normal(len(t) + 2))) * .12
    return n * np.exp(-t * (6 / d)) * v
def pad(notes, d, v=1.0, bright=.2):
    t = tt(d); s = np.zeros(len(t))
    for n in notes:
        for det in (-.006, -.002, .002, .006):
            ph = (hz(n) * (1 + det) * t + rng.random()) % 1
            s += 2 * ph - 1
    s /= 4 * len(notes)
    s = lp1(s, bright)
    env = np.minimum(1, t / .9) * np.minimum(1, (d - t) / 1.0)
    return s * env * v
def pluck(n, v=1.0, d=.45):
    t = tt(d); f = hz(n)
    s = np.sin(2 * np.pi * f * t) + .35 * np.sin(4 * np.pi * f * t) * np.exp(-t * 12) + .15 * np.sin(6 * np.pi * f * t) * np.exp(-t * 20)
    return s * np.exp(-t * 6) * np.minimum(1, t / .002) * v * .22
def whoosh(d, v=1.0, up=True):
    t = tt(d); n = rng.standard_normal(len(t))
    env = (t / d) ** 2 if up else (1 - t / d) ** 2
    return lp1(n, .25) * env * v * .25
def impact(v=1.0):
    t = tt(2.5); f = 32 + 50 * np.exp(-t * 5)
    s = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 1.6)
    n = lp1(rng.standard_normal(len(t)), .2) * np.exp(-t * 3) * .25
    return (s + n) * v * .9
def bell(n, v=1.0):
    t = tt(2.2); f = hz(n)
    s = np.sin(2 * np.pi * f * t + 1.2 * np.sin(2 * np.pi * f * 3.5 * t) * np.exp(-t * 3))
    return s * np.exp(-t * 2.2) * v * .2

# ---- harmony: F major pentatonic world: Fmaj9 | Am7 | Dm9 | Cadd9 (one chord per bar)
PROG = [([53, 57, 60, 64, 67], 41), ([57, 60, 64, 67, 71], 45), ([50, 57, 60, 64, 65], 38), ([48, 55, 62, 64, 67], 36)]
def chord(b): return PROG[int(b // 4) % 4]
ARP = [0, 2, 4, 3, 1, 3, 4, 2]

# ---- arrangement (beats) ----
DROP = 6; END = 46; FAN = 42
# intro: airy pad, a swell into the drop, whooshes on the smears
for b0 in range(0, 6, 3):
    put('pad', pad(chord(b0)[0], at(3) + 1, 1.3, .12), at(b0))
put('fx', whoosh(.5, .8, False), at(0.15), -.4)           # "Hello there" smear
put('fx', whoosh(.9, .9), at(2.6) - .2, .4)                # wordmark slides out
put('lead', bell(72, .9), at(3.6), .2)
put('fx', whoosh(at(2.5), 1.2), at(DROP) - at(2.5))        # riser into the drop
for k in range(4): put('lead', pluck(72 + [0, 4, 7, 9][k], .6), at(4 + k * .5), (-.3, .3)[k % 2])

# main groove: half-time feel (clap on beat 3), heavy sub, 8th hats, soft 16th arp
for b in range(DROP, END):
    bar_beat = b % 4; ch, root = chord(b)
    lighter = b >= FAN  # fan: thinner
    if bar_beat == 0:
        put('drum', kick(), at(b)); put('sub', sub808(root - 12, at(2.4), .95), at(b))
        put('pad', pad(ch, at(4) + .4, .5), at(b) - .05)
    if bar_beat == 2 and not lighter:
        put('drum', kick(.7), at(b + .5)); put('sub', sub808(root - 12, at(1.2), .7), at(b + .5))
    if bar_beat == 2: put('drum', clap(.9 if not lighter else .6), at(b), .05)
    for p in (0, .5):
        put('drum', hat(.8 if p else .45), at(b + p) + (.02 if p else 0), .35)
    if b % 8 == 7 and not lighter:
        for k in range(4): put('drum', hat(.25 + .1 * k, .03), at(b + .5 + k * .125), .35)
    if not lighter:
        for k in range(4):
            n = ch[ARP[(b * 4 + k) % 8] % len(ch)] + 12
            put('lead', pluck(n, .55 + .25 * (k == 0)), at(b + k / 4), (-.35, .35)[k % 2])

# section changes: drop impact, reverse whoosh into each, bell on the icon snap
for si in range(6):
    s0 = DROP + si * 6
    put('fx', whoosh(.7, .8), at(s0) - .7, -.2)
    put('fx', whoosh(.5, .7), at(s0 + 3) - .5, .3)                         # cut to the 3D work shot
    put('lead', bell(chord(s0)[0][2] + 12, .7), at(s0) + 2.8 * BEAT, .25)   # icon snaps shut
put('fx', impact(1.0), at(DROP))
put('fx', whoosh(.8, .7), at(FAN) - .8)

# end card: impact, pad + bells ring out, no drums
put('fx', whoosh(1.2, 1.0), at(END) - 1.2)
put('fx', impact(.9), at(END))
put('sub', sub808(29, at(4), .8), at(END))
put('pad', pad(PROG[0][0] + [72], at(8) + 2, .6, .08), at(END))
for k, n in enumerate((72, 76, 79, 84)): put('lead', bell(n, .7 - .1 * k), at(END + 1 + k * .75), (-.3, .3)[k % 2])

# ---- mix: sidechain, reverb on pad/lead/fx, glue ----
kick_env = np.zeros(N, np.float32)
for b in range(DROP, END):
    if b % 4 in (0,) or (b % 4 == 2 and b < FAN):
        tk = at(b + (.5 if b % 4 == 2 else 0)); i = int(tk * SR); n = int(.35 * SR)
        kick_env[i:i + n] = np.maximum(kick_env[i:i + n], np.exp(-np.arange(min(n, N - i)) / SR / .09))
duck = (1 - .55 * kick_env)[:, None]

ir_len = int(2.4 * SR); tir = np.arange(ir_len) / SR
irL = rng.standard_normal(ir_len) * np.exp(-tir * 2.6); irR = rng.standard_normal(ir_len) * np.exp(-tir * 2.6)
irL = lp1(irL, .3); irR = lp1(irR, .3); irL /= np.abs(irL).sum() ** .5 * 18; irR /= np.abs(irR).sum() ** .5 * 18
def verb(x, wet):
    return np.stack([x[:, 0] + wet * fftconv(x[:, 0], irL)[:N], x[:, 1] + wet * fftconv(x[:, 1], irR)[:N]], 1)

mix = (bus['drum'] * 1.0 + bus['sub'] * .6 * duck + verb(bus['pad'], .9) * duck * 1.3
       + verb(bus['lead'], .7) * 1.2 + verb(bus['fx'], .6) * .8)
mix = mix[: int(SR * LEN)]
f = int(SR * 1.8); mix[-f:] *= np.linspace(1, 0, f)[:, None] ** 1.5
mix = np.tanh(mix / np.abs(mix).max() * 1.5) / np.tanh(1.5) * .89
with wave.open(sys.argv[1], 'wb') as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes((mix * 32767).astype('<i2').tobytes())
print('wrote', sys.argv[1], round(LEN, 2), 's')
