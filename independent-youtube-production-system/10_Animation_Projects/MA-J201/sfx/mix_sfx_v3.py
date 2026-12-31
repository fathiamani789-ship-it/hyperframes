#!/usr/bin/env python3
"""MA-J201 v2 — SFX cue-sheet mixer.
Reads ../project_v2/cue_anchors.json, places synthesized elements (elements/*.wav)
on a full-length timeline, renders sfx_bus.wav (48 kHz mono) and cue_sheet.md.
Final narration+SFX mix (with -3 dBFS ceiling limiter) is done at assembly:
  ffmpeg -i narration_full.mp3 -i sfx_bus.wav -filter_complex
  "[0:a]aresample=48000,volume=0.912[a];[1:a]aresample=48000[b];[a][b]amix=inputs=2:normalize=0,alimiter=limit=0.7079:attack=2:release=60:level=false[mix]" -map "[mix]" mix.wav
"""
import json, math, os, struct, wave
from array import array

HERE = os.path.dirname(os.path.abspath(__file__))
SR = 48000
TOTAL = 673.709  # film incl. 5 s end pad (narration ends 668.709)
anchors = json.load(open(os.path.join(HERE, "..", "project_v3", "cue_anchors.json")))

def load_elem(name):
    with wave.open(os.path.join(HERE, "elements", name), "rb") as w:
        raw = w.readframes(w.getnframes())
    a = array("h"); a.frombytes(raw)
    return a

ELEM = {n: load_elem(n + ".wav") for n in
        ["whoosh", "whoosh_soft", "dip", "stamp_hit", "rubble", "tick", "land_thud", "shimmer", "scrub", "bloom"]}

# cue gains (element files already peak-normalized; gain <= 1.0). Resulting PEAK = file_peak * gain.
GAINS = {"whoosh": 0.60, "whoosh_soft": 0.60, "dip": 0.80, "stamp_hit": 1.00, "rubble": 0.80,
         "tick": 0.16, "land_thud": 0.45, "shimmer_ch": 0.35, "shimmer_title": 0.35,
         "shimmer_tl": 0.30, "scrub": 0.60, "bloom": 0.50}

cues = []  # (time, element_key, gain, note)
def add(t, elem, gain_key, note):
    cues.append((round(t, 3), elem, GAINS[gain_key], note))

# 1) per-scene entry transitions (from cue sheet ledger in cue_anchors.json)
for sc in anchors["scenes_chrono"]:
    kind = sc["sfx"]
    if kind == "none":
        continue
    lead = 0.10 if kind == "dip" else 0.05
    add(sc["start"] - lead, kind, kind, f'scene {sc["sid"]} entry "{sc["entry"]}" {kind}')

# 2) chapter cards: shimmer swell over the veil-dip
for i, ct in enumerate(anchors["chapters"]):
    add(ct + 0.15, "shimmer", "shimmer_ch", f"chapter {i+1} card shimmer")

# 3) title letters
add(0.05, "shimmer", "shimmer_title", "main title letter-stagger shimmer")

# 4) verdict stamps: hit exactly on the verdict word + rubble settle tail
for sid, at in anchors["stamps"].items():
    add(at, "stamp_hit", "stamp_hit", f'S{sid} verdict stamp hit (word anchor {at:.3f}s)')
    add(at + 0.30, "rubble", "rubble", f'S{sid} stamp rubble/settling tail')

# 5) 20->4 counter: ticks per step, thud when "4" locks
c = anchors["counter"]
for k in range(16):
    add(c["start"] + k * c["step"], "tick", "tick", f'counter step {k+1}/16 (20->{19-k})')
add(c["landed"], "land_thud", "land_thud", 'counter lands on "4"')

# 6) 153->300 AC timeline: scrub at sweep start, shimmer at completion
tl = anchors["timeline"]
add(tl["t0"] - 0.02, "scrub", "scrub", "timeline scrub sweep start (153 AC)")
add(tl["t1"], "shimmer", "shimmer_tl", "timeline reaches 300 AC")

# 7) end card bloom (S120)
add(668.80, "bloom", "bloom", "end card warm bloom")

cues.sort()
print(f"{len(cues)} cues")

# --- render bus (pure-python sample summing with soft saturation guard) ---
n_total = int(TOTAL * SR)
bus = array("h", bytes(2 * n_total))
for (t, elem, gain, note) in cues:
    src = ELEM[elem]
    off = int(t * SR)
    for i, s in enumerate(src):
        j = off + i
        if j >= n_total:
            break
        v = int(bus[j] + s * gain)
        bus[j] = 32767 if v > 32767 else (-32768 if v < -32768 else v)

peak = max(1, max(abs(s) for s in bus))
print(f"sfx_bus peak: {20*math.log10(peak/32767):.1f} dBFS")

bus_path = os.path.join(HERE, "sfx_bus_v3.wav")
with wave.open(bus_path, "wb") as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes(bus.tobytes())

# --- cue sheet ---
lines = ["# MA-J201 v3 — SFX Cue Sheet", "",
         "All sounds synthesized in-repo (`make_sfx.py`, ffmpeg-free Python DSP, deterministic seeds).",
         "No external/licensed audio used. Element peaks normalized at synthesis; cue gain <= 1.0.",
         "Final mix: narration -0.8 dB + bus summed, brick-wall ceiling at -3.0 dBFS (alimiter limit=0.7079).",
         f"Bus rendered peak: **{20*math.log10(peak/32767):.1f} dBFS** (before narration sum).",
         "", "| # | Time (s) | Element | Gain | Cue |", "|---|---|---|---|---|"]
for i, (t, elem, gain, note) in enumerate(cues, 1):
    lines.append(f"| {i} | {t:.3f} | {elem} | {gain:.2f} | {note} |")
open(os.path.join(HERE, "cue_sheet_v3.md"), "w").write("\n".join(lines) + "\n")
print("wrote", bus_path, "and cue_sheet.md")
