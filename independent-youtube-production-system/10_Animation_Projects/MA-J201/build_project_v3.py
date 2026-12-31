#!/usr/bin/env python3
"""MA-J201 The Death of Dragons — HyperFrames v3 generator (alignment rebuild).

Owner verdict on v2: captions/visuals not aligning with narration. Root cause
measured: v1/v2 timings were char-proportional estimates (median boundary error
0.36s, p90 0.86s). v3 consumes project_v3_time/aligned.json — sentence/word
times force-aligned to the real audio pauses (align_narration.py, DP matching).
Scene cuts snap to true sentence starts; captions are karaoke word-reveal at
aligned word starts; stamps/counter/timeline anchor to aligned word times;
overlay labels anchor to their spoken sentences; camera/transition amplitudes
bumped ~40% vs v2. Same locked script/narration/plates. SFX mixed post-render.

Run: PATH with ffmpeg/ffprobe; gsap at /tmp/gsapdl/package/dist/gsap.min.js
     python3 align_narration.py && python3 build_project_v3.py
Output: project_v3/part1..3 + captions.srt + timing.json + cue_anchors.json
"""
import json, os, random, re, shutil, subprocess, sys

NL = chr(10)
ROOT = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(ROOT, '..', '..', '..'))
AUD = os.path.join(REPO, 'independent-youtube-production-system/09_Audio_Assets/MA-J201/narration')
IMGROOT = os.path.join(REPO, 'independent-youtube-production-system/08_Visual_Assets/MA-J201_Dragons')
END_PAD = 5.0
SEED = 20261231

UNITS = [
    ('b0',  'beat0_part01', 'b0'),
    ('b1',  'beat1_part02', 'b1'),
    ('b2a', 'beat2_part03', 'b2'),
    ('b2b', 'beat2_part04', 'b2'),
    ('b3a', 'beat3_part05', 'b3'),
    ('b3b', 'beat3_part06', 'b3'),
    ('b4',  'beat4_part07', 'b4'),
    ('b5a', 'beat5_part08', 'b5'),
    ('b5b', 'beat5_part09', 'b5'),
    ('b6a', 'beat6_part10', 'b6'),
    ('b6b', 'beat6_part11', 'b6'),
]

def dur_of(mp3):
    out = subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', mp3], text=True)
    return float(out.strip())

UDUR, UTEXT, UBEAT = {}, {}, {}
for k, stem, bk in UNITS:
    UDUR[k] = dur_of(os.path.join(AUD, stem + '.mp3'))
    UTEXT[k] = open(os.path.join(AUD, 'text', stem + '.txt')).read().strip()
    UBEAT[k] = bk

USTART = {}
_t = 0.0
for k, _, _ in UNITS:
    USTART[k] = _t; _t += UDUR[k]
TOTAL_NARR = _t

BEAT_UNITS = {}
for k, _, bk in UNITS:
    BEAT_UNITS.setdefault(bk, []).append(k)
BSTART, BDUR = {}, {}
for bk, ks in BEAT_UNITS.items():
    BSTART[bk] = USTART[ks[0]]
    BDUR[bk] = sum(UDUR[k] for k in ks)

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

EST = []  # char-proportional estimates (v2 method) — kept ONLY to map scenes->sentences
for k, _, _ in UNITS:
    ss = sentences_of(UTEXT[k]); tot = sum(len(x) for x in ss) or 1
    cur = USTART[k]
    for x in ss:
        d = UDUR[k] * len(x) / tot
        EST.append((cur, cur + d, x)); cur += d

# v3: forced-aligned timings measured from the real audio (align_narration.py)
_AL = json.load(open(os.path.join(ROOT, 'project_v3_time', 'aligned.json')))
assert abs(_AL['total'] - TOTAL_NARR) < 0.05, (_AL['total'], TOTAL_NARR)
SENT = []    # (display_start, display_end, text) global — ALIGNED
AWORDS = []  # parallel: [(token, word_start, word_end), ...]
SENT_BEAT = []
_ubeat = {k: bk for k, _, bk in UNITS}
for _s in _AL['sentences']:
    SENT.append((_s['start'], _s['end'], _s['text']))
    AWORDS.append([(w['t'], w['start'], w['end']) for w in _s['words']])
    SENT_BEAT.append(_ubeat[_s['unit']])
assert len(SENT) == len(EST) and all(a[2] == b[2] for a, b in zip(SENT, EST)), 'sentence list mismatch'

BEAT_SCENES = {
    'b0': ([1,2,3,4,5,6,7,8,9,10],
           [0,.034,.097,.189,.331,.449,.587,.787,.926,.946,1.0]),
    'b1': ([11,12,13,14,15,16,17,18,19,20],
           [0,.444,.576,.685,.772,.859,.895,.931,.966,.983,1.0]),
    'b2': ([21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40],
           [0,.039,.077,.116,.155,.193,.232,.270,.309,.348,.387,.425,.464,.503,.542,.580,.643,.701,.764,.839,1.0]),
    'b3': ([41,42,43,44,45,46,47,48,49,51,53,52,54,56,55,50,57,58,59,60],
           [0,.059,.120,.177,.205,.239,.293,.334,.374,.417,.437,.482,.521,.564,.590,.613,.671,.745,.777,.855,1.0]),
    'b4': ([61,62,65,63,64,66,71,72,73,76,78,74,75,67,68,77,79,69,70,80],
           [0,.054,.137,.245,.355,.538,.569,.594,.618,.646,.681,.701,.743,.772,.806,.865,.905,.940,.960,.975,1.0]),
    'b5': ([81,82,83,84,85,86,87,88,89,90,91,92,93,94,95,96,97,98,99,100],
           [0,.032,.065,.125,.145,.179,.216,.255,.310,.343,.429,.474,.516,.541,.581,.619,.673,.738,.798,.889,1.0]),
    'b6': ([101,102,103,104,107,108,105,110,106,109,111,112,113,114,115,116,117,118,119],
           [0,.032,.042,.073,.112,.169,.200,.330,.424,.491,.593,.668,.720,.761,.780,.841,.868,.920,.952,1.0]),
}

RAIN = {90, 105, 110}
EMBER = {2, 41, 45, 49, 53, 54, 56, 106, 113, 115, 116, 117, 120}
CHAPTER = {21, 41, 61, 81}

# overlays per plate: list of (beat_fraction_start, kind, extra_style, text)
OVERLAYS = {
    2:   [(0.05, 'label', 'font-size:30px;', 'WHY DID IMMORTAL GIANTS SHRINK?')],
    9:   [(0.15, 'big', 'font-size:150px;', '153 AC')],
    10:  [(0.10, 'label', 'font-size:30px;', 'FIVE SUSPECTS ARE WAITING')],
    11:  [(0.885, 'label', 'font-size:34px;', 'SUSPECT ONE — THE CAGE')],
    12:  [(0.06, 'label', 'font-size:34px;', 'SUSPECT TWO — THE BLOOD')],
    13:  [(0.06, 'label', 'font-size:34px;', 'SUSPECT THREE — THE WAR')],
    14:  [(0.06, 'label', 'font-size:34px;', 'SUSPECT FOUR — THE KING')],
    15:  [(0.06, 'label', 'font-size:34px;', 'SUSPECT FIVE — THE MAESTERS')],
    21:  [(0.02, 'chapter', '', 'CHAPTER ONE — THE CAGE')],
    35:  [(0.30, 'big', 'font-size:120px;', 'BONSAI')],
    36:  [(0.10, 'label', 'font-size:32px;', 'SMALL. TWISTED. STILL A TREE.')],
    41:  [(0.05, 'chapter', '', 'CHAPTER TWO — THE WAR')],
    50:  [(0.0, 'counter', '', '')],          # special: animated 20 -> 4 counter, anchored to narration
    61:  [(0.02, 'chapter', '', 'CHAPTER THREE — THE BLOOD')],
    64:  [(0.20, 'big', 'font-size:110px;', 'THREE ROOTS')],
    81:  [(0.02, 'chapter', '', 'CHAPTER FOUR — THE TRIAL')],
    89:  [(0.0, 'tag', '', 'UNPROVEN')],       # stamp anchored to the word "Unproven."
    97:  [(0.0, 'tag', '', 'A THEORY — NOT A PROOF')],  # stamp anchored to "...theory."
    101: [(0.05, 'big', 'font-size:170px;', '153 AC')],
    111: [(0.0, 'timeline', '', '')],         # special: 153 -> 300 AC silence scrubber
}

def plate_src(n):
    b = (n - 1) // 10 + 1
    d = os.path.join(IMGROOT, 'batch%02d' % b)
    canon = 'MA-J201_IMG-%03d.jpg' % n
    if n == 25: return os.path.join(d, 'MA-J201_IMG-025_v2.jpg'), canon
    if n == 43: return os.path.join(d, 'MA-J201_IMG-043_v2.jpg'), canon
    if n == 62: return os.path.join(d, 'MA-J201_IMG-062_v2.jpg'), canon
    return os.path.join(d, canon), canon

SCENES = []  # (sid, plate, beat, beat_frac_start, beat_frac_end)
for bk in ['b0','b1','b2','b3','b4','b5','b6']:
    plates, bounds = BEAT_SCENES[bk]
    assert len(bounds) == len(plates) + 1, bk
    for i, p in enumerate(plates):
        SCENES.append(('S%03d' % p, p, bk, bounds[i], bounds[i + 1]))
SCENES.append(('S120', 120, 'b6', 1.0, 1.0))  # end card appended after narration

def _old_span(sc):
    sid, plate, bk, f0, f1 = sc
    if plate == 120:
        s = BSTART['b6'] + BDUR['b6']
        return s, s + END_PAD
    return BSTART[bk] + f0 * BDUR[bk], BSTART[bk] + f1 * BDUR[bk]

# v3: scene cuts snapped to the ALIGNED start of each scene's intended sentence
# (intended sentence = nearest estimated start to the v2 beat-fraction position).
SCENE_SPAN = {}
_chrono_old = sorted(SCENES, key=lambda sc: _old_span(sc)[0])
_prev_start = -1e9
for sc in _chrono_old:
    sid, plate, bk, f0, f1 = sc
    if plate == 120:
        SCENE_SPAN[sid] = [TOTAL_NARR, TOTAL_NARR + END_PAD]
        continue
    beat_end = BSTART[bk] + BDUR[bk]
    old_start = _old_span(sc)[0]
    cands = [i for i in range(len(SENT)) if SENT_BEAT[i] == bk]
    ai = min(cands, key=lambda i: abs(EST[i][0] - old_start))
    st = SENT[ai][0]
    if st < _prev_start + 0.7:
        print('scene clamp', sid, round(st, 2), '->', round(_prev_start + 0.7, 2)); st = _prev_start + 0.7
    if st > beat_end - 0.7:
        print('scene beat-end clamp', sid, round(st, 2), '->', round(beat_end - 0.7, 2)); st = beat_end - 0.7
    SCENE_SPAN[sid] = [st, None]
    _prev_start = st
for _i, sc in enumerate(_chrono_old):
    sid, plate, bk, f0, f1 = sc
    if plate == 120: continue
    nxt = _chrono_old[_i + 1] if _i + 1 < len(_chrono_old) else None
    SCENE_SPAN[sid][1] = SCENE_SPAN[nxt[0]][0] if (nxt and nxt[2] == bk) else BSTART[bk] + BDUR[bk]
for _sid in SCENE_SPAN: SCENE_SPAN[_sid] = tuple(SCENE_SPAN[_sid])

def scene_span(sc):
    return SCENE_SPAN[sc[0]]

CHRONO = sorted(SCENES, key=lambda sc: SCENE_SPAN[sc[0]][0])
CHRONO_IDX = {sc[0]: i for i, sc in enumerate(CHRONO)}

# ---------- camera moves (parameterised templates, no-repeat window) ----------
MOVE_TEMPLATES = [  # v3: ~40% bolder than v2
    ('scale:1.0',  'scale:1.22,xPercent:-3', 'power1.inOut'),
    ('scale:1.02', 'scale:1.26,xPercent:2.5,yPercent:-1.5', 'sine.inOut'),
    ('scale:1.24', 'scale:1.02,xPercent:1.5', 'power1.inOut'),
    ('scale:1.28', 'scale:1.05,xPercent:-2.5,yPercent:1.5', 'sine.inOut'),
    ('scale:1.20,xPercent:-5.5', 'scale:1.20,xPercent:5.5', 'power1.inOut'),
    ('scale:1.20,xPercent:5.5', 'scale:1.20,xPercent:-5.5', 'power1.inOut'),
    ('scale:1.18,xPercent:-4,yPercent:-1.5', 'scale:1.18,xPercent:4,yPercent:1.5', 'sine.inOut'),
    ('scale:1.18,xPercent:4,yPercent:1.5', 'scale:1.18,xPercent:-4,yPercent:-1.5', 'sine.inOut'),
    ('scale:1.08,xPercent:-2.5,yPercent:-2.5', 'scale:1.22,xPercent:2.5,yPercent:1.5', 'power2.inOut'),
    ('scale:1.22,xPercent:2.5,yPercent:1.5', 'scale:1.08,xPercent:-2.5,yPercent:-1.5', 'power2.inOut'),
    ('scale:1.18,yPercent:-3', 'scale:1.18,yPercent:2.5', 'sine.inOut'),
    ('scale:1.24,xPercent:1.5', 'scale:1.06,xPercent:0', 'power2.out'),
]

def assign_pool(pool, n, window, seed, forced=None):
    """Seeded sequence over pool: reshuffle cycles, never repeat within `window` picks."""
    rng = random.Random(seed)
    seq, recent = [], []
    forced = forced or {}
    bag = list(pool)
    for i in range(n):
        if i in forced:
            pick = forced[i]; seq.append(pick); recent.append(pick); continue
        rng.shuffle(bag)
        pick = None
        for cand in bag:
            if cand not in recent[-window:]:
                pick = cand; break
        if pick is None: pick = bag[0]
        bag.remove(pick); bag.append(pick)
        seq.append(pick); recent.append(pick)
    return seq

MOVE_BY_SID = {}
_chrono_moves = assign_pool(MOVE_TEMPLATES, len(CHRONO), 5, SEED + 11)
for sc, mv in zip(CHRONO, _chrono_moves):
    MOVE_BY_SID[sc[0]] = mv

# ---------- transitions (18 parameterised variants; chapters forced to dip) ----------
def T(name, in_from, in_to, in_dur, in_ease, out_to, out_dur, sfx):
    return dict(name=name, in_from=in_from, in_to=in_to, in_dur=in_dur, in_ease=in_ease,
                out_to=out_to, out_dur=out_dur, sfx=sfx)

TRANS_POOL = [
    T('push',       'scale:1.30,filter:"blur(12px)"', 'scale:1,filter:"blur(0px)"', .55, 'power3.out', 'scale:1.07,filter:"blur(5px)"', .40, 'whoosh_soft'),
    T('pull',       'scale:.90,filter:"blur(9px)"',   'scale:1,filter:"blur(0px)"', .55, 'power3.out', 'scale:.98,filter:"blur(3px)"', .35, 'whoosh_soft'),
    T('whipR',      'x:-185,filter:"blur(18px)"',     'x:0,filter:"blur(0px)"', .45, 'power3.out', 'x:120,filter:"blur(13px)"', .35, 'whoosh'),
    T('whipL',      'x:185,filter:"blur(18px)"',      'x:0,filter:"blur(0px)"', .45, 'power3.out', 'x:-120,filter:"blur(13px)"', .35, 'whoosh'),
    T('rise',       'y:90,filter:"blur(7px)"',        'y:0,filter:"blur(0px)"', .50, 'power3.out', 'y:-45,filter:"blur(5px)"', .40, 'whoosh_soft'),
    T('sink',       'y:-90,filter:"blur(7px)"',       'y:0,filter:"blur(0px)"', .50, 'power3.out', 'y:45,filter:"blur(5px)"', .40, 'whoosh_soft'),
    T('dip',        'veil', '', .35, 'power1.out', 'veil', .35, 'dip'),
    T('blurIn',     'scale:1.06,filter:"blur(20px)"', 'scale:1,filter:"blur(0px)"', .70, 'power2.out', 'filter:"blur(9px)"', .45, 'whoosh_soft'),
    T('cut',        '', '', 0, '', '', 0, 'none'),
    T('fadeIn',     'veil', '', .55, 'power1.out', '', 0, 'none'),
    T('fadeOut',    '', '', 0, '', 'veil', .45, 'none'),
    T('zoomPunch',  'scale:1.42,filter:"blur(7px)"',  'scale:1,filter:"blur(0px)"', .45, 'power4.out', 'scale:1.05,filter:"blur(4px)"', .35, 'whoosh'),
    T('pushSlow',   'scale:1.20,filter:"blur(8px)"',  'scale:1,filter:"blur(0px)"', .80, 'sine.out', 'scale:1.05,filter:"blur(4px)"', .55, 'whoosh_soft'),
    T('whipRfast',  'x:-190,filter:"blur(20px)"',     'x:0,filter:"blur(0px)"', .32, 'power4.out', 'x:135,filter:"blur(15px)"', .28, 'whoosh'),
    T('whipLfast',  'x:190,filter:"blur(20px)"',      'x:0,filter:"blur(0px)"', .32, 'power4.out', 'x:-135,filter:"blur(15px)"', .28, 'whoosh'),
    T('riseLong',   'y:110,filter:"blur(8px)"',       'y:0,filter:"blur(0px)"', .75, 'power2.out', 'y:-55,filter:"blur(6px)"', .50, 'whoosh_soft'),
    T('blurSlow',   'scale:1.04,filter:"blur(24px)"', 'scale:1,filter:"blur(0px)"', .95, 'sine.out', 'filter:"blur(11px)"', .60, 'whoosh_soft'),
    T('sinkLong',   'y:-110,filter:"blur(8px)"',      'y:0,filter:"blur(0px)"', .75, 'power2.out', 'y:55,filter:"blur(6px)"', .50, 'whoosh_soft'),
]
DIP = [t for t in TRANS_POOL if t['name'] == 'dip'][0]
FADE_LONG = T('fadeLong', 'veil', '', .90, 'power1.out', '', 0, 'none')

_forced = {0: FADE_LONG}
for _sc in CHRONO:
    if _sc[1] in CHAPTER:
        _forced[CHRONO_IDX[_sc[0]]] = DIP
_chrono_trans = assign_pool(TRANS_POOL, len(CHRONO), 6, SEED + 23, forced=_forced)
TRANS_BY_SID = {sc[0]: _chrono_trans[i] for i, sc in enumerate(CHRONO)}

# ---------- narration anchors ----------
def _anchor_word(sc, needle, word):
    """(sentence_idx, token_idx) of first token containing `word`
    in the first in-scene sentence containing `needle` (aligned times)."""
    gs, ge = scene_span(sc)
    for i, (ss, se, txt) in enumerate(SENT):
        if se <= gs + 0.05 or ss >= ge - 0.05: continue
        if needle in txt:
            for j, (tok, ws, we) in enumerate(AWORDS[i]):
                if word in tok: return i, j
            return i, -1
    return None, None

def sent_anchor_local(sc, needle, word=None):
    """Local (in-scene) time where `needle` is spoken; word=start of that aligned token."""
    gs, ge = scene_span(sc)
    i, j = _anchor_word(sc, needle, word or needle)
    if i is None: return (ge - gs) * 0.3
    t = AWORDS[i][j][1] if j >= 0 else SENT[i][0]
    return max(0.05, min(ge - gs - 0.35, t - gs))

def sent_anchor_end_local(sc, needle, word):
    """Local time at END of the aligned token."""
    gs, ge = scene_span(sc)
    i, j = _anchor_word(sc, needle, word)
    if i is None or j < 0: return (ge - gs) * 0.4
    return max(0.1, min(ge - gs - 0.2, AWORDS[i][j][2] - gs))

ANCHORS = {'scenes_chrono': [], 'stamps': {}, 'counter': None, 'timeline': None}
for _sc in CHRONO:
    _gs, _ge = scene_span(_sc)
    ANCHORS['scenes_chrono'].append({'sid': _sc[0], 'plate': _sc[1], 'start': round(_gs, 3), 'end': round(_ge, 3),
                                    'entry': TRANS_BY_SID[_sc[0]]['name'], 'sfx': TRANS_BY_SID[_sc[0]]['sfx']})
ANCHORS['chapters'] = [round(scene_span(sc)[0], 3) for sc in CHRONO if sc[1] in CHAPTER]

def stamp_anchor(plate, needle, word):
    sc = [s for s in SCENES if s[1] == plate][0]
    gs, _ = scene_span(sc)
    return round(gs + sent_anchor_local(sc, needle, word), 3)

ANCHORS['stamps']['89'] = stamp_anchor(89, 'Unproven', 'Unproven')
ANCHORS['stamps']['97'] = stamp_anchor(97, 'remains a theory', 'theory')

_sc50 = [s for s in SCENES if s[1] == 50][0]
_gs50, _ge50 = scene_span(_sc50)
_cnt_local = sent_anchor_local(_sc50, 'Twenty.', 'Twenty')
_cnt_end_local = sent_anchor_end_local(_sc50, 'Then four.', 'four')
ANCHORS['counter'] = {'start': round(_gs50 + _cnt_local, 3), 'landed': round(_gs50 + _cnt_end_local, 3),
                      'step': round((_cnt_end_local - _cnt_local) / 16.0, 4),
                      'fade_out': round(_gs50 + min(_ge50 - _gs50 - 0.6, _cnt_local + 5.2), 3)}

_sc111 = [s for s in SCENES if s[1] == 111][0]
_gs111, _ge111 = scene_span(_sc111)
_t0l = sent_anchor_local(_sc111, 'For almost 150 years')
_t1l = min(_ge111 - _gs111 - 0.5, _t0l + 4.7)
ANCHORS['timeline'] = {'t0': round(_gs111 + _t0l, 3), 't1': round(_gs111 + _t1l, 3)}

# ---------- captions: kinetic word-by-word ----------
def captions_in(sid, gs, ge):
    """Karaoke reveal: each word lights up (opacity .16 -> 1, gold, pulse) at its
    ALIGNED spoken start; spoken words stay lit ivory. Digits get a bigger pulse."""
    html, lines, n = [], [], 0
    for i, (ss, se, txt) in enumerate(SENT):
        if se <= gs + 0.05 or ss >= ge - 0.05: continue
        ls = max(ss, gs) - gs; le = min(se, ge) - gs
        if le - ls < 0.4: continue
        n += 1
        cid = "%s-cap%d" % (sid, n)
        words = AWORDS[i]
        spans = ['<span id="%s-w%d" class="w">%s</span>' % (cid, j, tok) for j, (tok, ws, we) in enumerate(words)]
        html.append('<div id="%s" class="cap clip" data-start="%s" data-duration="%s">%s</div>' % (cid, f2(ls), f2(le - ls), ' '.join(spans)))
        lines.append('tl.fromTo("#%s",{opacity:0,y:10},{opacity:1,y:0,duration:0.18,ease:"power2.out"},%s);' % (cid, f2(ls)))
        lines.append('tl.to("#%s",{opacity:0,duration:0.18,ease:"power2.in"},%s);' % (cid, f2(max(ls + 0.3, le - 0.22))))
        for j, (tok, ws, we) in enumerate(words):
            wt = ws - gs
            if wt < -0.05 or wt > ge - gs: continue
            wt = max(0.0, wt)
            sc = 1.18 if any(c.isdigit() for c in tok) else 1.08
            lines.append('tl.to("#%s-w%d",{opacity:1,color:"#FFCE7A",scale:%s,duration:0.08,ease:"power1.out"},%s);' % (cid, j, sc, f2(wt)))
            if j > 0:
                lines.append('tl.to("#%s-w%d",{color:"#F5F1E8",scale:1,duration:0.08,ease:"power1.out"},%s);' % (cid, j - 1, f2(wt)))
    return NL.join(html), lines

COMMON_CSS = """
#root{position:absolute;inset:0;overflow:hidden;background:#0B0D12;font-family:Georgia,'Times New Roman',serif;}
.imgwrap{position:absolute;inset:0;overflow:hidden;transform-origin:center;}
.imgwrap img{position:absolute;left:50%;top:50%;width:118%;height:118%;object-fit:cover;}
.grade{position:absolute;inset:0;background:linear-gradient(180deg,rgba(5,6,8,.18) 0%,rgba(5,6,8,0) 35%,rgba(5,6,8,.55) 100%);}
.vig{position:absolute;inset:0;background:radial-gradient(ellipse at center,transparent 52%,rgba(3,4,6,.55) 100%);}
.sweep{position:absolute;top:-25%;bottom:-25%;left:-30%;width:45%;background:linear-gradient(100deg,transparent,rgba(255,238,200,.07),transparent);}
.rain{position:absolute;left:-60%;top:-60%;width:220%;height:220%;background:repeating-linear-gradient(103deg,transparent 0 44px,rgba(220,230,240,.05) 44px 46px);}
.dust{position:absolute;left:-60%;top:-60%;width:220%;height:220%;background-image:radial-gradient(rgba(255,230,180,.16) 1.6px,transparent 2.4px);background-size:90px 90px;}
.ember{position:absolute;left:-60%;top:-60%;width:220%;height:220%;background-image:radial-gradient(rgba(255,160,60,.22) 1.8px,transparent 2.8px);background-size:70px 70px;}
.veil{position:absolute;inset:0;background:#04050A;opacity:0;}
.glow{position:absolute;inset:0;background:radial-gradient(ellipse at 32% 16%,rgba(255,196,120,.13),transparent 55%);opacity:.6;}
.grain{position:absolute;inset:-40px;opacity:.05;mix-blend-mode:overlay;background-image:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='300' height='300'%3E%3Cfilter id='n'%3E%3CfeTurbulence type='fractalNoise' baseFrequency='0.9' numOctaves='2'/%3E%3C/filter%3E%3Crect width='300' height='300' filter='url(%23n)' opacity='0.55'/%3E%3C/svg%3E");}
.pdot{position:absolute;border-radius:50%;opacity:0;}
.cap{position:absolute;left:50%;bottom:40px;width:1320px;margin-left:-660px;text-align:center;font-family:Arial,Helvetica,sans-serif;font-size:35px;line-height:1.32;color:#F5F1E8;background:rgba(4,5,8,.62);border-radius:8px;padding:12px 22px;}
.cap .w{display:inline-block;opacity:.16;}
.label{position:absolute;font-family:Arial,Helvetica,sans-serif;color:#F2D28A;letter-spacing:.24em;opacity:0;}
.title{position:absolute;left:0;right:0;text-align:center;color:#F2D28A;opacity:0;}
.chapter{position:absolute;left:0;right:0;top:120px;text-align:center;font-family:Arial,Helvetica,sans-serif;font-size:44px;letter-spacing:.30em;color:#F2D28A;opacity:0;text-shadow:0 2px 18px rgba(0,0,0,.7);}
.chap-rule{position:absolute;left:50%;top:196px;width:640px;height:3px;margin-left:-320px;background:#C59A45;opacity:0;transform-origin:center;}
.tag{position:absolute;left:50%;top:170px;margin-left:-230px;width:460px;text-align:center;font-family:Arial,Helvetica,sans-serif;font-size:38px;font-weight:bold;letter-spacing:.22em;color:#0B0D12;background:#C59A45;border-radius:8px;padding:16px 10px;opacity:0;transform-origin:center;}
.ring{position:absolute;left:50%;top:158px;margin-left:-290px;width:580px;height:104px;border:3px solid #C59A45;border-radius:14px;opacity:0;}
.ltr{display:inline-block;opacity:0;}
.cntnum{position:absolute;left:0;right:0;top:330px;text-align:center;font-family:Georgia,serif;font-size:230px;color:#F2D28A;opacity:0;text-shadow:0 4px 30px rgba(0,0,0,.85);}
.cntlab{position:absolute;left:0;right:0;top:300px;text-align:center;font-family:Arial,Helvetica,sans-serif;font-size:30px;letter-spacing:.3em;color:#F5F1E8;opacity:0;}
.cntsub{position:absolute;left:0;right:0;top:610px;text-align:center;font-family:Arial,Helvetica,sans-serif;font-size:28px;letter-spacing:.26em;color:#C59A45;opacity:0;}
.tl-box{position:absolute;left:50%;top:748px;width:1200px;margin-left:-600px;height:130px;opacity:0;}
.tl-year{position:absolute;left:0;right:0;top:0;text-align:center;font-family:Georgia,serif;font-size:46px;color:#F2D28A;text-shadow:0 2px 14px rgba(0,0,0,.8);}
.tl-track{position:absolute;left:0;right:0;top:66px;height:4px;background:rgba(242,210,138,.4);}
.tl-mark{position:absolute;left:0;top:59px;width:18px;height:18px;margin-left:-9px;border-radius:50%;background:#F2D28A;box-shadow:0 0 14px rgba(242,210,138,.9);}
.tl-tick{position:absolute;top:58px;width:2px;height:20px;background:rgba(242,210,138,.7);}
.tl-tlab{position:absolute;top:84px;font-family:Arial,Helvetica,sans-serif;font-size:20px;color:#F5F1E8;transform:translateX(-50%);}
.tl-end{position:absolute;left:0;right:0;top:104px;text-align:center;font-family:Arial,Helvetica,sans-serif;font-size:26px;letter-spacing:.26em;color:#F2D28A;opacity:0;}
"""

def srt_time(x):
    h = int(x // 3600); m = int((x % 3600) // 60); s = int(x % 60); ms = int(round((x - int(x)) * 1000))
    return "%02d:%02d:%02d,%03d" % (h, m, s, ms)

def f2(x): return "%.2f" % x

def letters_html(text, sid, prefix, cls):
    out, i = [], 0
    for ch in text:
        if ch == ' ':
            out.append('<span class="%s ltr">&nbsp;</span>' % cls)
        else:
            out.append('<span id="%s-%s%d" class="%s ltr">%s</span>' % (sid, prefix, i, cls, ch)); i += 1
    return ''.join(out), i

def overlays_for(sc, dur):
    sid, plate = sc[0], sc[1]
    gs, ge = scene_span(sc)
    html, lines = [], []
    for (frac, kind, extra, text) in OVERLAYS.get(plate, []):
        oid = "%s-ov" % sid
        if kind == 'counter':
            st = _cnt_local
            step = (_cnt_end_local - _cnt_local) / 16.0
            odur = max(0.8, dur - st - (dur - (min(dur - 0.6, _cnt_local + 5.2))))
            fade_t = min(dur - 0.6, _cnt_local + 5.2)
            html.append('<div id="%s-cnt" class="clip" data-start="%s" data-duration="%s">' % (sid, f2(st), f2(dur - st)))
            html.append('<div id="%s-cntlab" class="cntlab" style="top:290px;">THE DANCE OF THE DRAGONS</div>' % sid)
            for nn in range(20, 3, -1):
                html.append('<div id="%s-n%d" class="cntnum">%d</div>' % (sid, nn, nn))
            html.append('<div id="%s-cntsub1" class="cntsub">AT THE DANCE&#8217;S START</div>' % sid)
            html.append('<div id="%s-cntsub2" class="cntsub">SURVIVORS BY 131 AC</div>' % sid)
            html.append('</div>')
            lines.append('tl.to("#%s-cntlab",{opacity:1,duration:0.3,ease:"power2.out"},%s);' % (sid, f2(st)))
            lines.append('tl.fromTo("#%s-n20",{opacity:0,scale:1.35},{opacity:1,scale:1,duration:0.12,ease:"power3.out"},%s);' % (sid, f2(st)))
            lines.append('tl.to("#%s-cntsub1",{opacity:1,duration:0.3,ease:"power2.out"},%s);' % (sid, f2(st)))
            for k in range(1, 17):
                tt = st + k * step
                lines.append('tl.to("#%s-n%d",{opacity:0,duration:0.05,ease:"power1.in"},%s);' % (sid, 20 - k + 1, f2(tt)))
                lines.append('tl.fromTo("#%s-n%d",{opacity:0,scale:1.3},{opacity:1,scale:1,duration:0.09,ease:"power3.out"},%s);' % (sid, 20 - k, f2(tt)))
            lines.append('tl.to("#%s-cntsub1",{opacity:0,duration:0.15,ease:"power1.in"},%s);' % (sid, f2(_cnt_end_local)))
            lines.append('tl.fromTo("#%s-cntsub2",{opacity:0,y:8},{opacity:1,y:0,duration:0.3,ease:"power2.out"},%s);' % (sid, f2(_cnt_end_local + 0.05)))
            lines.append('tl.to("#%s-cnt",{opacity:0,duration:0.5,ease:"power2.in"},%s);' % (sid, f2(fade_t)))
            continue
        if kind == 'timeline':
            t0, t1 = _t0l, _t1l
            st = 0.4
            html.append('<div id="%s-tl" class="tl-box clip" data-start="%s" data-duration="%s">' % (sid, f2(st), f2(dur - st)))
            html.append('<div id="%s-tlyear" class="tl-year">153 AC</div>' % sid)
            html.append('<div class="tl-track"></div>')
            for yr in (153, 200, 250, 300):
                pct = (yr - 153) / 147.0 * 100.0
                html.append('<div class="tl-tick" style="left:%.1f%%;"></div>' % pct)
                html.append('<div class="tl-tlab" style="left:%.1f%%;">%d</div>' % (pct, yr))
            html.append('<div id="%s-tlmark" class="tl-mark"></div>' % sid)
            html.append('<div id="%s-tlend" class="tl-end">&#8776;150 YEARS WITHOUT A DRAGON</div>' % sid)
            html.append('</div>')
            lines.append('tl.fromTo("#%s-tl",{opacity:0,y:14},{opacity:1,y:0,duration:0.5,ease:"power2.out"},%s);' % (sid, f2(st)))
            lines.append('tl.fromTo("#%s-tlmark",{x:0},{x:1200,duration:%s,ease:"power1.inOut"},%s);' % (sid, f2(t1 - t0), f2(t0)))
            yrs = list(range(153, 301, 10)) + [300]
            yrs = sorted(set(yrs))
            for yr in yrs:
                tt = t0 + (yr - 153) / 147.0 * (t1 - t0)
                lines.append('tl.set("#%s-tlyear",{textContent:"%d AC"},%s);' % (sid, yr, f2(tt)))
            lines.append('tl.fromTo("#%s-tlend",{opacity:0,y:8},{opacity:1,y:0,duration:0.4,ease:"power2.out"},%s);' % (sid, f2(t1 + 0.15)))
            continue
        start = dur * frac
        if kind == 'tag':
            if plate == 89: start = sent_anchor_local(sc, 'Unproven', 'Unproven')
            elif plate == 97: start = sent_anchor_local(sc, 'remains a theory', 'theory')
            odur = max(0.6, dur - start - 0.25)
            html.append('<div id="%s-ring" class="ring clip" data-start="%s" data-duration="%s"></div>' % (oid, f2(start), f2(odur)))
            html.append('<div id="%s" class="tag clip" data-start="%s" data-duration="%s">%s</div>' % (oid, f2(start), f2(odur), text))
            lines.append('tl.fromTo("#%s",{opacity:0,scale:2.3,rotation:-9},{opacity:1,scale:1,rotation:-3,duration:0.26,ease:"power4.in"},%s);' % (oid, f2(start)))
            lines.append('tl.to("#%s",{scaleY:0.9,duration:0.07,ease:"power2.out"},%s);' % (oid, f2(start + 0.26)))
            lines.append('tl.to("#%s",{scaleY:1,duration:0.35,ease:"elastic.out(1,0.45)"},%s);' % (oid, f2(start + 0.33)))
            lines.append('tl.fromTo("#%s-ring",{opacity:0.9,scale:0.82},{opacity:0,scale:1.45,duration:0.5,ease:"power2.out"},%s);' % (oid, f2(start + 0.24)))
            lines.append('tl.to("#%s",{opacity:0,duration:0.4,ease:"power2.in"},%s);' % (oid, f2(start + max(0.5, odur - 0.45))))
            continue
        if kind in ('label', 'big'):
            # v3: land the overlay on the sentence that speaks its key word (aligned)
            _key = None
            for _tok in re.findall(r'[A-Za-z]{4,}', text):
                _key = _tok.lower(); break
            if _key:
                for _ss2, _se2, _txt2 in SENT:
                    if _se2 <= gs + 0.05 or _ss2 >= ge - 0.05: continue
                    if _key in _txt2.lower():
                        start = max(0.05, _ss2 - gs); break
        odur = max(0.6, min(dur * (0.97 - frac), dur - start - 0.08))
        if kind == 'label':
            html.append('<div id="%s" class="label clip" data-start="%s" data-duration="%s" style="left:0;right:0;top:150px;text-align:center;%s">%s</div>' % (oid, f2(start), f2(odur), extra, text))
            lines.append('tl.fromTo("#%s",{opacity:0,clipPath:"inset(0 100%% 0 0)"},{opacity:1,clipPath:"inset(0 0%% 0 0)",duration:0.6,ease:"power3.inOut"},%s);' % (oid, f2(start)))
            lines.append('tl.to("#%s",{opacity:0,duration:0.45,ease:"power2.in"},%s);' % (oid, f2(start + max(0.4, odur - 0.5))))
        elif kind == 'big':
            html.append('<div id="%s" class="title clip" data-start="%s" data-duration="%s" style="top:400px;%s">%s</div>' % (oid, f2(start), f2(odur), extra, text))
            lines.append('tl.fromTo("#%s",{opacity:0,scale:1.65,filter:"blur(6px)"},{opacity:1,scale:1,filter:"blur(0px)",duration:0.34,ease:"power4.in"},%s);' % (oid, f2(start)))
            lines.append('tl.to("#%s",{scale:1.02,duration:0.22,ease:"power1.out"},%s);' % (oid, f2(start + 0.34)))
            lines.append('tl.to("#%s",{scale:1,duration:0.25,ease:"power1.out"},%s);' % (oid, f2(start + 0.56)))
            lines.append('tl.to("#%s",{opacity:0,duration:0.45,ease:"power2.in"},%s);' % (oid, f2(start + max(0.5, odur - 0.5))))
        elif kind == 'chapter':
            lhtml, ln = letters_html(text, sid, 'ch', 'ltr')
            html.append('<div id="%s" class="chapter clip" data-start="%s" data-duration="%s">%s</div>' % (oid, f2(start), f2(odur), lhtml))
            html.append('<div id="%s-rule" class="chap-rule clip" data-start="%s" data-duration="%s"></div>' % (oid, f2(start), f2(odur)))
            lines.append('tl.set("#%s",{opacity:1},%s);' % (oid, f2(start)))
            for i in range(ln):
                lines.append('tl.fromTo("#%s-ch%d",{opacity:0,y:18},{opacity:1,y:0,duration:0.4,ease:"power3.out"},%s);' % (sid, i, f2(start + 0.08 + i * 0.035)))
            lines.append('tl.fromTo("#%s-rule",{opacity:0,scaleX:0},{opacity:1,scaleX:1,duration:0.65,ease:"power3.inOut"},%s);' % (oid, f2(start + 0.2)))
            lines.append('tl.to("#%s",{opacity:0,duration:0.5,ease:"power2.in"},%s);' % (oid, f2(start + max(0.6, odur - 0.55))))
            lines.append('tl.to("#%s-rule",{opacity:0,duration:0.5,ease:"power2.in"},%s);' % (oid, f2(start + max(0.6, odur - 0.55))))
    return NL.join(html), lines

def particles_html(sid, plate, dur, atmo_kind):
    rng = random.Random(SEED + plate * 7919)
    col = {'ember': 'rgba(255,170,80,.85)', 'rain': 'rgba(200,215,230,.7)', 'dust': 'rgba(255,230,180,.55)'}[atmo_kind]
    html, lines = [], []
    for j in range(10):
        pid = '%s-p%d' % (sid, j)
        left = rng.uniform(4, 94); top = rng.uniform(8, 88)
        size = rng.choice([2, 3, 3, 4])
        dy = -rng.uniform(40, 120); dx = rng.uniform(-55, 55)
        dfrac = rng.uniform(0.75, 1.05)
        html.append('<div id="%s" class="pdot clip" data-start="0" data-duration="%s" style="left:%.1f%%;top:%.1f%%;width:%dpx;height:%dpx;background:%s;"></div>' % (pid, f2(dur), left, top, size, size, col))
        lines.append('tl.fromTo("#%s",{x:0,y:0,opacity:0},{x:%.0f,y:%.0f,opacity:0.9,duration:%s,ease:"sine.inOut"},0);' % (pid, dx, dy, f2(min(dur, dur * dfrac))))
        t1 = dur * rng.uniform(0.35, 0.55); t2 = dur * rng.uniform(0.7, 0.9)
        lines.append('tl.to("#%s",{opacity:0.35,duration:0.3,ease:"sine.inOut"},%s);' % (pid, f2(t1)))
        lines.append('tl.to("#%s",{opacity:0.85,duration:0.3,ease:"sine.inOut"},%s);' % (pid, f2(t2)))
    return NL.join(html), lines

def plate_scene(sc):
    sid, plate, bk, f0, f1 = sc
    gs, ge = scene_span(sc); dur = ge - gs
    _, asset = plate_src(plate)
    a, b, ease = MOVE_BY_SID[sid]
    entry = TRANS_BY_SID[sid]
    idx = CHRONO_IDX[sid]
    exit_spec = _chrono_trans[idx + 1] if idx + 1 < len(_chrono_trans) else None
    cap_html, cap_lines = captions_in(sid, gs, ge)
    ov_html, ov_lines = overlays_for(sc, dur)
    if plate in RAIN: atmo_kind = 'rain'
    elif plate in EMBER: atmo_kind = 'ember'
    else: atmo_kind = 'dust'
    if atmo_kind == 'rain':
        atmo_tween = 'tl.fromTo("#%s-atmo",{y:-70},{y:70,duration:%s,ease:"none"},0);' % (sid, f2(dur))
    elif atmo_kind == 'ember':
        atmo_tween = 'tl.fromTo("#%s-atmo",{y:50},{y:-90,duration:%s,ease:"none"},0);' % (sid, f2(dur))
    else:
        atmo_tween = 'tl.fromTo("#%s-atmo",{x:-60,y:-30},{x:60,y:30,duration:%s,ease:"none"},0);' % (sid, f2(dur))
    prng = random.Random(SEED + plate * 104729)
    part_html, part_lines = particles_html(sid, plate, dur, atmo_kind)
    grain_lines = []
    gt = dur * 0.22; gv = 0.085
    while gt < dur - 0.3:
        grain_lines.append('tl.to("#%s-grain",{opacity:%.3f,duration:0.12,ease:"sine.inOut"},%s);' % (sid, gv, f2(gt)))
        gv = 0.04 if gv > 0.06 else 0.08
        gt += dur * prng.uniform(0.16, 0.3)
    glow_lines = []
    gt = dur * 0.3
    while gt < dur - 0.4:
        glow_lines.append('tl.to("#%s-glow",{opacity:%.2f,duration:0.5,ease:"sine.inOut"},%s);' % (sid, prng.uniform(0.35, 0.95), f2(gt)))
        gt += dur * prng.uniform(0.25, 0.45)
    title_html, title_lines = '', []
    if plate == 1:
        lhtml, ln = letters_html('THE DEATH OF DRAGONS', sid, 'tl', 'ltr')
        title_html = ('<div id="%s-ttl" class="title clip" data-start="0.08" data-duration="%s" style="top:310px;font-size:104px;letter-spacing:.08em;">%s</div>' % (sid, f2(dur - 0.08), lhtml)
          + '<div id="%s-rule" class="clip" data-start="0.5" data-duration="%s" style="position:absolute;left:50%%;top:452px;width:560px;height:5px;margin-left:-280px;background:#C59A45;opacity:0;transform-origin:center;"></div>' % (sid, f2(dur - 0.5)))
        title_lines = ['tl.set("#%s-ttl",{opacity:1},0.08);' % sid]
        for i in range(ln):
            title_lines.append('tl.fromTo("#%s-tl%d",{opacity:0,scale:1.3,filter:"blur(5px)"},{opacity:1,scale:1,filter:"blur(0px)",duration:0.3,ease:"power4.out"},%s);' % (sid, i, f2(0.08 + i * 0.028)))
        title_lines.append('tl.fromTo("#%s-rule",{opacity:0,scaleX:0},{opacity:1,scaleX:1,duration:0.4,ease:"power3.inOut"},0.5);' % sid)
        title_lines.append('tl.to("#%s-ttl",{opacity:0,duration:0.3,ease:"power2.in"},%s);' % (sid, f2(max(0.6, dur - 0.32))))
        title_lines.append('tl.to("#%s-rule",{opacity:0,duration:0.3,ease:"power2.in"},%s);' % (sid, f2(max(0.6, dur - 0.32))))
    if plate == 120:
        es = 0.3
        lhtml, ln = letters_html('MYTHIC ARCHIVES', sid, 'en', 'ltr')
        title_html = ('<div id="%s-end1" class="title clip" data-start="%s" data-duration="%s" style="top:300px;font-size:84px;letter-spacing:.16em;">%s</div>' % (sid, f2(es), f2(dur - es), lhtml)
          + '<div id="%s-end2" class="label clip" data-start="%s" data-duration="%s" style="left:0;right:0;top:440px;text-align:center;font-size:26px;color:#F5F1E8;">NEXT — THE EGGS THAT HATCHED: DAENERYS AND THE RETURN OF MAGIC</div>' % (sid, f2(es + 0.9), f2(dur - es - 0.9))
          + '<div id="%s-end3" class="label clip" data-start="%s" data-duration="%s" style="left:0;right:0;top:510px;text-align:center;font-size:24px;color:#C59A45;">SUBSCRIBE FOR THE NEXT DOCUMENTARY</div>' % (sid, f2(es + 1.4), f2(dur - es - 1.4)))
        title_lines = ['tl.set("#%s-end1",{opacity:1},%s);' % (sid, f2(es))]
        for i in range(ln):
            title_lines.append('tl.fromTo("#%s-en%d",{opacity:0,y:16},{opacity:1,y:0,duration:0.45,ease:"power3.out"},%s);' % (sid, i, f2(es + i * 0.04)))
        title_lines.append('tl.fromTo("#%s-end2",{opacity:0,clipPath:"inset(0 100%% 0 0)"},{opacity:1,clipPath:"inset(0 0%% 0 0)",duration:0.7,ease:"power3.inOut"},%s);' % (sid, f2(es + 0.9)))
        title_lines.append('tl.fromTo("#%s-end3",{opacity:0,clipPath:"inset(0 100%% 0 0)"},{opacity:1,clipPath:"inset(0 0%% 0 0)",duration:0.7,ease:"power3.inOut"},%s);' % (sid, f2(es + 1.4)))
    template = """<template>
<style>{CSS}</style>
<div id="root" data-composition-id="{SID}" data-width="1920" data-height="1080">
  <div id="{SID}-wrap" class="imgwrap clip" data-start="0" data-duration="{DUR}"><img id="{SID}-img" src="assets/img/{ASSET}" style="margin-left:-59%;margin-top:-33%;"></div>
  <div id="{SID}-atmo" class="{ATMO}" clip data-start="0" data-duration="{DUR}"></div>
  <div class="grade clip" data-start="0" data-duration="{DUR}"></div>
  <div id="{SID}-glow" class="glow clip" data-start="0" data-duration="{DUR}"></div>
  <div id="{SID}-sweep" class="sweep clip" data-start="0" data-duration="{DUR}"></div>
  <div class="vig clip" data-start="0" data-duration="{DUR}"></div>
  {PARTS}
  <div id="{SID}-grain" class="grain clip" data-start="0" data-duration="{DUR}"></div>
  <div id="{SID}-veil" class="veil clip" data-start="0" data-duration="{DUR}"></div>
  {TITLE}
  {OV}
  {CAPS}
</div>
<script>/*GEN*/</script>
</template>"""
    html = (template.replace('{CSS}', COMMON_CSS).replace('{SID}', sid).replace('{DUR}', f2(dur))
            .replace('{ASSET}', asset).replace('{ATMO}', atmo_kind)
            .replace('{PARTS}', part_html).replace('{TITLE}', title_html).replace('{OV}', ov_html).replace('{CAPS}', cap_html))
    tween = 'tl.fromTo("#%s-img",{%s},{%s,duration:%s,ease:"%s"},0);' % (sid, a, b, f2(dur), ease)
    script_lines = [tween,
      'tl.fromTo("#%s-atmo",{opacity:0.0},{opacity:1,duration:0.8,ease:"power1.out"},0);' % sid,
      atmo_tween,
      'tl.fromTo("#%s-sweep",{x:-500},{x:1900,duration:%s,ease:"power1.inOut"},%s);' % (sid, f2(dur * 0.85), f2(dur * 0.08)),
    ]
    # entry transition (on wrap / veil)
    if entry['in_from'] == 'veil':
        script_lines.append('tl.fromTo("#%s-veil",{opacity:1},{opacity:0,duration:%s,ease:"%s"},0);' % (sid, f2(entry['in_dur']), entry['in_ease']))
    elif entry['in_from']:
        script_lines.append('tl.fromTo("#%s-wrap",{%s},{%s,duration:%s,ease:"%s"},0);' % (sid, entry['in_from'], entry['in_to'], f2(entry['in_dur']), entry['in_ease']))
    # exit transition (driven by NEXT scene's entry spec)
    if exit_spec is not None and exit_spec['out_to']:
        if exit_spec['out_to'] == 'veil':
            script_lines.append('tl.to("#%s-veil",{opacity:1,duration:%s,ease:"power1.in"},%s);' % (sid, f2(exit_spec['out_dur']), f2(max(0.0, dur - exit_spec['out_dur']))))
        else:
            script_lines.append('tl.to("#%s-wrap",{%s,duration:%s,ease:"power2.in"},%s);' % (sid, exit_spec['out_to'], f2(exit_spec['out_dur']), f2(max(0.0, dur - exit_spec['out_dur']))))
    script_lines += title_lines + ov_lines + cap_lines + part_lines + grain_lines + glow_lines
    script = '<script>' + NL + 'const tl = gsap.timeline({ paused: true });' + NL + NL.join(script_lines) + NL + 'window.__timelines["' + sid + '"] = tl;' + NL + '</script>'
    html = re.sub(r'<script>/\*GEN\*/</script>', lambda m: script, html)
    return html

PARTS = [
    ('part1', ['b0', 'b1', 'b2a', 'b2b']),
    ('part2', ['b3a', 'b3b', 'b4', 'b5a', 'b5b']),
    ('part3', ['b6a', 'b6b']),
]

def main():
    print('TOTAL narration: %.2fs (%.2f min)' % (TOTAL_NARR, TOTAL_NARR / 60))
    for bk in ['b0','b1','b2','b3','b4','b5','b6']:
        print(bk, round(BSTART[bk], 2), round(BDUR[bk], 2))
    srt = []
    for i, (a, b, txt) in enumerate(SENT, 1):
        srt.append("%d\n%s --> %s\n%s\n" % (i, srt_time(a), srt_time(b), txt))
    proj_root = os.path.join(ROOT, 'project_v3')
    os.makedirs(proj_root, exist_ok=True)
    open(os.path.join(proj_root, 'captions.srt'), 'w').write(NL.join(srt))
    timing_json = {'total_narration_seconds': round(TOTAL_NARR, 2), 'end_pad': END_PAD,
                   'beats': {bk: {'start': round(BSTART[bk], 2), 'duration': round(BDUR[bk], 2)} for bk in BSTART},
                   'scenes': {}}
    for sc in SCENES:
        a, b = scene_span(sc)
        timing_json['scenes'][sc[0]] = {'start': round(a, 2), 'end': round(b, 2), 'plate': sc[1], 'beat': sc[2]}
    open(os.path.join(proj_root, 'timing.json'), 'w').write(json.dumps(timing_json, indent=2))
    open(os.path.join(proj_root, 'cue_anchors.json'), 'w').write(json.dumps(ANCHORS, indent=2))
    print('counter anchors:', ANCHORS['counter'])
    print('timeline anchors:', ANCHORS['timeline'])
    print('stamp anchors:', ANCHORS['stamps'])
    gsap_src = None
    for cand in ['/tmp/gsapdl/package/dist/gsap.min.js', '/tmp/hf-proof/proj/assets/gsap.min.js']:
        if os.path.exists(cand): gsap_src = cand; break
    if not gsap_src:
        sys.exit('GSAP not found')
    for pname, unitkeys in PARTS:
        pstart = USTART[unitkeys[0]]
        pend = USTART[unitkeys[-1]] + UDUR[unitkeys[-1]] + (END_PAD if pname == 'part3' else 0)
        pdur = pend - pstart
        pdir = os.path.join(proj_root, pname)
        comp_dir = os.path.join(pdir, 'compositions')
        assets_img = os.path.join(pdir, 'assets/img'); assets_aud = os.path.join(pdir, 'assets/audio')
        for d in [comp_dir, assets_img, assets_aud]: os.makedirs(d, exist_ok=True)
        shutil.copy(gsap_src, os.path.join(pdir, 'assets/gsap.min.js'))
        stem_of = {k: s for k, s, _ in UNITS}
        for k in unitkeys:
            shutil.copy(os.path.join(AUD, stem_of[k] + '.mp3'), os.path.join(assets_aud, stem_of[k] + '.mp3'))
        hosts, auds = [], []
        for sc in SCENES:
            gs, ge = scene_span(sc)
            if ge <= pstart + 0.01 or gs >= pend - 0.01: continue
            src, canon = plate_src(sc[1])
            if not os.path.exists(src): print('MISSING IMG', src); sys.exit(1)
            shutil.copy(src, os.path.join(assets_img, canon))
            open(os.path.join(comp_dir, sc[0] + '.html'), 'w').write(plate_scene(sc))
            hosts.append('<div id="%s" data-composition-id="%s" data-composition-src="compositions/%s.html" data-start="%s" data-duration="%s" data-track-index="1" data-width="1920" data-height="1080"></div>' % (sc[0], sc[0], sc[0], f2(gs - pstart), f2(ge - gs)))
        for k in unitkeys:
            auds.append('<audio id="au-%s" src="assets/audio/%s.mp3" data-start="%s" data-duration="%s"></audio>' % (k, stem_of[k], f2(USTART[k] - pstart), f2(UDUR[k])))
        index = ("<!doctype html>\n<html data-composition-variables='[]'>\n<head><meta charset=\"utf-8\"><script src=\"assets/gsap.min.js\"></script></head>\n<body>\n"
          '<div id="root" data-composition-id="main" data-start="0" data-duration="' + f2(pdur) + '" data-width="1920" data-height="1080">\n'
          + NL.join(hosts) + NL + NL.join(auds) + "\n</div>\n"
          '<script>window.__timelines=window.__timelines||{};window.__timelines["main"]=gsap.timeline({paused:true});</script>\n</body>\n</html>\n')
        open(os.path.join(pdir, 'index.html'), 'w').write(index)
        print(pname, 'duration', round(pdur, 2), 'hosts', len(hosts))
    print('DONE total=%.2f' % TOTAL_NARR)

if __name__ == '__main__':
    main()
