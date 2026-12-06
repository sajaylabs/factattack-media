"""Original soundtrack for INDIA FACTS Reels (Fact Attack Sun).
Driving 116 bpm groove over a tanpura-style D drone, sitar-ish plucks on a D raga-flavoured scale (D Eb F# G A Bb C#),
chime on each fact, whoosh+impact on slide changes. Energy from beat 1.
Usage: DUR=... python3 music_india.py out.wav 30"""
import numpy as np, sys, os, itertools
from scipy.io import wavfile
from scipy.signal import butter, lfilter
SR = 44100; out = sys.argv[1]; T = float(sys.argv[2]) if len(sys.argv) > 2 else 42
n = int(SR * T); t = np.arange(n) / SR; mix = np.zeros(n); rng = np.random.default_rng(23)
DUR = [float(x) for x in os.environ.get("DUR", "3,7,7,7,7,7,4").split(",")]
REVEAL = float(os.environ.get("REVEAL", "4.0"))
starts = [0] + list(itertools.accumulate(DUR))[:-1]
def lp(x, f): b, a = butter(2, f / (SR / 2)); return lfilter(b, a, x)
def hp(x, f): b, a = butter(2, f / (SR / 2), "high"); return lfilter(b, a, x)
def add(st, sig, vol=1.0):
    i0 = int(st * SR); L = min(len(sig), n - i0)
    if L > 0 and i0 >= 0: mix[i0:i0 + L] += vol * sig[:L]
def kick():
    k = np.arange(int(.35 * SR)) / SR; ph = 2 * np.pi * np.cumsum(45 + 110 * np.exp(-k * 30)) / SR
    return np.sin(ph) * np.exp(-k * 9)
def clap():
    k = np.arange(int(.2 * SR)) / SR; return hp(rng.standard_normal(len(k)), 900) * np.exp(-k * 25)
def hat(): k = np.arange(int(.05 * SR)) / SR; return hp(rng.standard_normal(len(k)), 7000) * np.exp(-k * 90)
def tick(): k = np.arange(int(.03 * SR)) / SR; return np.sin(2 * np.pi * 2400 * k) * np.exp(-k * 200)
def pluck(f, d=.22):
    k = np.arange(int(d * SR)) / SR; return sum(np.sin(2 * np.pi * f * h * k) / h ** 1.6 for h in range(1, 5)) * np.exp(-k * 14)
def chime():
    k = np.arange(int(1.4 * SR)) / SR
    return sum(np.sin(2 * np.pi * f * k) * np.exp(-k * 3.5) for f in (1046.5, 1318.5, 1568, 2093)) / 3
bpm = 116; beat = 60 / bpm
# chord loop (A minor -> F -> C -> G), bass + plucked arp
prog = [[146.83, 293.66, 369.99, 440], [146.83, 311.13, 392, 440], [146.83, 293.66, 369.99, 466.16], [146.83, 277.18, 369.99, 440]]  # D drone, Bhairav-ish colours
b = 0
while b * beat < T - .3:
    st = b * beat; ch = prog[(b // 8) % 4]
    add(st, kick(), .9 if b % 2 == 0 else .55)
    if b % 4 in (1, 3): add(st, clap(), .35)
    add(st, hat(), .18); add(st + beat / 2, hat(), .12)
    if b % 2 == 0:  # bass
        k = np.arange(int(beat * 2 * SR)) / SR
        add(st, lp(np.sign(np.sin(2 * np.pi * ch[0] / 2 * k)), 500) * np.exp(-k * 1.5), .22)
    for s in range(2):
        if (b * 2 + s) % 5 != 3: add(st + s * beat / 2 + (0.03 if s else 0), pluck(ch[1 + (b * 3 + s) % 3] * 2, .3), .17)
    b += 1
# tanpura-style drone (D + A, slow pluck cycle)
for i in range(int(T / beat) + 1):
    k = np.arange(int(beat * 1.6 * SR)) / SR
    f = [146.83, 220, 293.66, 146.83][i % 4]
    add(i * beat, sum(np.sin(2 * np.pi * f * h * k) / h ** 1.2 for h in range(1, 7)) * np.exp(-k * 1.8), .08)
# pad
for i in range(int(T / (8 * beat)) + 1):
    ch = prog[i % 4]; k = np.arange(int(8 * beat * SR)) / SR; e = np.sin(np.pi * k / (8 * beat)) ** 1.2
    add(i * 8 * beat, e * sum(np.sin(2 * np.pi * f * 2 * k * (1 + .003 * np.sin(2 * np.pi * 4 * k))) for f in ch[1:]) / 3, .07)
# quiz FX: ticks during question, chime at reveal, whoosh + boom on slide changes
for idx in range(1, 6):
    s0 = starts[idx]
    add(s0 + .05, chime(), .3)
for st in starts[1:]:
    L = int(.45 * SR); k = np.arange(L) / SR
    add(st - .45, lp(rng.standard_normal(L), 3500) * (k / .45) ** 3, .3)
    add(st, kick(), 1.1)
mix *= np.clip((T - t) / 1.5, 0, 1) * np.clip(t / .05, 0, 1)
mix = mix / np.max(np.abs(mix)) * 0.7
st = np.stack([mix, np.roll(mix, 220)], 1)
wavfile.write(out, SR, (st * 32767).astype(np.int16)); print("ok")
