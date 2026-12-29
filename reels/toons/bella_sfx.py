"""Sound effects for the Bella episodes, synthesised in code (no samples, no credits).

Each episode gets a cue list of (time, sound) matching the approved scripts. Output is a
48 kHz stereo WAV the length of the reel, peak-limited, for muxing with -c:v copy.

    python3 reels/toons/bella_sfx.py perfect_patient out.wav
    python3 reels/toons/bella_sfx.py just_fluffy out.wav
"""
import sys
import numpy as np
from scipy.signal import butter, sosfilt
from scipy.io import wavfile

SR = 48000
rng = np.random.default_rng(7)


def t_(d):
    return np.arange(int(d * SR)) / SR


def env(n, a=0.01, r=0.1):
    e = np.ones(n)
    na, nr = max(1, int(a * SR)), max(1, int(r * SR))
    e[:na] = np.linspace(0, 1, na)
    e[-nr:] *= np.linspace(1, 0, nr)
    return e


def band(x, lo, hi, order=2):
    return sosfilt(butter(order, [lo, hi], btype="band", fs=SR, output="sos"), x)


def lowp(x, f, order=2):
    return sosfilt(butter(order, f, btype="low", fs=SR, output="sos"), x)


def tone(freq, d, harm=((1, 1.0),)):
    """freq: array (Hz per sample) or float."""
    n = int(d * SR)
    f = np.full(n, freq) if np.isscalar(freq) else freq[:n]
    ph = 2 * np.pi * np.cumsum(f) / SR
    return sum(a * np.sin(k * ph) for k, a in harm)


def whimper(d=0.55, f0=1050, f1=720):
    t = t_(d)
    f = np.linspace(f0, f1, len(t)) + 25 * np.sin(2 * np.pi * 7 * t)
    x = tone(f, d, ((1, 1), (2, .3), (3, .08)))
    x += 0.15 * band(rng.standard_normal(len(t)), 800, 3000)
    return 0.32 * x * env(len(t), .04, .22)


def sigh(d=0.7):
    t = t_(d)
    x = band(rng.standard_normal(len(t)), 300, 1600)
    e = np.minimum(t / 0.15, 1) * np.exp(-np.maximum(t - 0.15, 0) * 4)
    return 0.55 * x * e


def thud(d=0.22):
    t = t_(d)
    f = 85 * np.exp(-t * 4) + 45
    x = tone(f, d) * np.exp(-t * 16) + 0.3 * lowp(rng.standard_normal(len(t)), 400) * np.exp(-t * 40)
    return 0.55 * x


def yip(d=0.11, f0=1300, f1=850):
    t = t_(d)
    f = np.linspace(f0, f1, len(t))
    x = tone(f, d, ((1, 1), (2, .4), (3, .12))) + 0.12 * band(rng.standard_normal(len(t)), 1000, 4000)
    return 0.3 * x * env(len(t), .006, .06)


def pop(d=0.08):
    t = t_(d)
    f = np.linspace(500, 1400, len(t))
    return 0.35 * tone(f, d) * np.exp(-t * 45)


def marimba(freq, d=0.45):
    t = t_(d)
    x = tone(freq, d, ((1, 1), (4, .22), (10, .05)))
    return x * np.exp(-t * 9) * env(len(t), .003, .05)


def uh_oh():
    a, b = marimba(659.3), marimba(523.3, 0.6)
    gap = int(0.22 * SR)
    out = np.zeros(gap + len(b)); out[:len(a)] += a; out[gap:gap + len(b)] += b
    return 0.38 * out


def boing(d=0.65):
    t = t_(d)
    f = 260 * (1 + 0.45 * np.exp(-t * 5) * np.sin(2 * np.pi * 15 * t))
    return 0.4 * tone(f, d, ((1, 1), (2, .2))) * np.exp(-t * 4.5) * env(len(t), .004, .08)


def ticks(d, rate0=22, rate1=14):
    n = int(d * SR); out = np.zeros(n); tt = 0.0
    while tt < d:
        i = int(tt * SR); k = int(0.003 * SR)
        if i + k < n:
            out[i:i + k] += band(rng.standard_normal(k), 2500, 7000) * np.linspace(1, 0, k)
        rate = rate0 + (rate1 - rate0) * tt / d
        tt += 1 / rate
    return 0.5 * out * env(n, .02, .25)


def breath_in(d=0.85):
    t = t_(d)
    x = band(rng.standard_normal(len(t)), 500, 2600)
    e = (t / d) ** 1.6
    e[-int(.03 * SR):] *= np.linspace(1, 0, int(.03 * SR))
    return 0.42 * x * e


def exhale(d=0.4):
    t = t_(d)
    return 0.5 * lowp(rng.standard_normal(len(t)), 1500) * np.exp(-t * 7) * env(len(t), .01, .1)


def grumble(d=0.7, f=135):
    t = t_(d)
    fr = f + 12 * np.sin(2 * np.pi * 3 * t)
    saw = 2 * ((np.cumsum(fr) / SR) % 1) - 1
    x = saw * (0.6 + 0.4 * np.sin(2 * np.pi * 24 * t))
    return 0.3 * lowp(x, 500, 4) * env(len(t), .06, .2)


def room(d):
    n = int(d * SR)
    return 0.012 * lowp(rng.standard_normal(n), 700)


CUES = {
    "perfect_patient": (9.0, [
        (0.00, whimper()), (0.95, whimper(0.42, 980, 760)), (2.00, thud()), (2.15, sigh()),
        *[(tt, yip(0.11, 1300 + 120 * (i % 3), 860)) for i, tt in enumerate([2.70, 3.05, 3.45, 4.00, 4.35, 4.78, 5.08])],
        (5.64, pop()), (6.22, uh_oh()),
    ], [(2.6, 9.0, room)]),
    "just_fluffy": (8.5, [
        (0.32, boing()), (0.36, ticks(2.4)), (2.85, pop()), (3.12, breath_in()), (5.60, exhale()),
        (6.30, grumble(0.7)), (7.25, grumble(0.6, 120)),
    ], []),
}


def build(name, out_path):
    dur, cues, beds = CUES[name]
    mix = np.zeros(int(dur * SR))
    for start, x in cues:
        i = int(start * SR); j = min(len(mix), i + len(x)); mix[i:j] += x[:j - i]
    for a, b, fn in beds:
        i, j = int(a * SR), int(b * SR); mix[i:j] += fn(b - a)[:j - i]
    peak = np.max(np.abs(mix)) or 1
    mix *= 10 ** (-4 / 20) / peak              # peaks at -4 dBFS
    mix[-int(0.05 * SR):] *= np.linspace(1, 0, int(0.05 * SR))
    st = np.stack([mix, mix], axis=1)
    wavfile.write(out_path, SR, (st * 32767).astype(np.int16))
    return out_path


if __name__ == "__main__":
    print(build(sys.argv[1], sys.argv[2]))
