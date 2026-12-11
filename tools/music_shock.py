"""music_shock.py (Fri 2026-12-11, One-fact shock Reel): ORIGINAL seamless-LOOP soundtrack for ~13.5 s Reels.
Tempo is set so the length is a whole number of bars (13.5 s = 6 bars at 106.67 bpm) and every sound is mixed
CIRCULARLY (tails past the end wrap to the start), so when Instagram loops the Reel the music continues with no seam.
D minor (Dm - Bb - F - C), detuned-saw pad, 16th-note pluck arpeggio, kick + hats from beat 1, riser + boom on slide changes.
Usage: DUR=2.5,8,3 python3 music_shock.py out.wav 13.5
"""
import numpy as np, sys, os, itertools
from scipy.io import wavfile
from scipy.signal import butter, lfilter
SR = 44100; out = sys.argv[1]; T = float(sys.argv[2]) if len(sys.argv) > 2 else 13.5
n = int(SR * T); mix = np.zeros(n); rng = np.random.default_rng(11)
DUR = [float(x) for x in os.environ.get("DUR", "2.5,8,3").split(",")]
BARS = max(1, round(T / 2.25)); bar = T / BARS; beat = bar / 4
def lp(x, f): b, a = butter(2, f / (SR / 2)); return lfilter(b, a, x)
def hp(x, f): b, a = butter(2, f / (SR / 2), "high"); return lfilter(b, a, x)
def add(st, sig, vol=1.0):  # circular mix -> seamless loop
    i0 = int(round(st * SR)) % n
    idx = (i0 + np.arange(len(sig))) % n
    np.add.at(mix, idx, vol * sig)
def saw(f, k, det=0.0):
    return sum(np.sin(2 * np.pi * f * (1 + det) * h * k) / h for h in range(1, 9))

chords = [[73.42, 146.83, 174.61, 220.0], [58.27, 116.54, 146.83, 174.61], [87.31, 174.61, 220.0, 261.63], [65.41, 130.81, 164.81, 196.0]]
for b in range(BARS):
    L = int((bar + 0.8) * SR); k = np.arange(L) / SR
    env = np.clip(k / 0.05, 0, 1) * np.clip((bar + 0.8 - k) / 0.8, 0, 1)
    ch = chords[b % 4]
    add(b * bar, lp(sum(saw(f, k) + saw(f, k, 0.005) for f in ch[1:]), 1600) * env, 0.045)
    add(b * bar, np.sin(2 * np.pi * ch[0] * k) * env, 0.32)
step = beat / 4
for i in range(int(round(T / step))):
    st = i * step; ch = chords[int(st // bar) % 4]
    f = ch[1:][i % 3] * (2 if (i // 3) % 2 else 4)
    L = int(0.2 * SR); k = np.arange(L) / SR
    add(st, (np.sin(2 * np.pi * f * k) + 0.35 * np.sin(4 * np.pi * f * k)) * np.exp(-k * 20), 0.08 if i % 4 else 0.12)
for i in range(int(round(T / beat))):
    st = i * beat
    k = np.arange(int(.3 * SR)) / SR; ph = 2 * np.pi * np.cumsum(45 + 95 * np.exp(-k * 28)) / SR
    add(st, np.sin(ph) * np.exp(-k * 10), 0.5 if i % 2 == 0 else 0.3)
    k = np.arange(int(.05 * SR)) / SR
    add(st + beat / 2, hp(rng.standard_normal(len(k)), 7000) * np.exp(-k * 80), 0.07)
# riser + boom into each slide change AND into the loop point (t = 0)
for st in [0.0] + list(itertools.accumulate(DUR))[:-1]:
    L = int(0.8 * SR); k = np.arange(L) / SR
    add(st - 0.8, hp(rng.standard_normal(L), 3000) * (k / 0.8) ** 3, 0.16)
    k = np.arange(int(1.4 * SR)) / SR; ph = 2 * np.pi * np.cumsum(30 + 65 * np.exp(-k * 6)) / SR
    add(st, np.sin(ph) * np.exp(-k * 2.5), 0.6)
mix = mix / np.max(np.abs(mix)) * 0.7
st = np.stack([mix, np.roll(mix, 220)], 1)
wavfile.write(out, SR, (st * 32767).astype(np.int16))
print("ok", BARS, "bars", round(60 / beat, 2), "bpm")
