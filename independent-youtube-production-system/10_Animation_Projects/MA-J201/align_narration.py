#!/usr/bin/env python3
"""MA-J201 v3 — forced alignment of narration to its script.

v1/v2 timings were char-proportional estimates (measured drift: median 0.36s,
p90 0.86s, anchors +0.7-0.84s late). This aligner measures the real pauses in
narration_full.mp3 (ffmpeg silencedetect) and DP-matches them monotonically to
every intra-unit sentence boundary, then derives word timings inside each
sentence (comma-group pauses snapped to real gaps; syllable-weighted inside
groups). Unit (chunk) boundaries are exact anchors from measured mp3 durations.

Output: project_v3_time/aligned.json
  {units:[{key,start,end}], sentences:[{text,start,end,speech_start,speech_end,
   unit, words:[{t,start,end}]}]}   (start/end = caption display span)
"""
import json, math, os, re, subprocess

ROOT = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(ROOT, '..', '..'))
AUD = os.path.join(REPO, '09_Audio_Assets/MA-J201/narration')
FULL = os.path.join(AUD, 'narration_full.mp3')
OUT = os.path.join(ROOT, 'project_v3_time')
os.makedirs(OUT, exist_ok=True)

UNITS = [
    ('b0', 'beat0_part01'), ('b1', 'beat1_part02'), ('b2a', 'beat2_part03'),
    ('b2b', 'beat2_part04'), ('b3a', 'beat3_part05'), ('b3b', 'beat3_part06'),
    ('b4', 'beat4_part07'), ('b5a', 'beat5_part08'), ('b5b', 'beat5_part09'),
    ('b6a', 'beat6_part10'), ('b6b', 'beat6_part11'),
]

def dur_of(mp3):
    out = subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries',
                                   'format=duration', '-of', 'csv=p=0', mp3], text=True)
    return float(out.strip())

def sentences_of(text):
    parts = re.split(r'(?<=[.!?])\s+', text.strip())
    out = []
    for p in parts:
        p = p.strip()
        while len(p) > 96:
            cut = p.rfind(', ', 0, 96)
            if cut < 40: cut = p.find(' ', 60)
            out.append(p[:cut + 1]); p = p[cut + 1:].strip()
        if p:
            out.append(p if p.endswith(('.', '!', '?')) else p + '.')
    return out

# ---- units, est sentences (char-proportional, same math as v2 = DP priors) ----
UDUR, UTEXT, USTART = {}, {}, {}
_t = 0.0
for k, stem in UNITS:
    UDUR[k] = dur_of(os.path.join(AUD, stem + '.mp3'))
    UTEXT[k] = open(os.path.join(AUD, 'text', stem + '.txt')).read().strip()
    USTART[k] = _t; _t += UDUR[k]
TOTAL = _t

SENT = []  # {text, unit, est_start, est_end}
for k, _ in UNITS:
    ss = sentences_of(UTEXT[k]); tot = sum(len(x) for x in ss) or 1
    cur = USTART[k]
    for x in ss:
        d = UDUR[k] * len(x) / tot
        SENT.append(dict(text=x, unit=k, est_start=cur, est_end=cur + d)); cur += d

# ---- detect pauses in the real audio ----
proc = subprocess.run(['ffmpeg', '-v', 'info', '-i', FULL, '-af',
                       'silencedetect=n=-42dB:d=0.05', '-f', 'null', '-'],
                      capture_output=True, text=True)
pauses = []  # (start, end, dur)
cur = None
for line in proc.stderr.splitlines():
    m = re.search(r'silence_start: ([\d.]+)', line)
    if m: cur = float(m.group(1))
    m = re.search(r'silence_end: ([\d.]+)', line)
    if m and cur is not None:
        pauses.append((cur, float(m.group(1)))); cur = None
print(f"units={len(UNITS)} total={TOTAL:.2f}s sentences={len(SENT)} pauses={len(pauses)}")

# ---- DP: match intra-unit boundaries to pauses (monotonic, skip allowed) ----
bnd = []  # (est_time, unit) for boundaries between consecutive sentences in same unit
for i in range(len(SENT) - 1):
    if SENT[i]['unit'] == SENT[i + 1]['unit']:
        bnd.append((SENT[i]['est_end'], SENT[i]['unit'], i))
N, M = len(bnd), len(pauses)
SKIP = 1.15
def cost(i, j):
    est = bnd[i][0]; s, e = pauses[j]; dur = e - s
    off = abs(e - est)
    if off > 2.2: return 1e9
    w = 1.0 + max(0.0, 0.22 - dur) / 0.22
    return off * w
INF = 1e18
# best[i][j]: min cost assigning first i boundaries considering pauses[0..j]
prev_row = [0.0] * M          # i=0 boundaries assigned, j pauses considered
choice = []                    # per i: list per j of ('assign', prev_j) / ('skipb',) / ('skipj',)
assign_of = {}
for i in range(1, N + 1):
    row = [INF] * M; ch = [None] * M
    run_best = INF; run_idx = -1
    for j in range(M):
        c = cost(i - 1, j)
        cand = prev_row[j - 1] + c if (j > 0 and c < 1e8) else INF
        opts = []
        if j > 0: opts.append((row[j - 1], 'skipj'))            # pause j unused
        if j > 0 and cand < 1e17: opts.append((cand, 'assign')) # boundary i-1 <- pause j
        opts.append((prev_row[j] + SKIP, 'skipb'))              # boundary i-1 skipped (interpolated later)
        v, kind = min(opts)
        row[j] = v; ch[j] = kind
    choice.append(ch)
    prev_row = row
# backtrack
j = M - 1; assigned = {}; i = N
while i > 0 and j >= 0:
    ch = choice[i - 1][j]
    if ch == 'assign':
        assigned[bnd[i - 1][2]] = j; i -= 1; j -= 1
    elif ch == 'skipb':
        assigned[bnd[i - 1][2]] = None; i -= 1
    else:  # skipj: pause j unused, same boundary
        j -= 1
print(f"DP boundaries assigned: {sum(1 for v in assigned.values() if v is not None)}/{N}")

# ---- sentence speech spans from assigned pauses ----
# start_0 = unit start; start_{i+1} = assigned pause end (or interpolated); speech_end_i = assigned pause start
starts = {}
ends = {}
for idx, s in enumerate(SENT):
    if idx == 0 or SENT[idx - 1]['unit'] != s['unit']:
        starts[idx] = USTART[s['unit']]
for i in range(len(SENT) - 1):
    if SENT[i]['unit'] != SENT[i + 1]['unit']:
        ends[i] = USTART[SENT[i + 1]['unit']]
for bi, (est, unit, si) in enumerate(bnd):
    pj = assigned.get(si)
    if pj is not None:
        starts[si + 1] = pauses[pj][1]
        ends[si] = pauses[pj][0]
# interpolate unassigned boundaries by est proportions between known neighbours (same unit)
for unit in [k for k, _ in UNITS]:
    idxs = [i for i, s in enumerate(SENT) if s['unit'] == unit]
    known = [(SENT[i]['est_start'], starts.get(i)) for i in idxs if i in starts]
    for i in idxs:
        if i not in starts:
            est = SENT[i]['est_start']
            lo = max([k for k in known if k[0] <= est], key=lambda x: x[0], default=None)
            hi = min([k for k in known if k[0] >= est], key=lambda x: x[0], default=None)
            if lo and hi and hi[0] > lo[0]:
                starts[i] = lo[1] + (hi[1] - lo[1]) * (est - lo[0]) / (hi[0] - lo[0])
            elif lo: starts[i] = lo[1] + (est - lo[0])
            elif hi: starts[i] = hi[1] - (hi[0] - est)
            else: starts[i] = est
    # speech_end for last sentence of unit = unit end; for others default = next start - min pause est
    for a, b in zip(idxs, idxs[1:]):
        if a not in ends:
            ends[a] = starts[b] - 0.18
    ends[idxs[-1]] = USTART[unit] + UDUR[unit]
    # sanity clamp
    for i in idxs:
        starts[i] = max(USTART[unit], min(starts[i], USTART[unit] + UDUR[unit] - 0.1))
        ends[i] = max(starts[i] + 0.15, min(ends[i], USTART[unit] + UDUR[unit]))

# ---- syllable weights + word timing ----
NUMW = {'0':'ze ro','1':'one','2':'two','3':'three','4':'four','5':'five','6':'six','7':'seven','8':'eight','9':'nine',
        '10':'ten','11':'eleven','12':'twelve','13':'thirteen','14':'fourteen','15':'fifteen','16':'sixteen',
        '17':'seventeen','18':'eighteen','19':'nineteen','20':'twenty','30':'thirty','40':'forty','50':'fifty',
        '60':'sixty','70':'seventy','80':'eighty','90':'ninety','100':'hundred','1000':'thousand'}
def syl_word(w):
    w = re.sub(r'[^a-z]', '', w.lower())
    if not w: return 1
    n = len(re.findall(r'[aeiouy]+', w))
    if w.endswith('e') and n > 1: n -= 1
    return max(1, n)
def syl_token(tok):
    m = re.match(r'^(\d[\d,]*)(.*)$', tok.strip('.,!?;:"()'))
    if m and m.group(1):
        num = m.group(1).replace(',', '')
        try:
            v = int(num)
            if v < 1000:
                parts = []
                if v >= 100: parts.append(NUMW[str(v // 100)]); parts.append('hundred')
                r = v % 100
                if r >= 20: parts.append(NUMW[str((r // 10) * 10)]); 
                if r % 10: parts.append(NUMW[str(r % 10)])
                if r > 0 and r < 20: parts.append(NUMW[str(r)])
                s = sum(syl_word(p) for p in parts) if parts else 1
            elif NUMW.get(str(v)): s = syl_word(NUMW[str(v)])
            else: s = len(num)  # digit-by-digit fallback
        except ValueError:
            s = len(num)
        return max(1, s)
    return syl_word(tok)
def tok_weight(tok):
    return syl_token(tok) * 2.0 + min(len(tok), 12) * 0.12

def word_times(text, ss, se):
    """Warp syllable-weighted word positions around REAL internal pauses.
    Internal pauses >=0.15s (commas, dramatic beats) split the sentence into
    speech segments; words are assigned to segments by their estimated
    midpoint, then syllable-distributed inside the true segment span."""
    toks = text.split(' ')
    weights = [tok_weight(t) for t in toks]; tot = sum(weights) or 1
    est = []; cur = ss
    for w in weights:
        nxt = cur + (se - ss) * w / tot; est.append((cur, nxt)); cur = nxt
    inner = [(ps, pe) for (ps, pe) in pauses
             if pe - ps >= 0.15 and ps > ss + 0.12 and pe < se - 0.08]
    mids = [(ps + pe) / 2 for (ps, pe) in inner]
    bounds = []
    prev_end = ss
    for (ps, pe) in inner:
        bounds.append((prev_end, ps)); prev_end = pe
    bounds.append((prev_end, se))
    words = []
    for k, (gs, ge) in enumerate(bounds):
        grp = [j for j, (a, b) in enumerate(est)
               if sum(1 for pm in mids if (a + b) / 2 >= pm) == k]
        if not grp: continue
        gw = [weights[j] for j in grp]; tw = sum(gw) or 1
        cur2 = gs
        for idx, j in enumerate(grp):
            wend = ge if idx == len(grp) - 1 else cur2 + (ge - gs) * gw[idx] / tw
            words.append(dict(t=toks[j], start=round(cur2, 3), end=round(wend, 3)))
            cur2 = wend
    words.sort(key=lambda w: w['start'])
    assert [w['t'] for w in words] == toks, (text, [w['t'] for w in words])
    return words

out_sent = []
for i, s in enumerate(SENT):
    ss, se = starts[i], ends[i]
    disp_end = starts[i + 1] if i + 1 < len(SENT) else TOTAL
    out_sent.append(dict(text=s['text'], unit=s['unit'],
                         start=round(ss, 3), end=round(disp_end, 3),
                         speech_start=round(ss, 3), speech_end=round(se, 3),
                         words=word_times(s['text'], ss, se)))

# ---- validation stats ----
resid = []
for bi, (est, unit, si) in enumerate(bnd):
    pj = assigned.get(si)
    if pj is not None: resid.append(abs(pauses[pj][1] - est))
resid.sort()
def q(p): return resid[min(len(resid) - 1, int(p * len(resid)))] if resid else 0
print(f"alignment: assigned {len(resid)}/{N} boundaries; est->true shift median={q(0.5):.2f}s p90={q(0.9):.2f}s max={resid[-1] if resid else 0:.2f}s")

data = dict(units=[dict(key=k, start=round(USTART[k], 3), end=round(USTART[k] + UDUR[k], 3)) for k, _ in UNITS],
            total=round(TOTAL, 3), sentences=out_sent)
json.dump(data, open(os.path.join(OUT, 'aligned.json'), 'w'), indent=1, ensure_ascii=False)
print("wrote aligned.json:", len(out_sent), "sentences,", sum(len(s['words']) for s in out_sent), "words")
