#!/usr/bin/env python3
"""MA-J106 Skull Island — HyperFrames project generator (v2, clean plate_scene).
Builds 3 renderable part-projects timed to measured narration (ffprobe).
Run: python3 build_project.py   (requires ffprobe on PATH, gsap at /tmp/gsapdl/package/dist/gsap.min.js)
"""
import json, os, re, shutil, subprocess, sys

NL = chr(10)
ROOT = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(ROOT, '..', '..', '..'))
AUD = os.path.join(REPO, 'independent-youtube-production-system/09_Audio_Assets/MA-J106/narration')
IMG = os.path.join(REPO, 'independent-youtube-production-system/08_Visual_Assets/MA-J106_SkullIsland')

BEATS = [
 ('beat01', 'There is an island in the South Pacific that maps refused to show. Not because it is small. Because a storm never leaves it. For centuries, ships turned away from that wall of cloud. Planes went around it. Underneath, a lost world kept living. Evolution. Giants. And one guardian, holding a door shut. In 1973, humans forced that door open. It broke the island in a single afternoon. And within fifty years, the place itself was drowning. This is what happened to Skull Island.'),
 ('beat02', "Skull Island was never just an island. Monarch scientist Bill Randa called it an emergence point. A place where the surface sits thin over something older, and larger, below. Later evidence says it is a piece of the Hollow Earth, pushed up into daylight. A fragment of a deeper world. That is why the storm matters. It is not really weather. It is a lock. It hid the island for centuries. And it kept whatever lived below, buried below."),
 ('beat03', 'The first modern humans to reach it did not arrive as explorers. They arrived as enemies. In 1944, American pilot Hank Marlow and Japanese pilot Gunpei Ikari shot each other down over the Pacific. Both survived. Both washed up on the same shore. And they tried to kill each other on that beach. Then the jungle moved. A creature one hundred feet tall stepped out of the trees. Two enemies stopped fighting. Because something much bigger had just noticed them. Marlow later said Kong saved his life that day. Ikari became his friend. For years they built a boat from their wrecked planes. They called her the Grey Fox. Ikari never got to sail her. A Skullcrawler killed him first.'),
 ('beat04', 'Here is what the rescue stories skip. Two airmen did not vanish for nearly thirty years because nobody looked. This was the Pacific War. Armies searched these seas hard. They found nothing. Because the storm is permanent. It circles the island without pause. To any pilot scanning that ocean, Skull Island was not hiding. It was simply not there. In other words, the island was designed by weather never to be found.'),
 ('beat05', "Kong was never the worst thing on Skull Island. He was the jailer. Deep below lived the Skullcrawlers. Reptilian predators nesting in tunnels under volcanic earth. For ages beyond human memory, Kong's species fought them. Not for territory. For containment. Keep them underground, or everything above dies. They almost succeeded. The Skullcrawlers killed Kong's entire family. His parents died defending his birth. The official Monarch comic history names their largest killer. A Deathrunner called Gaw. Infant Kong survived hidden in a cave, while his family died outside. He grew up alone. And he took their place. One guardian. One island. A war fought in the dark, so the surface could stay alive."),
 ('beat06', "By 1973, satellites had seen through the storm. A survey found the island, and Monarch moved fast. Monarch was a secret organization founded in 1946 to hunt proof of giant creatures. It had already hidden one monster. In 1954, the United States tried to kill Godzilla with hydrogen bombs at Bikini Atoll. Then it buried the truth. Randa believed Skull Island was that proof, alive and intact. So the expedition went in under a cover story. Scientists. Soldiers. Helicopters. Seismologist Houston Brooks carried explosive charges to map the island's buried bones and prove his Hollow Earth theory. That was the mistake. The charges did not just map the island. They rang it like a bell. Kong heard an invasion. The Skullcrawlers heard dinner. In one afternoon, the guardian brought down every helicopter. And the bombs woke what he had spent his life keeping buried."),
 ('beat07a', 'The stranded soldiers blamed Kong for their losses. Their commander, Colonel Preston Packard, refused to let that go. But Hank Marlow, who had lived on this island for nearly thirty years, begged them to stop. If Kong falls, he warned, the door stays open. Packard refused to listen. He lured Kong in with fire and explosives. He chained the guardian down. And as the trap closed, the lake erupted.'),
 ('beat07b', 'The Skull Devil rose. The largest Skullcrawler on the island. The one the Iwi feared would come if Kong fell. Kong broke free and fought the devil while the humans ran. He killed it at last. He avenged his family. And he spared the very people who came to kill him. The survivors escaped. Monarch detained two of them, photographer Mason Weaver and tracker James Conrad, and showed them a wider secret. Ancient cave paintings. Godzilla. Mothra. Rodan. King Ghidorah. Kong was never the only monster. He was only the first one they found.'),
 ('beat08', "But saving Kong did not save Skull Island. Monarch built an outpost to watch him from a distance. In 2019, King Ghidorah woke every Titan on Earth, and contact went silent. Ghidorah's global storm merged with the island's endless storm. The lock did not just fail. It inverted. Rain without end. Earthquakes without pause. By 2024, the island was drowning under weather that never left. Most of the Iwi, its oldest human people, died in those storms. One survivor remained. A young deaf girl named Jia, adopted by scientist Ilene Andrews. Monarch built a dome over a perfect copy of the island, just to keep Kong calm. He knew it was a lie. He attacked the walls again and again, trying to get home to a home already gone. So Kong left. Down into the Hollow Earth his ancestors came from. The guardian became an exile in his own ancestral world. And the island? The storm still turns above it. The maps still leave it blank. But now we know what that storm was guarding. And what slipped out when humans finally rang the bell. Kong is still down there. Listening. Holding the door."),
]

def dur_of(key):
    f = os.path.join(AUD, key + '.mp3')
    out = subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f], text=True)
    return float(out.strip())

def sentences_of(text):
    parts = re.split(r'(?<=[.!?])\s+', text.strip())
    out = []
    for p in parts:
        p = p.strip()
        while len(p) > 96:
            cut = p.rfind(', ', 0, 96)
            if cut < 40: cut = p.find(' ', 60)
            out.append(p[:cut+1]); p = p[cut+1:].strip()
        if p: out.append(p if p.endswith(('.', '!', '?')) else p + '.')
    return out

DURS = {k: dur_of(k) for k, _ in BEATS}
TEXT = dict(BEATS)
ORDER = [k for k, _ in BEATS]
START = {}
t = 0.0
for k in ORDER:
    START[k] = t; t += DURS[k]
TOTAL = t
B7_START, B7_DUR = START['beat07a'], DURS['beat07a'] + DURS['beat07b']

SCENES = [
 ('S01','beat01',0.00,0.50,'plate','IMG-A_storm_wall.jpg','push'),
 ('S02','beat01',0.50,1.00,'map_ring',None,'-'),
 ('S03','beat02',0.00,0.50,'plate','IMG-B_island_reveal.jpg','pull'),
 ('S04','beat02',0.50,1.00,'doc_emergence','IMG-C_dossier_plate.jpg','-'),
 ('S05','beat03',0.00,0.38,'plate','IMG-D_beach_1944.jpg','panR'),
 ('S06','beat03',0.38,0.78,'plate','IMG-E_kong_silhouette.jpg','push'),
 ('S07','beat03',0.78,1.00,'plate','IMG-G_grey_fox.jpg','panL'),
 ('S08','beat04',0.00,0.50,'graphic_timeline',None,'-'),
 ('S09','beat04',0.50,1.00,'plate','IMG-F_iwi_village.jpg','drift'),
 ('S10','beat05',0.00,0.38,'plate','IMG-H_underground.jpg','push'),
 ('S11','beat05',0.38,0.72,'graphic_war',None,'-'),
 ('S12','beat05',0.72,1.00,'plate','IMG-I_boneyard.jpg','pull'),
 ('S13','beat06',0.00,0.42,'map_charges',None,'-'),
 ('S14','beat06',0.42,1.00,'plate','IMG-J_helicopters.jpg','panR'),
 ('S15','beat07',0.00,0.44,'plate','IMG-K_skull_devil_lake.jpg','push'),
 ('S16','beat07',0.44,0.78,'plate','IMG-L_kong_vs_devil.jpg','panL'),
 ('S17','beat07',0.78,1.00,'doc_titans','IMG-M_cave_paintings.jpg','-'),
 ('S18','beat08',0.00,0.18,'plate','IMG-N_outpost.jpg','drift'),
 ('S19','beat08',0.18,0.42,'map_merge',None,'-'),
 ('S20','beat08',0.42,0.62,'plate','IMG-O_drowned_island.jpg','pull'),
 ('S21','beat08',0.62,0.82,'plate','IMG-P_biodome.jpg','push'),
 ('S22','beat08',0.82,0.93,'plate','IMG-Q_hollow_earth.jpg','pull'),
 ('S23','beat08',0.93,1.00,'plate_end','IMG-R_closing_portrait.jpg','pull'),
]
END_PAD = 3.0

def beat_span(key):
    if key == 'beat07': return B7_START, B7_DUR
    return START[key], DURS[key]

def scene_span(sc):
    sid, bk, f0, f1 = sc[0], sc[1], sc[2], sc[3]
    bs, bd = beat_span(bk)
    s, e = bs + f0 * bd, bs + f1 * bd
    if sid == 'S23': e += END_PAD
    return s, e

SENT = []
for k in ORDER:
    ss = sentences_of(TEXT[k]); tot = sum(len(x) for x in ss) or 1
    cur = START[k]
    for x in ss:
        d = DURS[k] * len(x) / tot
        SENT.append((cur, cur + d, x)); cur += d

def srt_time(x):
    h = int(x // 3600); m = int((x % 3600) // 60); s = int(x % 60); ms = int(round((x - int(x)) * 1000))
    return "%02d:%02d:%02d,%03d" % (h, m, s, ms)

def f2(x): return "%.2f" % x

def captions_in(sid, gs, ge):
    html, lines, n = [], [], 0
    for (ss, se, txt) in SENT:
        if se <= gs + 0.05 or ss >= ge - 0.05: continue
        ls = max(ss, gs) - gs; le = min(se, ge) - gs
        if le - ls < 0.4: continue
        n += 1
        cid = "%s-cap%d" % (sid, n)
        html.append('<div id="%s" class="cap clip" data-start="%s" data-duration="%s">%s</div>' % (cid, f2(ls), f2(le - ls), txt))
        lines.append('tl.fromTo("#%s",{opacity:0,y:10},{opacity:1,y:0,duration:0.25,ease:"power2.out"},%s);' % (cid, f2(ls)))
        lines.append('tl.to("#%s",{opacity:0,duration:0.2,ease:"power2.in"},%s);' % (cid, f2(max(ls + 0.3, le - 0.25))))
    return NL.join(html), lines

COMMON_CSS = """
#root{position:absolute;inset:0;overflow:hidden;background:#0B0D12;font-family:Georgia,'Times New Roman',serif;}
.imgwrap{position:absolute;inset:0;overflow:hidden;}
.imgwrap img{position:absolute;left:50%;top:50%;width:118%;height:118%;object-fit:cover;}
.grade{position:absolute;inset:0;background:linear-gradient(180deg,rgba(5,6,8,.18) 0%,rgba(5,6,8,0) 35%,rgba(5,6,8,.52) 100%);}
.vig{position:absolute;inset:0;background:radial-gradient(ellipse at center,transparent 52%,rgba(3,4,6,.55) 100%);}
.sweep{position:absolute;top:-25%;bottom:-25%;left:-30%;width:45%;background:linear-gradient(100deg,transparent,rgba(255,238,200,.07),transparent);}
.rain{position:absolute;left:-60%;top:-60%;width:220%;height:220%;background:repeating-linear-gradient(103deg,transparent 0 44px,rgba(220,230,240,.05) 44px 46px);}
.dust{position:absolute;left:-60%;top:-60%;width:220%;height:220%;background-image:radial-gradient(rgba(255,230,180,.16) 1.6px,transparent 2.4px);background-size:90px 90px;}
.cap{position:absolute;left:50%;bottom:48px;width:1240px;margin-left:-620px;text-align:center;font-family:Arial,Helvetica,sans-serif;font-size:33px;line-height:1.32;color:#F5F1E8;background:rgba(4,5,8,.62);border-radius:8px;padding:12px 22px;}
.label{position:absolute;font-family:Arial,Helvetica,sans-serif;color:#F2D28A;letter-spacing:.24em;}
.title{position:absolute;left:0;right:0;text-align:center;color:#F2D28A;}
"""

def plate_scene(sc):
    sid, bk, f0, f1, kind, asset, move = sc
    gs, ge = scene_span(sc); dur = ge - gs
    is_end = kind == 'plate_end'
    moves = {
      'push': ('scale:1.0', 'scale:1.14,xPercent:-2'),
      'pull': ('scale:1.16', 'scale:1.0,xPercent:1'),
      'panR': ('scale:1.12,xPercent:-3.5', 'scale:1.12,xPercent:3.5'),
      'panL': ('scale:1.12,xPercent:3.5', 'scale:1.12,xPercent:-3.5'),
      'drift': ('scale:1.1,xPercent:-1,yPercent:-1', 'scale:1.13,xPercent:1.5,yPercent:1'),
    }
    a, b = moves.get(move, moves['push'])
    cap_html, cap_lines = captions_in(sid, gs, ge)
    atmo_kind = 'rain' if sid in ('S01', 'S14', 'S20') else 'dust'
    if atmo_kind == 'rain':
        atmo_tween = 'tl.fromTo("#%s-atmo",{y:-70},{y:70,duration:%s,ease:"none"},0);' % (sid, f2(dur))
    else:
        atmo_tween = 'tl.fromTo("#%s-atmo",{x:-60,y:-30},{x:60,y:30,duration:%s,ease:"none"},0);' % (sid, f2(dur))
    title_html = ''
    title_lines = []
    if sid == 'S01':
        title_html = ('<div id="%s-rule" class="clip" data-start="0.60" data-duration="%s" style="position:absolute;left:50%%;top:430px;width:560px;height:5px;margin-left:-280px;background:#C59A45;"></div>' % (sid, f2(dur - 0.6))
          + '<div id="%s-ttl" class="title clip" data-start="0.40" data-duration="%s" style="top:300px;font-size:118px;letter-spacing:.10em;">SKULL ISLAND</div>' % (sid, f2(dur - 0.4))
          + '<div id="%s-sub" class="label clip" data-start="1.10" data-duration="%s" style="left:0;right:0;top:478px;text-align:center;font-size:30px;color:#F5F1E8;">WHAT HAPPENED TO THE LOST WORLD?</div>' % (sid, f2(dur - 1.1)))
        title_lines = [
          'tl.fromTo("#%s-ttl",{opacity:0,y:46,filter:"blur(10px)"},{opacity:1,y:0,filter:"blur(0px)",duration:1.0,ease:"power3.out"},0.4);' % sid,
          'tl.fromTo("#%s-rule",{scaleX:0},{scaleX:1,duration:0.8,ease:"power3.out"},0.6);' % sid,
          'tl.fromTo("#%s-sub",{opacity:0,y:16},{opacity:1,y:0,duration:0.8,ease:"power2.out"},1.1);' % sid,
        ]
    if is_end:
        es = dur - END_PAD - 0.4
        title_html = ('<div id="%s-end1" class="title clip" data-start="%s" data-duration="%s" style="top:330px;font-size:76px;letter-spacing:.14em;">MYTHIC ARCHIVES</div>' % (sid, f2(es), f2(END_PAD + 0.4))
          + '<div id="%s-end2" class="label clip" data-start="%s" data-duration="%s" style="left:0;right:0;top:448px;text-align:center;font-size:27px;color:#F5F1E8;">NEXT — THE DOWNFALL OF NÚMENOR</div>' % (sid, f2(es + 0.5), f2(END_PAD - 0.1))
          + '<div id="%s-end3" class="label clip" data-start="%s" data-duration="%s" style="left:0;right:0;top:500px;text-align:center;font-size:22px;color:#C59A45;">SUBSCRIBE FOR THE NEXT DOCUMENTARY</div>' % (sid, f2(es + 0.9), f2(END_PAD - 0.5)))
        title_lines = [
          'tl.fromTo("#%s-end1",{opacity:0,y:30,filter:"blur(8px)"},{opacity:1,y:0,filter:"blur(0px)",duration:0.9,ease:"power3.out"},%s);' % (sid, f2(es)),
          'tl.fromTo("#%s-end2",{opacity:0,y:14},{opacity:1,y:0,duration:0.7,ease:"power2.out"},%s);' % (sid, f2(es + 0.5)),
          'tl.fromTo("#%s-end3",{opacity:0},{opacity:1,duration:0.7,ease:"power2.out"},%s);' % (sid, f2(es + 0.9)),
        ]
    template = """<template>
<style>{CSS}</style>
<div id="root" data-composition-id="{SID}" data-width="1920" data-height="1080">
  <div class="imgwrap clip" data-start="0" data-duration="{DUR}"><img id="{SID}-img" src="assets/img/{ASSET}" style="margin-left:-59%;margin-top:-33%;"></div>
  <div id="{SID}-atmo" class="{ATMO}" clip data-start="0" data-duration="{DUR}"></div>
  <div class="grade clip" data-start="0" data-duration="{DUR}"></div>
  <div id="{SID}-sweep" class="sweep clip" data-start="0" data-duration="{DUR}"></div>
  <div class="vig clip" data-start="0" data-duration="{DUR}"></div>
  {TITLE}
  {CAPS}
</div>
<script>/*GEN*/</script>
</template>"""
    html = (template.replace('{CSS}', COMMON_CSS).replace('{SID}', sid).replace('{DUR}', f2(dur))
            .replace('{ASSET}', asset).replace('{ATMO}', atmo_kind)
            .replace('{TITLE}', title_html).replace('{CAPS}', cap_html))
    tween = 'tl.fromTo("#%s-img",{%s},{%s,duration:%s,ease:"none"},0);' % (sid, a, b, f2(dur))
    script_lines = [tween,
      'tl.fromTo("#%s-atmo",{opacity:0.0},{opacity:1,duration:0.8,ease:"power1.out"},0);' % sid,
      atmo_tween,
      'tl.fromTo("#%s-sweep",{x:-500},{x:1900,duration:%s,ease:"power1.inOut"},%s);' % (sid, f2(dur * 0.85), f2(dur * 0.08)),
    ] + title_lines + cap_lines
    script = '<script>' + NL + 'const tl = gsap.timeline({ paused: true });' + NL + NL.join(script_lines) + NL + 'window.__timelines["' + sid + '"] = tl;' + NL + '</script>'
    html = re.sub(r'<script>/\*GEN\*/</script>', lambda m: script, html)
    return html

def svg_map_scene(sc):
    sid, bk, f0, f1, kind, asset, move = sc
    gs, ge = scene_span(sc); dur = ge - gs
    cap_html, cap_lines = captions_in(sid, gs, ge)
    if kind == 'map_ring':
        body = """<svg width="1920" height="1080" viewBox="0 0 1920 1080" style="position:absolute;inset:0;">
<defs><radialGradient id="{S}-sea" cx="50%" cy="46%" r="75%"><stop offset="0%" stop-color="#16303c"/><stop offset="55%" stop-color="#0d1c26"/><stop offset="100%" stop-color="#070d12"/></radialGradient></defs>
<rect width="1920" height="1080" fill="url(#{S}-sea)"/>
<circle id="{S}-ring" cx="960" cy="500" r="330" fill="none" stroke="#9fd4e8" stroke-width="5" pathLength="100" style="stroke-dasharray:100 120;stroke-dashoffset:110;opacity:.9"/>
<circle id="{S}-ring2" cx="960" cy="500" r="252" fill="none" stroke="#5f93a8" stroke-width="3" pathLength="100" style="stroke-dasharray:100 120;stroke-dashoffset:110;opacity:.7"/>
<path id="{S}-isl" d="M880 520 q60 -95 150 -88 q95 7 105 78 q8 58 -55 82 q-90 34 -160 6 q-55 -22 -40 -78z" fill="#2e4634" stroke="#C59A45" stroke-width="3"/>
</svg>
<div id="{S}-l1" class="label clip" data-start="{D1}" data-duration="{DD1}" style="left:0;right:0;top:150px;text-align:center;font-size:34px;">SKULL ISLAND — SOUTH PACIFIC</div>
<div id="{S}-l2" class="label clip" data-start="{D2}" data-duration="{DD2}" style="left:790px;top:660px;font-size:24px;color:#F5F1E8;">PERPETUAL STORM</div>
<div id="{S}-l3" class="label clip" data-start="{D3}" data-duration="{DD3}" style="left:0;right:0;bottom:150px;text-align:center;font-size:26px;color:#9fd4e8;">THE STORM IS THE LOCK</div>""".replace('{S}', sid).replace('{D1}', f2(dur * 0.35)).replace('{DD1}', f2(dur * 0.6)).replace('{D2}', f2(dur * 0.55)).replace('{DD2}', f2(dur * 0.42)).replace('{D3}', f2(dur * 0.7)).replace('{DD3}', f2(dur * 0.27))
        lines = [
          'tl.to("#%s-ring",{strokeDashoffset:0,duration:%s,ease:"power2.inOut"},0.2);' % (sid, f2(dur * 0.5)),
          'tl.to("#%s-ring2",{strokeDashoffset:0,duration:%s,ease:"power2.inOut"},%s);' % (sid, f2(dur * 0.5), f2(dur * 0.3)),
          'tl.fromTo("#%s-isl",{opacity:0,scale:0.7,svgOrigin:"960 500"},{opacity:1,scale:1,duration:1.2,ease:"power2.out"},%s);' % (sid, f2(dur * 0.45)),
          'tl.fromTo("#%s-l1",{opacity:0,y:-18},{opacity:1,y:0,duration:0.7,ease:"power2.out"},%s);' % (sid, f2(dur * 0.35)),
          'tl.fromTo("#%s-l2",{opacity:0},{opacity:1,duration:0.7,ease:"power2.out"},%s);' % (sid, f2(dur * 0.55)),
          'tl.fromTo("#%s-l3",{opacity:0,y:14},{opacity:1,y:0,duration:0.7,ease:"power2.out"},%s);' % (sid, f2(dur * 0.7)),
        ]
    elif kind == 'map_charges':
        body = """<svg width="1920" height="1080" viewBox="0 0 1920 1080" style="position:absolute;inset:0;">
<rect width="1920" height="1080" fill="#0a141b"/>
<path d="M660 300 q300 -130 600 -40 q170 50 150 210 q-18 150 -230 190 q-330 60 -480 -90 q-90 -90 -40 -270z" fill="#1d3325" stroke="#C59A45" stroke-width="3"/>
<circle id="{S}-r1" cx="960" cy="480" r="60" fill="none" stroke="#e86a4a" stroke-width="4"/>
<circle id="{S}-r2" cx="960" cy="480" r="60" fill="none" stroke="#e86a4a" stroke-width="3"/>
<circle id="{S}-r3" cx="960" cy="480" r="60" fill="none" stroke="#e86a4a" stroke-width="2"/>
</svg>
<div id="{S}-l1" class="label clip" data-start="{D1}" data-duration="{DD1}" style="left:0;right:0;top:120px;text-align:center;font-size:32px;">1973 — SEISMIC SURVEY</div>
<div id="{S}-l2" class="label clip" data-start="{D2}" data-duration="{DD2}" style="left:0;right:0;bottom:140px;text-align:center;font-size:28px;color:#e86a4a;">THE CHARGES RANG THE ISLAND LIKE A BELL</div>""".replace('{S}', sid).replace('{D1}', f2(dur * 0.1)).replace('{DD1}', f2(dur * 0.85)).replace('{D2}', f2(dur * 0.45)).replace('{DD2}', f2(dur * 0.5))
        lines = [
          'tl.fromTo("#%s-r1",{opacity:0,scale:0.3,svgOrigin:"960 480"},{opacity:1,scale:5.2,duration:%s,ease:"power1.out"},%s);' % (sid, f2(dur * 0.55), f2(dur * 0.3)),
          'tl.fromTo("#%s-r2",{opacity:0,scale:0.3,svgOrigin:"960 480"},{opacity:1,scale:5.2,duration:%s,ease:"power1.out"},%s);' % (sid, f2(dur * 0.55), f2(dur * 0.45)),
          'tl.fromTo("#%s-r3",{opacity:0,scale:0.3,svgOrigin:"960 480"},{opacity:0.8,scale:5.0,duration:%s,ease:"power1.out"},%s);' % (sid, f2(dur * 0.5), f2(dur * 0.6)),
          'tl.fromTo("#%s-l1",{opacity:0,y:-16},{opacity:1,y:0,duration:0.7,ease:"power2.out"},%s);' % (sid, f2(dur * 0.1)),
          'tl.fromTo("#%s-l2",{opacity:0,y:14},{opacity:1,y:0,duration:0.7,ease:"power2.out"},%s);' % (sid, f2(dur * 0.45)),
        ]
    else:
        body = """<svg width="1920" height="1080" viewBox="0 0 1920 1080" style="position:absolute;inset:0;">
<rect width="1920" height="1080" fill="#0a141b"/>
<circle id="{S}-sa" cx="960" cy="500" r="300" fill="none" stroke="#9fd4e8" stroke-width="5" pathLength="100" style="stroke-dasharray:100 120;stroke-dashoffset:110"/>
<circle id="{S}-sb" cx="960" cy="500" r="190" fill="none" stroke="#e86a4a" stroke-width="4" pathLength="100" style="stroke-dasharray:100 120;stroke-dashoffset:110"/>
<path d="M880 520 q60 -95 150 -88 q95 7 105 78 q8 58 -55 82 q-90 34 -160 6 q-55 -22 -40 -78z" fill="#2e4634" stroke="#C59A45" stroke-width="3"/>
</svg>
<div id="{S}-l1" class="label clip" data-start="{D1}" data-duration="{DD1}" style="left:0;right:0;top:130px;text-align:center;font-size:32px;">2019 — TWO STORMS BECOME ONE</div>
<div id="{S}-l2" class="label clip" data-start="{D2}" data-duration="{DD2}" style="left:0;right:0;bottom:140px;text-align:center;font-size:28px;color:#e86a4a;">THE LOCK INVERTED</div>""".replace('{S}', sid).replace('{D1}', f2(dur * 0.15)).replace('{DD1}', f2(dur * 0.8)).replace('{D2}', f2(dur * 0.55)).replace('{DD2}', f2(dur * 0.4))
        lines = [
          'tl.to("#%s-sa",{strokeDashoffset:0,duration:%s,ease:"power2.inOut"},0.2);' % (sid, f2(dur * 0.5)),
          'tl.to("#%s-sb",{strokeDashoffset:0,duration:%s,ease:"power2.inOut"},%s);' % (sid, f2(dur * 0.5), f2(dur * 0.35)),
          'tl.fromTo("#%s-l1",{opacity:0,y:-16},{opacity:1,y:0,duration:0.7,ease:"power2.out"},%s);' % (sid, f2(dur * 0.15)),
          'tl.fromTo("#%s-l2",{opacity:0,y:14},{opacity:1,y:0,duration:0.7,ease:"power2.out"},%s);' % (sid, f2(dur * 0.55)),
        ]
    script = '<script>' + NL + 'const tl = gsap.timeline({ paused: true });' + NL + NL.join(['tl.fromTo("#%s-drift",{scale:1.0},{scale:1.05,xPercent:-0.8,duration:%s,ease:"none"},0);' % (sid, f2(dur))] + lines + cap_lines) + NL + 'window.__timelines["' + sid + '"] = tl;' + NL + '</script>'
    return ("<template>\n<style>" + COMMON_CSS + "</style>\n"
      '<div id="root" data-composition-id="' + sid + '" data-width="1920" data-height="1080">\n'
      '<div class="clip" data-start="0" data-duration="' + f2(dur) + '" style="position:absolute;inset:0;"><div id="' + sid + '-drift" style="position:absolute;inset:0;">' + body + '</div></div>\n'
      + cap_html + '\n</div>\n' + script + '\n</template>')

def doc_scene(sc):
    sid, bk, f0, f1, kind, asset, move = sc
    gs, ge = scene_span(sc); dur = ge - gs
    cap_html, cap_lines = captions_in(sid, gs, ge)
    if kind == 'doc_emergence':
        labs = [('EMERGENCE POINT', 0.15, 44), ('SURFACE WORLD', 0.35, 30), ('HOLLOW EARTH BELOW', 0.5, 30)]
        lab_html = ''
        for i, (t, fr, sz) in enumerate(labs):
            lab_html += '<div id="%s-t%d" class="label clip" data-start="%s" data-duration="%s" style="left:0;right:0;top:%dpx;text-align:center;font-size:%dpx;color:%s;">%s</div>' % (sid, i, f2(dur * fr), f2(dur * (0.95 - fr)), 250 + i * 90, sz, '#F2D28A' if i == 0 else '#F5F1E8', t)
        elines = ['tl.fromTo("#%s-t%d",{opacity:0,y:20,filter:"blur(6px)"},{opacity:1,y:0,filter:"blur(0px)",duration:0.8,ease:"power2.out"},%s);' % (sid, i, f2(dur * fr)) for i, (t, fr, sz) in enumerate(labs)]
        extra = lab_html
    else:
        names = [('GODZILLA', '120px', '180px'), ('MOTHRA', '1450px', '220px'), ('RODAN', '180px', '760px'), ('KING GHIDORAH', '1250px', '800px')]
        lab_html = ''
        for i, (t, x, y) in enumerate(names):
            fr = 0.15 + i * 0.2
            lab_html += '<div id="%s-n%d" class="label clip" data-start="%s" data-duration="%s" style="left:%s;top:%s;font-size:30px;background:rgba(4,5,8,.55);padding:6px 14px;border-radius:6px;">%s</div>' % (sid, i, f2(dur * fr), f2(dur * (0.95 - fr)), x, y, t)
        elines = ['tl.fromTo("#%s-n%d",{opacity:0,scale:0.85},{opacity:1,scale:1,duration:0.6,ease:"power2.out"},%s);' % (sid, i, f2(dur * (0.15 + i * 0.2))) for i in range(4)]
        extra = lab_html
    script = '<script>' + NL + 'const tl = gsap.timeline({ paused: true });' + NL + 'tl.fromTo("#%s-img",{scale:1.05},{scale:1.12,duration:%s,ease:"none"},0);' % (sid, f2(dur)) + NL + NL.join(elines + cap_lines) + NL + 'window.__timelines["' + sid + '"] = tl;' + NL + '</script>'
    return ("<template>\n<style>" + COMMON_CSS + "</style>\n"
      '<div id="root" data-composition-id="' + sid + '" data-width="1920" data-height="1080">\n'
      '<div class="imgwrap clip" data-start="0" data-duration="' + f2(dur) + '"><img id="' + sid + '-img" src="assets/img/' + asset + '" style="margin-left:-59%;margin-top:-33%;"></div>\n'
      '<div class="grade clip" data-start="0" data-duration="' + f2(dur) + '"></div>\n'
      '<div class="vig clip" data-start="0" data-duration="' + f2(dur) + '"></div>\n'
      + extra + '\n' + cap_html + '\n</div>\n' + script + '\n</template>')

def graphic_scene(sc):
    sid, bk, f0, f1, kind, asset, move = sc
    gs, ge = scene_span(sc); dur = ge - gs
    cap_html, cap_lines = captions_in(sid, gs, ge)
    lines = []
    if kind == 'graphic_timeline':
        years = [('1944', 'THE WAR LANDS', 0.08), ('1973', 'THE AFTERNOON IT BROKE', 0.34), ('2019', 'THE STORMS MERGE', 0.60), ('2024', 'THE ISLAND DROWNS', 0.82)]
        nodes = ''
        for i, (y, lab, fr) in enumerate(years):
            x = 180 + i * 520
            nodes += '<div id="%s-y%d" class="clip" data-start="%s" data-duration="%s" style="position:absolute;left:%dpx;top:470px;width:16px;height:16px;margin-left:-8px;border-radius:50%%;background:#C59A45;"></div>' % (sid, i, f2(dur * fr), f2(dur * (0.97 - fr)), x)
            nodes += '<div id="%s-yt%d" class="label clip" data-start="%s" data-duration="%s" style="position:absolute;left:%dpx;top:400px;width:280px;text-align:center;font-size:52px;color:#F2D28A;">%s</div>' % (sid, i, f2(dur * fr), f2(dur * (0.97 - fr)), x - 140, y)
            nodes += '<div id="%s-yl%d" class="label clip" data-start="%s" data-duration="%s" style="position:absolute;left:%dpx;top:520px;width:320px;text-align:center;font-size:21px;color:#F5F1E8;">%s</div>' % (sid, i, f2(dur * fr + 0.25), f2(max(0.5, dur * (0.97 - fr) - 0.25)), x - 160, lab)
            lines.append('tl.fromTo("#%s-y%d",{opacity:0,scale:0.2},{opacity:1,scale:1,duration:0.5,ease:"back.out(2)"},%s);' % (sid, i, f2(dur * fr)))
            lines.append('tl.fromTo("#%s-yt%d",{opacity:0,y:-14},{opacity:1,y:0,duration:0.5,ease:"power2.out"},%s);' % (sid, i, f2(dur * fr + 0.1)))
            lines.append('tl.fromTo("#%s-yl%d",{opacity:0},{opacity:1,duration:0.5,ease:"power2.out"},%s);' % (sid, i, f2(dur * fr + 0.3)))
        body = ('<div style="position:absolute;inset:0;background:radial-gradient(1100px 620px at 50% 44%,#1a1409 0%,#0B0D12 70%);"></div>'
          + '<div id="%s-line" class="clip" data-start="0.1" data-duration="%s" style="position:absolute;left:180px;top:477px;width:1560px;height:3px;background:#C59A45;"></div>' % (sid, f2(dur * 0.9))
          + nodes
          + '<div id="%s-hd" class="label clip" data-start="0.05" data-duration="%s" style="position:absolute;left:0;right:0;top:250px;text-align:center;font-size:30px;">SKULL ISLAND — A TIMELINE</div>' % (sid, f2(dur * 0.92)))
        lines = ['tl.fromTo("#%s-line",{scaleX:0,transformOrigin:"0px 0px"},{scaleX:1,duration:%s,ease:"power2.inOut"},0.1);' % (sid, f2(dur * 0.85)),
                 'tl.fromTo("#%s-hd",{opacity:0,y:-16},{opacity:1,y:0,duration:0.7,ease:"power2.out"},0.05);' % sid] + lines
    else:
        body = ('<div style="position:absolute;inset:0;background:linear-gradient(180deg,#141a12 0%,#141a12 44%,#3a2413 45%,#1c0f08 100%);"></div>'
          + '<div id="%s-surf" class="clip" data-start="0.1" data-duration="%s" style="position:absolute;left:140px;top:475px;width:1640px;height:4px;background:#F2D28A;"></div>' % (sid, f2(dur * 0.9))
          + '<div id="%s-a1" class="label clip" data-start="%s" data-duration="%s" style="position:absolute;left:0;right:0;top:270px;text-align:center;font-size:46px;">KONG\'S SPECIES — THE GUARDIANS</div>' % (sid, f2(dur * 0.15), f2(dur * 0.8))
          + '<div id="%s-a2" class="label clip" data-start="%s" data-duration="%s" style="position:absolute;left:0;right:0;top:340px;text-align:center;font-size:27px;color:#F5F1E8;">KEEP THEM UNDERGROUND — OR EVERYTHING ABOVE DIES</div>' % (sid, f2(dur * 0.3), f2(dur * 0.65))
          + '<div id="%s-a3" class="label clip" data-start="%s" data-duration="%s" style="position:absolute;left:0;right:0;top:640px;text-align:center;font-size:44px;color:#e86a4a;">SKULLCRAWLER TUNNELS</div>' % (sid, f2(dur * 0.5), f2(dur * 0.45))
          + '<div id="%s-a4" class="label clip" data-start="%s" data-duration="%s" style="position:absolute;left:0;right:0;top:720px;text-align:center;font-size:27px;color:#F5F1E8;">ONE GUARDIAN LEFT. THE WAR NEVER ENDED.</div>' % (sid, f2(dur * 0.68), f2(dur * 0.27)))
        lines = [
          'tl.fromTo("#%s-surf",{scaleX:0,transformOrigin:"0px 0px"},{scaleX:1,duration:1.0,ease:"power2.inOut"},0.1);' % sid,
          'tl.fromTo("#%s-a1",{opacity:0,y:-20},{opacity:1,y:0,duration:0.8,ease:"power2.out"},%s);' % (sid, f2(dur * 0.15)),
          'tl.fromTo("#%s-a2",{opacity:0,y:16},{opacity:1,y:0,duration:0.8,ease:"power2.out"},%s);' % (sid, f2(dur * 0.3)),
          'tl.fromTo("#%s-a3",{opacity:0,y:20},{opacity:1,y:0,duration:0.8,ease:"power2.out"},%s);' % (sid, f2(dur * 0.5)),
          'tl.fromTo("#%s-a4",{opacity:0},{opacity:1,duration:0.8,ease:"power2.out"},%s);' % (sid, f2(dur * 0.68)),
        ]
    script = '<script>' + NL + 'const tl = gsap.timeline({ paused: true });' + NL + NL.join(['tl.fromTo("#%s-drift",{scale:1.0},{scale:1.05,xPercent:-0.8,duration:%s,ease:"none"},0);' % (sid, f2(dur))] + lines + cap_lines) + NL + 'window.__timelines["' + sid + '"] = tl;' + NL + '</script>'
    return ("<template>\n<style>" + COMMON_CSS + "</style>\n"
      '<div id="root" data-composition-id="' + sid + '" data-width="1920" data-height="1080">\n'
      '<div class="clip" data-start="0" data-duration="' + f2(dur) + '" style="position:absolute;inset:0;"><div id="' + sid + '-drift" style="position:absolute;inset:0;">' + body + '</div></div>\n'
      + cap_html + '\n</div>\n' + script + '\n</template>')

BUILDERS = {'plate': plate_scene, 'plate_end': plate_scene, 'doc_emergence': doc_scene, 'doc_titans': doc_scene,
            'graphic_timeline': graphic_scene, 'graphic_war': graphic_scene}
def build_scene(sc):
    kind = sc[4]
    if kind.startswith('map_'): return svg_map_scene(sc)
    return BUILDERS[kind](sc)

PARTS = [
 ('part1', ['beat01', 'beat02', 'beat03', 'beat04']),
 ('part2', ['beat05', 'beat06', 'beat07a', 'beat07b']),
 ('part3', ['beat08']),
]

def main():
    print('TOTAL narration: %.2fs' % TOTAL)
    for k in ORDER: print(k, round(START[k], 2), round(DURS[k], 2))
    srt = []
    for i, (a, b, txt) in enumerate(SENT, 1):
        srt.append("%d\n%s --> %s\n%s\n" % (i, srt_time(a), srt_time(b), txt))
    proj_root = os.path.join(ROOT, 'project')
    os.makedirs(proj_root, exist_ok=True)
    open(os.path.join(proj_root, 'captions.srt'), 'w').write(NL.join(srt))
    timing_json = {'total_seconds': round(TOTAL, 2), 'beats': {k: {'start': round(START[k], 2), 'duration': round(DURS[k], 2)} for k in ORDER}, 'scenes': {}}
    for sc in SCENES:
        a, b = scene_span(sc); timing_json['scenes'][sc[0]] = {'start': round(a, 2), 'end': round(b, 2), 'kind': sc[4], 'asset': sc[5]}
    open(os.path.join(proj_root, 'timing.json'), 'w').write(json.dumps(timing_json, indent=2))
    gsap_src = None
    for cand in ['/tmp/gsapdl/package/dist/gsap.min.js', '/tmp/hf-proof/proj/assets/gsap.min.js']:
        if os.path.exists(cand): gsap_src = cand; break
    if not gsap_src:
        sys.exit('GSAP not found: install tarball to /tmp/gsapdl/package (see README recipe)')
    for pname, beatkeys in PARTS:
        pstart = START[beatkeys[0]]
        pend = START[beatkeys[-1]] + DURS[beatkeys[-1]] + (END_PAD if pname == 'part3' else 0)
        pdur = pend - pstart
        pdir = os.path.join(proj_root, pname)
        comp_dir = os.path.join(pdir, 'compositions')
        assets_img = os.path.join(pdir, 'assets/img'); assets_aud = os.path.join(pdir, 'assets/audio')
        for d in [comp_dir, assets_img, assets_aud]: os.makedirs(d, exist_ok=True)
        shutil.copy(gsap_src, os.path.join(pdir, 'assets/gsap.min.js'))
        for k in beatkeys:
            shutil.copy(os.path.join(AUD, k + '.mp3'), os.path.join(assets_aud, k + '.mp3'))
        hosts, auds = [], []
        for sc in SCENES:
            gs, ge = scene_span(sc)
            if ge <= pstart + 0.01 or gs >= pend - 0.01: continue
            fn = sc[5]
            if fn:
                src = os.path.join(IMG, fn)
                if not os.path.exists(src): print('MISSING IMG', src); sys.exit(1)
                shutil.copy(src, os.path.join(assets_img, fn))
            open(os.path.join(comp_dir, sc[0] + '.html'), 'w').write(build_scene(sc))
            hosts.append('<div id="%s" data-composition-id="%s" data-composition-src="compositions/%s.html" data-start="%s" data-duration="%s" data-track-index="1" data-width="1920" data-height="1080"></div>' % (sc[0], sc[0], sc[0], f2(gs - pstart), f2(ge - gs)))
        for k in beatkeys:
            auds.append('<audio id="au-%s" src="assets/audio/%s.mp3" data-start="%s" data-duration="%s"></audio>' % (k, k, f2(START[k] - pstart), f2(DURS[k])))
        index = ("<!doctype html>\n<html data-composition-variables='[]'>\n<head><meta charset=\"utf-8\"><script src=\"assets/gsap.min.js\"></script></head>\n<body>\n"
          '<div id="root" data-composition-id="main" data-start="0" data-duration="' + f2(pdur) + '" data-width="1920" data-height="1080">\n'
          + NL.join(hosts) + NL + NL.join(auds) + "\n</div>\n"
          '<script>window.__timelines=window.__timelines||{};window.__timelines["main"]=gsap.timeline({paused:true});</script>\n</body>\n</html>\n')
        open(os.path.join(pdir, 'index.html'), 'w').write(index)
        print(pname, 'duration', round(pdur, 2), 'hosts', len(hosts))
    print('DONE total=%.2f' % TOTAL)

if __name__ == '__main__':
    main()
