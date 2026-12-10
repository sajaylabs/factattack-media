"""music_tech.py (Thu 2026-12-10, How-does-it-work GPS Reel): music_space2.py retuned for tech explainers —
A minor (Am - F - C - G) at 112 bpm, pluckier arpeggio and a sonar/GPS "ping" on every slide change.
Usage: DUR=1.5,5,5,5,5,2.5 python3 music_tech.py out.wav 24
Based on: Original ambient-synth soundtrack for ~30 s science & space Reels (Fact Attack Mon) — music_space.py with energy from the first beat
(arpeggio + kick start at 0 s, no slow intro). Usage: DUR=1.5,5,5,5,5,5,3 python3 music_space2.py out.wav 29.5
E minor pad (Em - C - G - D), sparkly 16th-note arpeggio, soft sub pulse at 100 bpm,
shimmer swell + low boom on each slide change.  Usage: DUR=3,7,7,7,7,7,4 python3 music_space.py out.wav 42"""
import numpy as np, sys, os, itertools
from scipy.io import wavfile
from scipy.signal import butter, lfilter
SR = 44100; out = sys.argv[1]; T = float(sys.argv[2]) if len(sys.argv) > 2 else 42
n = int(SR * T); t = np.arange(n) / SR; mix = np.zeros(n); rng = np.random.default_rng(5)
DUR = [float(x) for x in os.environ.get("DUR", "3,7,7,7,7,7,4").split(",")]
def lp(x, f): b, a = butter(2, f / (SR / 2)); return lfilter(b, a, x)
def hp(x, f): b, a = butter(2, f / (SR / 2), "high"); return lfilter(b, a, x)
def add(st, sig, vol=1.0):
    i0 = int(st * SR); L = min(len(sig), n - i0)
    if L > 0 and i0 >= 0: mix[i0:i0 + L] += vol * sig[:L]
def saw(f, k, det=0.0):
    return sum(np.sin(2 * np.pi * f * (1 + det) * h * k) / h for h in range(1, 9))

bpm = 112; beat = 60 / bpm; bar = 4 * beat
chords = [[55.0, 220.0, 261.63, 329.63], [87.31, 174.61, 220.0, 261.63], [65.41, 196.0, 261.63, 329.63], [98.0, 196.0, 246.94, 293.66]]
# pad: detuned saws, slow attack/release per bar
nb = int(T // bar) + 1
for b in range(nb):
    L = int((bar + 1.0) * SR); k = np.arange(L) / SR
    env = np.clip(k / 0.8, 0, 1) * np.clip((bar + 1.0 - k) / 1.0, 0, 1)
    sig = sum(saw(f, k) + saw(f, k, 0.004) for f in chords[b % 4][1:])
    add(b * bar, lp(sig, 1400) * env, 0.05)
    add(b * bar, np.sin(2 * np.pi * chords[b % 4][0] * k) * env, 0.35)  # sub bass
# arpeggio (starts after cover)
step = beat / 4
for i in range(int(T / step)):
    st = i * step
    if st > T - 2.5: continue
    ch = chords[int(st // bar) % 4]
    f = ch[1:][i % 3] * (2 if (i // 3) % 2 else 4)
    L = int(0.22 * SR); k = np.arange(L) / SR
    add(st, (np.sin(2 * np.pi * f * k) + 0.3 * np.sin(4 * np.pi * f * k)) * np.exp(-k * 26), 0.09 if i % 4 else 0.13)
# soft kick pulse on beats 1 & 3, hat ticks on off-beats
for i in range(int(T / beat)):
    st = i * beat
    if st > T - 2.0: continue
    if i % 2 == 0:
        k = np.arange(int(.3 * SR)) / SR; ph = 2 * np.pi * np.cumsum(42 + 90 * np.exp(-k * 28)) / SR
        add(st, np.sin(ph) * np.exp(-k * 10), 0.45)
    k = np.arange(int(.05 * SR)) / SR
    add(st + beat / 2, hp(rng.standard_normal(len(k)), 7000) * np.exp(-k * 80), 0.06)
# transitions: reverse shimmer swell into each cut, then a deep boom
for st in list(itertools.accumulate(DUR))[:-1]:
    L = int(0.8 * SR); k = np.arange(L) / SR
    add(st - 0.8, hp(rng.standard_normal(L), 3000) * (k / 0.8) ** 3, 0.18)
    k = np.arange(int(1.6 * SR)) / SR; ph = 2 * np.pi * np.cumsum(30 + 60 * np.exp(-k * 6)) / SR
    add(st, np.sin(ph) * np.exp(-k * 2.5), 0.6)
# sonar ping on each cut (and at 0 s)
for st in [0.0] + list(itertools.accumulate(DUR))[:-1]:
    k = np.arange(int(1.2 * SR)) / SR
    add(st + 0.03, np.sin(2 * np.pi * 1568 * k) * np.exp(-k * 5), 0.16)
k = np.arange(int(2.5 * SR)) / SR; ph = 2 * np.pi * np.cumsum(30 + 70 * np.exp(-k * 5)) / SR
add(0.02, np.sin(ph) * np.exp(-k * 2), 0.8)
mix *= np.clip(t / 0.03, 0, 1) * np.clip((T - t) / 2.0, 0, 1)
mix = mix / np.max(np.abs(mix)) * 0.7
st = np.stack([mix, np.roll(mix, 220)], 1)
wavfile.write(out, SR, (st * 32767).astype(np.int16))
print("ok")
