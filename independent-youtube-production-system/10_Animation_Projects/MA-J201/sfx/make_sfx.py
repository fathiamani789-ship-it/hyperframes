#!/usr/bin/env python3
"""MA-J201 v2 — synthesized SFX elements (pure Python, deterministic, no external assets).
48 kHz mono 16-bit WAV into elements/. Each element normalized to its cue-sheet target peak.
Mixing happens in mix_sfx.py. Element peaks (design targets, dBFS): stamp_hit -3.1 max, all others lower.
"""
import math, os, random, struct, wave

SR = 48000
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "elements")
os.makedirs(OUT, exist_ok=True)

def write_wav(name, samples, target_peak):
    """Normalize to target_peak, write 16-bit PCM mono WAV. Returns (path, peak_db)."""
    peak = max(1e-9, max(abs(s) for s in samples))
    g = target_peak / peak
    frames = b"".join(struct.pack("<h", max(-32767, min(32767, int(s * g * 32767)))) for s in samples)
    path = os.path.join(OUT, name)
    with wave.open(path, "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes(frames)
    db = 20 * math.log10(target_peak)
    print(f"{name:16s} {len(samples)/SR:5.2f}s  target peak {db:6.1f} dBFS")
    return path

def env_raised(t, dur, atk, rel_start):
    """Raised-cosine attack/release envelope."""
    if t < atk:
        return 0.5 - 0.5 * math.cos(math.pi * t / atk)
    if t > rel_start:
        u = min(1.0, (t - rel_start) / max(1e-6, dur - rel_start))
        return 0.5 + 0.5 * math.cos(math.pi * u)
    return 1.0

class BiquadBP:
    """RBJ constant-peak-gain bandpass with per-sample frequency (sweep)."""
    def __init__(self, sr=SR):
        self.sr = sr; self.x1 = self.x2 = self.y1 = self.y2 = 0.0
    def step(self, x, f, q):
        w0 = 2 * math.pi * f / self.sr
        alpha = math.sin(w0) / (2 * q)
        a0 = 1 + alpha; a1 = -2 * math.cos(w0); a2 = 1 - alpha
        b0 = alpha / a0; b1 = 0.0; b2 = -alpha / a0
        a1 /= a0; a2 /= a0
        y = b0 * x + b1 * self.x1 + b2 * self.x2 - a1 * self.y1 - a2 * self.y2
        self.x2 = self.x1; self.x1 = x; self.y2 = self.y1; self.y1 = y
        return y

def sweep_whoosh(name, dur, f_lo, f_hi, q, atk, rel, seed, target, flutter_hz=0.0, one_way=False):
    """Noise through sweeping bandpass. Triangle sweep (up-down) unless one_way (rising)."""
    rng = random.Random(seed)
    bp = BiquadBP(); out = []
    n = int(dur * SR)
    for i in range(n):
        t = i / SR
        u = t / dur
        if one_way:
            f = f_lo + (f_hi - f_lo) * u
        else:
            f = f_lo + (f_hi - f_lo) * (1 - abs(2 * u - 1))
        y = bp.step(rng.gauss(0, 1), f, q)
        e = env_raised(t, dur, atk, rel)
        if flutter_hz:
            e *= 0.7 + 0.3 * math.sin(2 * math.pi * flutter_hz * t)
        out.append(y * e)
    return write_wav(name, out, target)

def lp_onepole(x, fc, state):
    a = math.exp(-2 * math.pi * fc / SR)
    y = state + a * (x - state)
    return y, y

# --- whoosh (strong, whip entries) ---
sweep_whoosh("whoosh.wav", 0.45, 300, 2900, 1.1, 0.10, 0.26, 101, 0.30)
# --- whoosh_soft (push/pull/rise/sink/blur) ---
sweep_whoosh("whoosh_soft.wav", 0.55, 250, 1200, 0.9, 0.16, 0.30, 202, 0.24)
# --- scrub (timeline sweep start, rising with flutter) ---
sweep_whoosh("scrub.wav", 0.55, 400, 1700, 1.0, 0.08, 0.32, 303, 0.30, flutter_hz=16.0, one_way=True)

# --- dip (veil swell): brown-ish noise + 58 Hz sub ---
def make_dip():
    rng = random.Random(404); out = []; st = 0.0
    n = int(0.85 * SR)
    for i in range(n):
        t = i / SR
        st, y = lp_onepole(rng.gauss(0, 1), 320, st)
        e = env_raised(t, 0.85, 0.28, 0.48)
        out.append((y * 0.9 + 0.55 * math.sin(2 * math.pi * 58 * t)) * e)
    return write_wav("dip.wav", out, 0.38)
make_dip()

# --- stamp_hit: sub thuds + smack transient ---
def make_stamp():
    rng = random.Random(505); out = []; st = 0.0
    n = int(0.6 * SR)
    for i in range(n):
        t = i / SR
        sm = rng.gauss(0, 1)
        st, lp = lp_onepole(sm, 900, st)
        hp = sm - lp
        y = (math.sin(2 * math.pi * 62 * t) * math.exp(-7 * t)
             + 0.7 * math.sin(2 * math.pi * 38 * t) * math.exp(-6 * t)
             + hp * math.exp(-16 * t))
        out.append(y)
    return write_wav("stamp_hit.wav", out, 0.70)
make_stamp()

# --- rubble tail: modulated low noise ---
def make_rubble():
    rng = random.Random(606); out = []; st = 0.0
    n = int(1.5 * SR)
    for i in range(n):
        t = i / SR
        st, y = lp_onepole(rng.gauss(0, 1), 210, st)
        m = (0.55 + 0.45 * math.sin(2 * math.pi * 7 * t) + 0.35 * math.sin(2 * math.pi * 13.7 * t)) * math.exp(-2.4 * t)
        out.append(y * m)
    return write_wav("rubble.wav", out, 0.42)
make_rubble()

# --- tick: bright click ---
def make_tick():
    rng = random.Random(707); out = []; st = 0.0
    n = int(0.06 * SR)
    for i in range(n):
        t = i / SR
        sm = rng.gauss(0, 1)
        st, lp = lp_onepole(sm, 3500, st)
        out.append(math.sin(2 * math.pi * 1900 * t) * math.exp(-150 * t) + (sm - lp) * math.exp(-120 * t))
    return write_wav("tick.wav", out, 0.50)
make_tick()

# --- land_thud: counter "4" lock ---
def make_land():
    out = []; n = int(0.4 * SR)
    for i in range(n):
        t = i / SR
        out.append(math.sin(2 * math.pi * 160 * t) * math.exp(-10 * t)
                   + 0.6 * math.sin(2 * math.pi * 75 * t) * math.exp(-8 * t))
    return write_wav("land_thud.wav", out, 0.50)
make_land()

# --- shimmer: glass cluster for titles/chapters/timeline end ---
def make_shimmer():
    out = []; n = int(1.4 * SR)
    parts = [(1568, 0.50), (2093, 0.38), (2637, 0.28), (3520, 0.18)]
    for i in range(n):
        t = i / SR
        e = env_raised(t, 1.4, 0.08, 0.45)
        out.append(sum(g * math.sin(2 * math.pi * f * t) for f, g in parts) * e)
    return write_wav("shimmer.wav", out, 0.32)
make_shimmer()

# --- bloom: warm end-card pad ---
def make_bloom():
    out = []; n = int(3.0 * SR); st = 0.0
    parts = [(65.41, 0.60), (98.0, 0.40), (130.81, 0.30), (196.0, 0.15)]
    for i in range(n):
        t = i / SR
        e = env_raised(t, 3.0, 0.9, 1.6)
        y = sum(g * math.sin(2 * math.pi * f * t) for f, g in parts)
        st, y = lp_onepole(y, 600, st)
        out.append(y * e)
    return write_wav("bloom.wav", out, 0.42)
make_bloom()

print("DONE elements ->", OUT)
