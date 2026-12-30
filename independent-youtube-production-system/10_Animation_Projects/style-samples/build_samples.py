#!/usr/bin/env python3
"""16 style samples (reference folder 1lTxb5Ck2...) recreated in HyperFrames
from MA-J106 Skull Island plates. Each sample = single-file composition.
Run: python3 build_samples.py  -> projects/<slug>/index.html (+assets)
Render: npx hyperframes render . -o ../../out/<slug>.mp4 --crf 23
"""
import os, shutil, sys

NL = chr(10)
ROOT = os.path.dirname(os.path.abspath(__file__))
IMGDIR = os.path.join(ROOT, '..', '..', '08_Visual_Assets', 'MA-J106_SkullIsland')
GSAP = '/tmp/gsapdl/package/dist/gsap.min.js'
if not os.path.exists(GSAP):
    GSAP = '/tmp/hf-proof/proj/assets/gsap.min.js'

def f2(x): return "%.2f" % x

IMG = {
 'A':'IMG-A_storm_wall.jpg','B':'IMG-B_island_reveal.jpg','C':'IMG-C_dossier_plate.jpg','D':'IMG-D_beach_1944.jpg',
 'E':'IMG-E_kong_silhouette.jpg','F':'IMG-F_iwi_village.jpg','G':'IMG-G_grey_fox.jpg','H':'IMG-H_underground.jpg',
 'I':'IMG-I_boneyard.jpg','J':'IMG-J_helicopters.jpg','K':'IMG-K_skull_devil_lake.jpg','L':'IMG-L_kong_vs_devil.jpg',
 'M':'IMG-M_cave_paintings.jpg','N':'IMG-N_outpost.jpg','O':'IMG-O_drowned_island.jpg','P':'IMG-P_biodome.jpg',
 'Q':'IMG-Q_hollow_earth.jpg','R':'IMG-R_closing_portrait.jpg'}

BASE = """
#root{position:absolute;inset:0;overflow:hidden;background:#0B0D12;font-family:Georgia,serif;}
.scene{position:absolute;inset:0;overflow:hidden;}
.ph{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;}
.ov{position:absolute;inset:0;}
.lab{position:absolute;font-family:Arial,Helvetica,sans-serif;}
"""

def scene(sid, img, start, dur, inner='', imgcls='ph'):
    return ('<div id="%s" class="scene clip" data-start="%s" data-duration="%s">'
            '<img id="%s-img" class="%s" src="assets/img/%s">%s</div>'
            % (sid, f2(start), f2(dur), sid, imgcls, IMG[img], inner))

def push(sid, dur, s0=1.06, s1=1.18, dr=''):
    return 'tl.fromTo("#%s-img",{scale:%s%s},{scale:%s,duration:%s,ease:"none"},%s);' % (
        sid, s0, dr, s1, f2(dur), 'STARTREPLACE')

def P(sid, dur, start, s0=1.06, s1=1.18, dr=''):
    # push tween at absolute start
    return ('tl.fromTo("#%s-img",{scale:%s%s},{scale:%s,duration:%s,ease:"none"},%s);'
            % (sid, s0, dr, s1, f2(dur), f2(start)))

def fadein(tid, at, dur=0.7, dy=18):
    return 'tl.fromTo("#%s",{opacity:0,y:%s},{opacity:1,y:0,duration:%s,ease:"power2.out"},%s);' % (tid, dy, f2(dur), f2(at))

def fadeout(tid, at, dur=0.4):
    return 'tl.to("#%s",{opacity:0,duration:%s,ease:"power2.in"},%s);' % (tid, f2(dur), f2(at))

def grad(extra=''):
    return '<div class="ov" style="background:linear-gradient(180deg,rgba(5,6,8,.28) 0%,rgba(5,6,8,0) 38%,rgba(5,6,8,.62) 100%);' + extra + '"></div>'

# ---------------------------------------------------------------- 01 trailer
def b_trailer():
    W,H,D = 1920,1080,15.0
    css = BASE + """
    .lb{position:absolute;left:0;right:0;height:135px;background:#000;z-index:20;}
    .ttl{color:#F2D28A;text-align:center;left:0;right:0;z-index:15;}
    .pres{top:430px;font-size:30px;letter-spacing:.5em;color:#F5F1E8;}
    .big{top:350px;font-size:130px;letter-spacing:.08em;font-weight:bold;}
    .sub{top:510px;font-size:34px;letter-spacing:.34em;}
    .fade{position:absolute;inset:0;background:#000;opacity:0;z-index:12;}
    """
    parts=[]; lines=[]
    specs=[('s1','A',0,4),('s2','E',4,4),('s3','L',8,4),('s4','R',12,3)]
    for sid,im,st,du in specs:
        inner = grad()
        if sid=='s1':
            inner += '<div id="pres" class="lab ttl pres clipx">MYTHIC ARCHIVES PRESENTS</div>'
        if sid=='s4':
            inner += ('<div id="big" class="lab ttl big">SKULL ISLAND</div>'
                      '<div id="tsub" class="lab ttl sub">WHAT HAPPENED TO THE LOST WORLD?</div>')
        parts.append(scene(sid,im,st,du,inner))
        lines.append(P(sid,du,st,1.05,1.16))
    # letterbox + fades as root overlays
    parts.append('<div id="lbT" class="lb clip" data-start="0" data-duration="15" style="top:0;"></div>')
    parts.append('<div id="lbB" class="lb clip" data-start="0" data-duration="15" style="bottom:0;"></div>')
    parts.append('<div id="fades" class="fade clip" data-start="0" data-duration="15"></div>')
    lines += ['tl.fromTo("#lbT",{scaleY:0,transformOrigin:"top"},{scaleY:1,duration:1.0,ease:"power3.inOut"},0.2);',
              'tl.fromTo("#lbB",{scaleY:0,transformOrigin:"bottom"},{scaleY:1,duration:1.0,ease:"power3.inOut"},0.2);',
              fadein('pres',0.7,1.2,10), fadeout('pres',3.2,0.6)]
    for bt in (3.6,7.6,11.6):
        lines.append('tl.fromTo("#fades",{opacity:0},{opacity:1,duration:0.2,ease:"power1.in"},%s);' % f2(bt))
        lines.append('tl.to("#fades",{opacity:0,duration:0.35,ease:"power1.out"},%s);' % f2(bt+0.22))
    lines += ['tl.fromTo("#big",{opacity:0,y:40,filter:"blur(10px)"},{opacity:1,y:0,filter:"blur(0px)",duration:1.1,ease:"power3.out"},12.3);',
              fadein('tsub',13.1,0.9,14)]
    return W,H,D,css,parts,lines

# ---------------------------------------------------------------- 02 depth documentary
def b_depth():
    W,H,D = 1920,1080,18.0
    css = BASE + """
    .fg{position:absolute;left:-10%;right:-10%;bottom:-40px;height:330px;background:linear-gradient(180deg,transparent,rgba(3,4,5,.92));z-index:6;}
    .cap2{left:0;right:0;bottom:120px;text-align:center;font-size:40px;font-style:italic;color:#F5F1E8;z-index:8;text-shadow:0 2px 18px #000;}
    .rule{left:50%;top:820px;width:220px;height:3px;margin-left:-110px;background:#C59A45;z-index:8;}
    .kick{left:0;right:0;top:90px;text-align:center;font-size:24px;letter-spacing:.4em;color:#F2D28A;z-index:8;}
    """
    caps = ['Beneath the storm, a fragment of a deeper world.',
            'Deep below lived the Skullcrawlers.',
            'A graveyard of giants, and the war that made it.',
            'One guardian remained. Watching. Waiting.']
    specs=[('s1','B'),('s2','H'),('s3','I'),('s4','Q')]
    parts=[]; lines=[]
    for i,(sid,im) in enumerate(specs):
        st=i*4.5
        inner = ('<div id="%s-fg" class="fg"></div>%s'
                 '<div id="%s-k" class="lab kick">SKULL ISLAND — MYTHIC ARCHIVES</div>'
                 '<div id="%s-cap" class="cap2">%s</div><div id="%s-rule" class="rule"></div>'
                 % (sid, grad(), sid, sid, caps[i], sid))
        parts.append(scene(sid,im,st,4.5,inner))
        lines.append(P(sid,4.5,st,1.22,1.30,',xPercent:-2.5'))
        lines.append('tl.fromTo("#%s-fg",{xPercent:2.5},{xPercent:-2.5,duration:4.5,ease:"none"},%s);' % (sid, f2(st)))
        lines.append(fadein(sid+'-cap',st+0.6,0.9,20))
        lines.append('tl.fromTo("#%s-rule",{scaleX:0},{scaleX:1,duration:0.8,ease:"power2.out"},%s);' % (sid, f2(st+0.5)))
        lines.append(fadeout(sid+'-cap',st+3.8,0.5))
    return W,H,D,css,parts,lines

# ---------------------------------------------------------------- 03 paper collage
def b_collage():
    W,H,D = 1920,1080,12.0
    css = BASE + """
    .paper{position:absolute;inset:0;background:#cdbb96;background-image:radial-gradient(rgba(90,70,40,.18) 1.5px,transparent 2px);background-size:26px 26px;}
    .card{position:absolute;width:560px;background:#f7f2e7;padding:16px 16px 64px;box-shadow:0 24px 50px rgba(30,20,8,.45);z-index:5;}
    .card img{width:100%;height:330px;object-fit:cover;display:block;}
    .card .t{font-family:'Comic Sans MS',cursive;font-size:27px;color:#33302a;text-align:center;margin-top:12px;}
    .tape{position:absolute;top:-18px;left:50%;margin-left:-70px;width:140px;height:36px;background:rgba(240,225,170,.75);transform:rotate(-3deg);}
    .ttl2{left:0;right:0;top:70px;text-align:center;font-size:30px;letter-spacing:.32em;color:#4a3b22;z-index:9;}
    .fin{left:0;right:0;bottom:64px;text-align:center;font-size:36px;color:#4a3b22;z-index:9;font-style:italic;}
    """
    specs=[('c1','D',150,300,-5,'1944 — the war lands, bandaged'),('c2','F',680,240,3,'the Iwi, oldest people of the island'),('c3','G',1210,290,-2,'the Grey Fox — never sailed')]
    inner=''
    for cid,im,x,y,rot,t in specs:
        inner += ('<div id="%s" class="card" style="left:%dpx;top:%dpx;opacity:0;"><div class="tape"></div>'
                  '<img src="assets/img/%s"><div class="t">%s</div></div>' % (cid,x,y,IMG[im],t))
    inner += '<div id="ct" class="lab ttl2">SKULL ISLAND — A PAPER TRAIL</div><div id="cfin" class="lab fin" style="opacity:0;">three lives, one impossible island</div>'
    parts=['<div class="scene clip" data-start="0" data-duration="12"><div class="paper"></div>%s</div>' % inner]
    lines=[fadein('ct',0.3,0.8,10)]
    for i,(cid,im,x,y,rot,t) in enumerate(specs):
        at=0.6+i*2.6
        lines.append('tl.fromTo("#%s",{opacity:0,y:-420,rotation:%d},{opacity:1,y:0,rotation:%d,duration:0.9,ease:"power2.out"},%s);' % (cid,rot-6,rot,f2(at)))
        lines.append('tl.to("#%s",{y:-10,rotation:%d,duration:1.4,ease:"sine.inOut",yoyo:true,repeat:1},%s);' % (cid,rot+1,f2(at+1.2)))
    lines.append(fadein('cfin',9.2,1.0,16))
    return W,H,D,css,parts,lines

# ---------------------------------------------------------------- 04 vertical reel
def b_vertical():
    W,H,D = 1080,1920,10.0
    css = BASE + """
    .hook{left:0;right:0;top:90px;text-align:center;font-size:52px;font-weight:bold;letter-spacing:.12em;color:#fff;text-shadow:0 3px 0 #000,0 6px 24px rgba(0,0,0,.7);z-index:8;}
    .bigw{left:0;right:0;bottom:300px;text-align:center;font-size:104px;font-weight:bold;color:#F2D28A;letter-spacing:.04em;text-shadow:0 4px 0 #000,0 8px 30px rgba(0,0,0,.8);z-index:8;}
    .pill{left:50%;bottom:150px;width:820px;margin-left:-410px;text-align:center;font-size:32px;color:#111;background:#F5F1E8;border-radius:999px;padding:16px 20px;z-index:8;font-weight:bold;}
    .seg{position:absolute;top:36px;height:8px;background:rgba(255,255,255,.35);border-radius:4px;z-index:9;}
    .segf{position:absolute;left:0;top:0;height:100%;width:100%;background:#F2D28A;border-radius:4px;}
    """
    words=[('E','THE GUARDIAN','One hundred feet tall. One job.'),('K','THE DEVIL','The lake was never just a lake.'),('R','THE EXILE','He is still listening.')]
    parts=[]; lines=[]
    for i,(im,w,c) in enumerate(words):
        st=i*3.33; du=3.33 if i<2 else 3.34
        sid='s%d'%(i+1)
        inner=grad()
        inner += ('<div id="%s-hook" class="lab hook">SKULL ISLAND</div>'
                  '<div id="%s-w" class="lab bigw">%s</div><div id="%s-p" class="lab pill">%s</div>'
                  % (sid,sid,w,sid,c))
        parts.append(scene(sid,im,st,du,inner))
        lines.append(P(sid,du,st,1.12,1.26))
        lines.append('tl.fromTo("#%s-w",{opacity:0,scale:1.7},{opacity:1,scale:1,duration:0.55,ease:"power3.out"},%s);' % (sid,f2(st+0.35)))
        lines.append(fadein(sid+'-p',st+0.9,0.5,22))
        lines.append(fadein(sid+'-hook',st+0.1,0.5,0))
    segs=''
    for i in range(3):
        segs += '<div class="seg" style="left:%dpx;width:300px;"><div id="seg%d" class="segf"></div></div>' % (40+i*340,i)
    parts.append('<div class="clip" data-start="0" data-duration="10" style="position:absolute;inset:0;z-index:20;">%s</div>' % segs)
    for i in range(3):
        lines.append('tl.fromTo("#seg%d",{scaleX:0,transformOrigin:"left"},{scaleX:1,duration:3.33,ease:"none"},%s);' % (i,f2(i*3.33)))
    return W,H,D,css,parts,lines

# ---------------------------------------------------------------- 05 comic book
def b_comic():
    W,H,D = 1920,1080,14.0
    css = BASE + """
    .panel{position:absolute;inset:56px;border:12px solid #0d0d0d;overflow:hidden;background:#000;}
    .halftone{position:absolute;inset:0;background-image:radial-gradient(rgba(0,0,0,.28) 2.4px,transparent 3.2px);background-size:15px 15px;z-index:4;mix-blend-mode:multiply;}
    .burst{position:absolute;width:430px;height:430px;background:#F2D28A;z-index:6;
      clip-path:polygon(50% 0%,61% 12%,76% 4%,80% 20%,96% 18%,92% 34%,100% 44%,90% 56%,99% 69%,84% 74%,86% 90%,70% 88%,66% 100%,53% 90%,38% 100%,34% 86%,17% 92%,16% 76%,0% 74%,8% 60%,0% 46%,14% 40%,8% 24%,25% 26%,28% 10%,42% 16%);}
    .burst span{position:absolute;left:0;right:0;top:165px;text-align:center;font-family:Arial;font-weight:bold;font-size:52px;color:#a51f14;}
    .capbox{position:absolute;left:96px;bottom:96px;max-width:760px;background:#fff8dc;border:6px solid #0d0d0d;padding:16px 22px;font-family:Arial;font-size:31px;font-weight:bold;color:#111;z-index:6;}
    """
    specs=[('L','ROAR!','Kong fought the devil in the shallows.'),('K','1973!','Then the lake erupted.'),('E','100 FT!','Something much bigger noticed them.'),('J','WHIRRR!','Every helicopter came down.')]
    parts=[]; lines=[]
    for i,(im,bw,ct) in enumerate(specs):
        st=i*3.5; sid='s%d'%(i+1)
        inner=('<div class="panel"><img id="%s-img" class="ph" src="assets/img/%s" style="filter:saturate(1.45) contrast(1.12);"></div>'
               '<div class="halftone"></div>'
               '<div id="%s-b" class="burst" style="right:60px;top:30px;opacity:0;"><span>%s</span></div>'
               '<div id="%s-c" class="capbox" style="opacity:0;">%s</div>' % (sid,IMG[im],sid,bw,sid,ct))
        parts.append('<div id="%s" class="scene clip" data-start="%s" data-duration="3.5">%s</div>' % (sid,f2(st),inner))
        lines.append(P(sid,3.5,st,1.08,1.2))
        lines.append('tl.fromTo("#%s-b",{opacity:0,scale:0.2,rotation:-24},{opacity:1,scale:1,rotation:-8,duration:0.45,ease:"back.out(2.2)"},%s);' % (sid,f2(st+0.7)))
        lines.append(fadein(sid+'-c',st+1.1,0.4,26))
    return W,H,D,css,parts,lines

# ---------------------------------------------------------------- 06 silent film
def b_silent():
    W,H,D = 1920,1080,14.0
    css = BASE + """
    .sfimg{filter:grayscale(1) contrast(1.28) brightness(.94);}
    .vig2{position:absolute;inset:0;background:radial-gradient(ellipse at center,transparent 42%,rgba(0,0,0,.88) 100%);z-index:7;}
    .grain{position:absolute;left:-100px;top:-100px;width:120%;height:120%;background-image:radial-gradient(rgba(255,255,255,.20) 1.4px,transparent 2px);background-size:7px 7px;opacity:.16;z-index:8;}
    .card2{position:absolute;inset:0;background:#0a0a0a;z-index:9;}
    .frame2{position:absolute;left:230px;right:230px;top:190px;bottom:190px;border:4px double #d8d2c2;}
    .it{position:absolute;left:330px;right:330px;top:400px;text-align:center;font-size:52px;line-height:1.35;color:#e8e2d2;letter-spacing:.06em;z-index:10;}
    """
    parts=[]; lines=[]
    # scene A, intertitle, scene D, intertitle, scene R
    seq=[('img','A',0,3.2,None),('card',None,3.2,2.3,'IN 1944, THE WAR<br>WASHED ASHORE.'),('img','D',5.5,3.5,None),('card',None,9.0,2.2,'TWO ENEMIES.<br>ONE ISLAND.'),('img','R',11.2,2.8,None)]
    for i,(kind,im,st,du,txt) in enumerate(seq):
        sid='s%d'%(i+1)
        if kind=='img':
            inner='<div id="%s-grain" class="grain"></div><div class="vig2"></div>' % sid
            parts.append(scene(sid,im,st,du,inner,imgcls='ph sfimg'))
            lines.append(P(sid,du,st,1.05,1.14))
            lines.append('tl.fromTo("#%s-grain",{x:-30,y:-20},{x:30,y:20,duration:0.24,ease:"steps(1)",yoyo:true,repeat:%d},%s);' % (sid,int(du/0.24),f2(st)))
            lines.append('tl.fromTo("#%s-img",{opacity:0.88},{opacity:1,duration:0.18,yoyo:true,repeat:%d},%s);' % (sid,int(du/0.36),f2(st)))
        else:
            inner='<div class="frame2"></div><div id="%s-it" class="it">%s</div>' % (sid,txt)
            parts.append('<div id="%s" class="scene clip" data-start="%s" data-duration="%s"><div class="card2"></div>%s</div>' % (sid,f2(st),f2(du),inner))
            lines.append(fadein(sid+'-it',st+0.5,0.8,0))
            lines.append(fadeout(sid+'-it',st+du-0.5,0.4))
    return W,H,D,css,parts,lines

# ---------------------------------------------------------------- 07 investigation board
def b_board():
    W,H,D = 1920,1080,14.0
    css = BASE + """
    .board{position:absolute;inset:0;background:#232620;background-image:linear-gradient(rgba(255,255,255,.05) 1px,transparent 1px),linear-gradient(90deg,rgba(255,255,255,.05) 1px,transparent 1px);background-size:64px 64px;}
    .photo{position:absolute;width:480px;background:#efe9da;padding:12px 12px 46px;box-shadow:0 18px 40px rgba(0,0,0,.55);z-index:5;}
    .photo img{width:100%;height:270px;object-fit:cover;display:block;}
    .photo .t{font-family:'Courier New',monospace;font-size:21px;color:#222;text-align:center;margin-top:10px;}
    .pin{position:absolute;left:50%;top:-12px;margin-left:-11px;width:22px;height:22px;border-radius:50%%;background:#b3231b;border:3px solid #6d130d;z-index:9;}
    .stamp{position:absolute;right:120px;bottom:110px;border:6px solid #b3231b;color:#e0483c;font-family:Arial;font-weight:bold;font-size:44px;letter-spacing:.22em;padding:14px 26px;transform:rotate(-9deg);z-index:10;opacity:0;}
    .bttl{left:0;right:0;top:56px;text-align:center;font-family:'Courier New',monospace;font-size:34px;letter-spacing:.3em;color:#e8e2d2;z-index:9;}
    """
    specs=[('p1','C',90,180,-4,'EXHIBIT 01 — THE DOSSIER'),('p2','D',700,150,3,'EXHIBIT 02 — 1944 BEACH'),('p3','M',1300,190,-2,'EXHIBIT 03 — CAVE PAINTINGS'),('p4','N',420,600,2,'EXHIBIT 04 — OUTPOST 33 (SILENT)')]
    inner='<div id="bttl" class="lab bttl">SKULL ISLAND — THE FILE</div>'
    inner += ('<svg width="1920" height="1080" viewBox="0 0 1920 1080" style="position:absolute;inset:0;z-index:7;">'
              '<path id="str1" d="M330 320 L940 290 L1540 330 L1750 700 L660 740 Z" fill="none" stroke="#d8402e" stroke-width="4" pathLength="100" style="stroke-dasharray:100 100;stroke-dashoffset:100;"/>'
              '<path id="str2" d="M940 290 L660 740" fill="none" stroke="#d8402e" stroke-width="3" pathLength="100" style="stroke-dasharray:100 100;stroke-dashoffset:100;"/></svg>')
    for cid,im,x,y,rot,t in specs:
        inner += ('<div id="%s" class="photo" style="left:%dpx;top:%dpx;opacity:0;"><div class="pin"></div>'
                  '<img src="assets/img/%s"><div class="t">%s</div></div>' % (cid,x,y,IMG[im],t))
    inner += '<div id="stamp" class="stamp">CASE OPEN</div>'
    parts=['<div class="scene clip" data-start="0" data-duration="14"><div class="board"></div>%s</div>' % inner]
    lines=[fadein('bttl',0.3,0.7,8)]
    for i,(cid,im,x,y,rot,t) in enumerate(specs):
        at=0.8+i*2.2
        lines.append('tl.fromTo("#%s",{opacity:0,y:-260,rotation:%d},{opacity:1,y:0,rotation:%d,duration:0.8,ease:"power2.out"},%s);' % (cid,rot-8,rot,f2(at)))
    lines.append('tl.to("#str1",{strokeDashoffset:0,duration:3.2,ease:"power2.inOut"},2.2);')
    lines.append('tl.to("#str2",{strokeDashoffset:0,duration:1.6,ease:"power2.inOut"},4.6);')
    lines.append('tl.fromTo("#stamp",{opacity:0,scale:2.4},{opacity:1,scale:1,duration:0.35,ease:"power4.in"},10.2);')
    lines.append('tl.to("#stamp",{opacity:1,duration:0.1},10.6);')
    return W,H,D,css,parts,lines

# ---------------------------------------------------------------- 08 breaking news
def b_news():
    W,H,D = 1920,1080,11.0
    css = BASE + """
    .live{left:56px;top:52px;background:#c4160c;color:#fff;font-weight:bold;font-size:30px;letter-spacing:.18em;padding:10px 22px;z-index:15;border-radius:4px;}
    .chy{position:absolute;left:0;bottom:96px;z-index:14;}
    .chyR{background:#c4160c;color:#fff;font-family:Arial;font-weight:bold;font-size:30px;letter-spacing:.14em;padding:12px 26px;width:480px;}
    .chyW{background:rgba(245,245,245,.96);color:#111;font-family:Arial;font-weight:bold;font-size:36px;padding:14px 26px;width:1080px;}
    .ticker{position:absolute;left:0;right:0;bottom:0;height:58px;background:#0a0a0c;z-index:14;overflow:hidden;}
    .tick{position:absolute;left:0;top:14px;white-space:nowrap;font-family:Arial;font-size:26px;color:#e8e8e8;}
    .topline{position:absolute;left:0;right:0;top:0;height:10px;background:#c4160c;z-index:15;}
    """
    ticktext = 'BREAKING: STORM OVER SKULL ISLAND INTENSIFIES &nbsp;///&nbsp; MONARCH OUTPOST 33 LOSES CONTACT &nbsp;///&nbsp; SURVEY SHIPS TURNED BACK BY PERPETUAL STORM &nbsp;///&nbsp; '
    parts=[]; lines=[]
    specs=[('B',0,3.7,'THE ISLAND THE STORM HIDES'),('J',3.7,3.7,'1973: THE AFTERNOON IT BROKE'),('O',7.4,3.6,'2024: THE DROWNING BEGINS')]
    for i,(im,st,du,hd) in enumerate(specs):
        sid='s%d'%(i+1)
        inner=grad()
        parts.append(scene(sid,im,st,du,inner))
        lines.append(P(sid,du,st,1.06,1.15))
    frame = ('<div class="topline"></div><div id="live" class="lab live">LIVE</div>'
             '<div id="chy" class="chy"><div class="chyR">SPECIAL REPORT</div><div id="chyW" class="chyW">%s</div></div>'
             '<div class="ticker"><div id="tick" class="tick">%s%s</div></div>' % (specs[0][3], ticktext, ticktext))
    # headline swaps: three stacked whites, crossfade via opacity tweens in one chyron
    frame = ('<div class="topline"></div><div id="live" class="lab live">LIVE</div>'
             '<div id="chy" class="chy"><div class="chyR">SPECIAL REPORT</div>'
             '<div id="hw1" class="chyW">THE ISLAND THE STORM HIDES</div>'
             '<div id="hw2" class="chyW" style="position:absolute;left:0;top:56px;opacity:0;">1973: THE AFTERNOON IT BROKE</div>'
             '<div id="hw3" class="chyW" style="position:absolute;left:0;top:56px;opacity:0;">2024: THE DROWNING BEGINS</div></div>'
             '<div class="ticker"><div id="tick" class="tick">%s%s</div></div>' % (ticktext, ticktext))
    parts.append('<div class="clip" data-start="0" data-duration="11" style="position:absolute;inset:0;z-index:12;">%s</div>' % frame)
    lines += ['tl.fromTo("#chy",{x:-900},{x:0,duration:0.8,ease:"power3.out"},0.5);',
              'tl.fromTo("#tick",{x:0},{x:-980,duration:11,ease:"none"},0);',
              'tl.fromTo("#live",{opacity:1},{opacity:0.25,duration:0.5,yoyo:true,repeat:19},0);',
              'tl.to("#hw1",{opacity:0,duration:0.3},3.6);',
              'tl.fromTo("#hw2",{opacity:0},{opacity:1,duration:0.3},3.75);',
              'tl.to("#hw2",{opacity:0,duration:0.3},7.3);',
              'tl.fromTo("#hw3",{opacity:0},{opacity:1,duration:0.3},7.45);']
    return W,H,D,css,parts,lines

# ---------------------------------------------------------------- 09 beat montage
def b_montage():
    W,H,D = 1920,1080,14.0
    css = BASE + """
    .flash{position:absolute;inset:0;background:#fff;opacity:0;z-index:18;}
    .mt{left:0;right:0;top:440px;text-align:center;font-size:92px;font-weight:bold;letter-spacing:.1em;color:#F2D28A;z-index:15;text-shadow:0 4px 30px #000;}
    .ken{position:absolute;inset:0;background:linear-gradient(180deg,transparent 55%,rgba(0,0,0,.55));z-index:5;}
    """
    seq=['A','E','H','I','J','K','L','M','O','Q']
    parts=[]; lines=[]
    for i,im in enumerate(seq):
        st=i*1.15; du=1.15; sid='s%d'%(i+1)
        inner='<div class="ken"></div>'
        parts.append(scene(sid,im,st,du,inner))
        lines.append('tl.fromTo("#%s-img",{scale:1.30},{scale:1.10,duration:%s,ease:"power2.out"},%s);' % (sid,f2(du+0.25),f2(st)))
    # final title over R
    parts.append(scene('send','R',11.5,2.5,'<div class="ken"></div><div id="mt" class="lab mt">ONE GUARDIAN. ONE ISLAND.</div>'))
    lines.append(P('send',2.5,11.5,1.05,1.14))
    lines.append('tl.fromTo("#mt",{opacity:0,scale:1.6,letterSpacing:"0.35em"},{opacity:1,scale:1,letterSpacing:"0.10em",duration:0.9,ease:"power3.out"},11.9);')
    parts.append('<div id="flash" class="flash clip" data-start="0" data-duration="14"></div>')
    for i in range(10):
        at=i*1.15
        lines.append('tl.fromTo("#flash",{opacity:0.55},{opacity:0,duration:0.14,ease:"power1.out"},%s);' % f2(at))
    return W,H,D,css,parts,lines

# ---------------------------------------------------------------- 10 kinetic type
def b_kinetic():
    W,H,D = 1080,1350,10.0
    css = BASE + """
    .kw{position:absolute;left:0;right:0;top:520px;text-align:center;font-family:Arial;font-weight:bold;color:#F5F1E8;z-index:8;text-shadow:0 6px 0 rgba(0,0,0,.85);}
    .kred{color:#e0483c;}
    .kgold{color:#F2D28A;}
    .side{position:absolute;left:36px;top:30%;font-family:Arial;font-size:24px;letter-spacing:.5em;color:#F2D28A;z-index:9;writing-mode:vertical-rl;}
    """
    words=[('SKULL',150,'#F5F1E8'),('ISLAND',150,'#F5F1E8'),('1973',190,'#e0483c'),('IT BROKE',140,'#F5F1E8'),('THE LOST WORLD',84,'#F2D28A')]
    parts=[]; lines=[]
    inner=''
    for i,(w,sz,col) in enumerate(words):
        inner += '<div id="kw%d" class="kw" style="font-size:%dpx;color:%s;opacity:0;">%s</div>' % (i,sz,col,w)
    inner += '<div id="kside" class="side">MYTHIC ARCHIVES</div>'
    parts.append('<div class="scene clip" data-start="0" data-duration="10"><img id="bg-img" class="ph" src="assets/img/%s" style="filter:brightness(.62) saturate(1.1);">%s%s</div>' % (IMG['E'], grad(), inner))
    lines.append('tl.fromTo("#bg-img",{scale:1.05},{scale:1.22,duration:10,ease:"none"},0);')
    lines.append('tl.fromTo("#kside",{opacity:0},{opacity:1,duration:1},0.4);')
    for i,(w,sz,col) in enumerate(words):
        at=i*2.0
        lines.append('tl.fromTo("#kw%d",{opacity:0,y:120,scale:0.7},{opacity:1,y:0,scale:1,duration:0.5,ease:"power4.out"},%s);' % (i,f2(at)))
        if i<4:
            lines.append('tl.to("#kw%d",{opacity:0,y:-90,duration:0.35,ease:"power3.in"},%s);' % (i,f2(at+1.65)))
    return W,H,D,css,parts,lines

# ---------------------------------------------------------------- 11 motion graphic
def b_motion():
    W,H,D = 1920,1080,11.0
    css = BASE + """
    .bgmg{position:absolute;inset:0;background:#0c1220;background-image:linear-gradient(rgba(120,160,255,.07) 1px,transparent 1px),linear-gradient(90deg,rgba(120,160,255,.07) 1px,transparent 1px);background-size:80px 80px;}
    .wipe{position:absolute;top:0;bottom:0;background:#132238;z-index:2;}
    .stat{position:absolute;width:440px;background:#101a2c;border-top:6px solid #C59A45;padding:30px 34px;z-index:5;}
    .stat .n{font-family:Arial;font-weight:bold;font-size:84px;color:#F2D28A;}
    .stat .t{font-family:Arial;font-size:26px;color:#cfe0f2;letter-spacing:.14em;margin-top:8px;}
    .bar{height:14px;background:#26456e;margin-top:20px;position:relative;}
    .barf{position:absolute;left:0;top:0;height:100%;background:#4f9dd8;}
    .mttl{left:0;right:0;top:80px;text-align:center;font-family:Arial;font-weight:bold;font-size:40px;letter-spacing:.3em;color:#F5F1E8;z-index:6;}
    """
    stats=[('1973','THE EXPEDITION',0.72),('100 FT','THE GUARDIAN',0.88),('30 YRS','MARLOW WAITED',0.55)]
    inner='<div class="bgmg"></div>'
    for i in range(3):
        inner += '<div id="wipe%d" class="wipe" style="left:%dpx;width:640px;"></div>' % (i,i*640)
    inner += '<div id="mttl" class="lab mttl">SKULL ISLAND — BY THE NUMBERS</div>'
    for i,(n,t,bf) in enumerate(stats):
        x=110+i*580
        inner += ('<div id="st%d" class="stat" style="left:%dpx;top:330px;opacity:0;">'
                  '<div class="n">%s</div><div class="t">%s</div>'
                  '<div class="bar"><div id="bf%d" class="barf"></div></div></div>' % (i,x,n,t,i))
    inner += ('<svg width="340" height="340" viewBox="0 0 340 340" style="position:absolute;right:120px;top:640px;z-index:5;">'
              '<circle cx="170" cy="170" r="130" fill="none" stroke="#4f9dd8" stroke-width="5" pathLength="100" style="stroke-dasharray:100 100;stroke-dashoffset:100;" id="mgc"/>'
              '<circle cx="170" cy="170" r="14" fill="#C59A45"/></svg>')
    inner += '<div id="msrc" class="lab" style="left:0;right:0;bottom:52px;text-align:center;font-family:Arial;font-size:22px;color:#7d93ad;z-index:6;">FILM CANON 2017–2021 · SAMPLE GRAPHIC</div>'
    parts=['<div class="scene clip" data-start="0" data-duration="11">%s</div>' % inner]
    lines=[fadein('mttl',0.4,0.8,14)]
    for i in range(3):
        lines.append('tl.fromTo("#wipe%d",{scaleX:0,transformOrigin:"left"},{scaleX:1,duration:0.6,ease:"power3.inOut"},%s);' % (i,f2(0.6+i*0.35)))
    for i,(n,t,bf) in enumerate(stats):
        at=1.8+i*1.6
        lines.append('tl.fromTo("#st%d",{opacity:0,y:70},{opacity:1,y:0,duration:0.7,ease:"power3.out"},%s);' % (i,f2(at)))
        lines.append('tl.fromTo("#bf%d",{scaleX:0,transformOrigin:"left"},{scaleX:%s,duration:1.0,ease:"power2.out"},%s);' % (i,bf,f2(at+0.3)))
    lines.append('tl.to("#mgc",{strokeDashoffset:0,duration:1.6,ease:"power2.inOut"},6.4);')
    lines.append(fadein('msrc',8.4,0.8,10))
    return W,H,D,css,parts,lines

# ---------------------------------------------------------------- 12 3d gallery
def b_gallery():
    W,H,D = 1920,1080,13.0
    css = BASE + """
    .stage{position:absolute;inset:0;background:radial-gradient(1000px 600px at 50% 40%,#2a2118,#0B0D12 75%);perspective:1300px;overflow:hidden;}
    .wall{position:absolute;left:50%%;top:120px;width:1560px;margin-left:-780px;display:flex;flex-wrap:wrap;gap:34px;transform-style:preserve-3d;}
    .fr{width:492px;background:#171310;padding:14px;border:3px solid #C59A45;box-shadow:0 30px 60px rgba(0,0,0,.7);}
    .fr img{width:100%;height:258px;object-fit:cover;display:block;filter:saturate(1.05);}
    .spot{position:absolute;top:-20%%;bottom:-20%%;width:420px;background:linear-gradient(100deg,transparent,rgba(255,226,170,.10),transparent);z-index:6;}
    .gttl{left:0;right:0;bottom:56px;text-align:center;font-size:34px;letter-spacing:.34em;color:#F2D28A;z-index:8;}
    """
    imgs=['A','E','K','M','Q','R']
    frames=''
    for i,im in enumerate(imgs):
        frames += '<div class="fr" id="fr%d"><img src="assets/img/%s"></div>' % (i,IMG[im])
    inner=('<div class="stage"><div id="wall" class="wall">%s</div></div>'
           '<div id="spot" class="spot"></div>%s'
           '<div id="gttl" class="lab gttl">THE LOST WORLD — A GALLERY</div>' % (frames, grad()))
    parts=['<div class="scene clip" data-start="0" data-duration="13">%s</div>' % inner]
    lines=['tl.fromTo("#wall",{rotationY:-24,rotationX:5,x:-260,scale:0.94},{rotationY:-13,rotationX:2,x:180,scale:1.04,duration:13,ease:"sine.inOut"},0);',
           'tl.fromTo("#spot",{x:-500},{x:2100,duration:6,ease:"power1.inOut"},1.0);',
           fadein('gttl',1.2,1.2,16)]
    for i in range(len(imgs)):
        lines.append('tl.fromTo("#fr%d",{opacity:0},{opacity:1,duration:0.8},%s);' % (i,f2(0.4+i*0.5)))
    return W,H,D,css,parts,lines

# ---------------------------------------------------------------- 13 watercolour storybook
def b_story():
    W,H,D = 1920,1080,13.0
    css = BASE + """
    .desk{position:absolute;inset:0;background:#e9dfc9;background-image:radial-gradient(rgba(120,95,55,.14) 1.2px,transparent 1.8px);background-size:22px 22px;}
    .page{position:absolute;left:170px;right:170px;top:80px;bottom:80px;background:#fdfaf2;box-shadow:0 24px 60px rgba(80,60,30,.35);overflow:hidden;}
    .page img{filter:sepia(.32) saturate(.82) brightness(1.06) contrast(.96);}
    .soft{position:absolute;inset:0;background:radial-gradient(ellipse at center,transparent 55%,rgba(253,250,242,.85) 100%%);z-index:6;}
    .story{position:absolute;left:210px;right:210px;bottom:120px;text-align:center;font-style:italic;font-size:37px;color:#4a3b28;z-index:8;}
    .pnum{position:absolute;right:220px;bottom:96px;font-size:24px;color:#8a764f;z-index:8;}
    .sttl{left:0;right:0;top:60px;text-align:center;font-size:27px;letter-spacing:.3em;color:#6d5836;z-index:9;}
    """
    lines_txt=['Once, a storm drew a circle around a lost world...','...where an old people kept faith with their guardian.','High on the walls, hunters painted the monsters they feared.','And deep below, the door to another world waited.']
    specs=[('B',0),('F',3.25),('M',6.5),('Q',9.75)]
    parts=[]; lines=[]
    for i,(im,st) in enumerate(specs):
        sid='s%d'%(i+1)
        inner=('<div class="desk"></div><div class="page"><img id="%s-img" class="ph" src="assets/img/%s"></div>'
               '<div class="soft"></div><div id="%s-t" class="story">%s</div><div class="pnum">— %d —</div>'
               % (sid,IMG[im],sid,lines_txt[i],i+1))
        parts.append('<div id="%s" class="scene clip" data-start="%s" data-duration="3.25">%s</div>' % (sid,f2(st),inner))
        lines.append(P(sid,3.25,st,1.05,1.12))
        lines.append(fadein(sid+'-t',st+0.7,1.0,14))
    parts.append('<div id="sttl" class="lab sttl clip" data-start="0" data-duration="13">SKULL ISLAND — A STORYBOOK</div>')
    lines.append(fadein('sttl',0.4,1.0,10))
    return W,H,D,css,parts,lines

# ---------------------------------------------------------------- 14 quiz short
def b_quiz():
    W,H,D = 1080,1920,9.0
    css = BASE + """
    .qcard{position:absolute;left:60px;right:60px;top:110px;background:#F5F1E8;border-radius:24px;padding:34px 40px;z-index:8;box-shadow:0 16px 40px rgba(0,0,0,.5);}
    .qcard .q{font-family:Arial;font-weight:bold;font-size:46px;color:#141414;text-align:center;line-height:1.2;}
    .qimg{position:absolute;left:60px;right:60px;top:380px;height:640px;border-radius:24px;overflow:hidden;border:6px solid #F5F1E8;z-index:5;}
    .opt{position:absolute;left:60px;right:60px;background:rgba(10,12,16,.82);border:3px solid #F2D28A;border-radius:18px;padding:26px 32px;font-family:Arial;font-weight:bold;font-size:36px;color:#F5F1E8;z-index:8;}
    .cd{position:absolute;left:60px;right:60px;top:330px;height:12px;background:rgba(255,255,255,.25);border-radius:6px;z-index:9;overflow:hidden;}
    .cdf{height:100%%;width:100%%;background:#e0483c;}
    .win{position:absolute;left:60px;right:60px;bottom:120px;background:#2e7d46;color:#fff;font-family:Arial;font-weight:bold;font-size:40px;text-align:center;border-radius:18px;padding:28px;z-index:10;opacity:0;}
    """
    opts=[('A','Nothing changed',1100),('B','The charges woke the island',1240),('C','Kong left forever',1380)]
    inner=('<div id="qcard" class="qcard"><div class="q">WHAT HAPPENED<br>IN 1973?</div></div>'
           '<div class="qimg"><img id="q-img" class="ph" src="assets/img/%s"></div>'
           '<div class="cd"><div id="cdf" class="cdf"></div></div>' % IMG['E'])
    for L,t,y in opts:
        inner += '<div id="opt%s" class="opt" style="top:%dpx;opacity:0;">%s &nbsp;%s</div>' % (L,y,L,t)
    inner += '<div id="win" class="win">CORRECT — THE BELL RANG</div>'
    parts=['<div class="scene clip" data-start="0" data-duration="9">%s%s</div>' % (grad(),inner)]
    lines=['tl.fromTo("#q-img",{scale:1.08},{scale:1.18,duration:9,ease:"none"},0);',
           'tl.fromTo("#qcard",{opacity:0,y:-60},{opacity:1,y:0,duration:0.6,ease:"back.out(1.6)"},0.2);',
           'tl.fromTo("#cdf",{scaleX:1,transformOrigin:"left"},{scaleX:0,duration:5.2,ease:"none"},0.9);']
    for L,t,y in opts:
        lines.append(fadein('opt'+L,1.2+opts.index((L,t,y))*0.7,0.45,26))
    lines.append('tl.fromTo("#optB",{backgroundColor:"rgba(10,12,16,.82)"},{backgroundColor:"#2e7d46",duration:0.4},6.3);')
    lines.append('tl.fromTo("#win",{opacity:0,y:40},{opacity:1,y:0,duration:0.5,ease:"back.out(1.8)"},6.6);')
    return W,H,D,css,parts,lines

# ---------------------------------------------------------------- 15 edit breakdown
def b_breakdown():
    W,H,D = 1920,1080,16.0
    css = BASE + """
    .half{position:absolute;top:0;bottom:190px;overflow:hidden;}
    .half img{position:absolute;inset:0;width:100%%;height:100%%;object-fit:cover;}
    .div{position:absolute;left:958px;top:0;bottom:190px;width:4px;background:#F2D28A;z-index:8;}
    .tag{position:absolute;top:36px;font-family:'Courier New',monospace;font-weight:bold;font-size:26px;background:#000;color:#F2D28A;padding:8px 16px;z-index:9;}
    .tl2{position:absolute;left:0;right:0;bottom:0;height:190px;background:#101216;border-top:3px solid #333;z-index:10;}
    .ticks{position:absolute;left:60px;right:60px;top:44px;height:44px;background-image:repeating-linear-gradient(90deg,#555 0 2px,transparent 2px 46px);border-bottom:2px solid #777;}
    .play{position:absolute;top:20px;width:4px;height:150px;background:#e0483c;z-index:5;}
    .tc{position:absolute;right:60px;top:14px;font-family:'Courier New',monospace;font-size:34px;color:#F5F1E8;z-index:6;}
    .tllab{position:absolute;left:60px;top:14px;font-family:'Courier New',monospace;font-size:24px;color:#9ab;z-index:6;}
    .grid3{position:absolute;inset:0;z-index:7;background-image:linear-gradient(90deg,transparent 33.3%%,rgba(242,210,138,.4) 33.3%%,rgba(242,210,138,.4) 33.6%%,transparent 33.6%%,transparent 66.6%%,rgba(242,210,138,.4) 66.6%%,rgba(242,210,138,.4) 66.9%%,transparent 66.9%%),linear-gradient(0deg,transparent 33.3%%,rgba(242,210,138,.4) 33.3%%,rgba(242,210,138,.4) 33.6%%,transparent 33.6%%,transparent 66.6%%,rgba(242,210,138,.4) 66.6%%,rgba(242,210,138,.4) 66.9%%,transparent 66.9%%);}
    .focus{position:absolute;width:360px;height:240px;border:5px solid #e0483c;z-index:8;}
    .focus:before{content:'';position:absolute;left:50%%;top:-14px;width:2px;height:26px;background:#e0483c;}
    """
    # part 1 split screen
    inner1=('<div id="h1" class="half" style="left:0;width:960px;"><img id="h1-img" src="assets/img/%s"></div>'
            '<div id="h2" class="half" style="left:960px;width:960px;"><img id="h2-img" src="assets/img/%s"></div>'
            '<div class="div"></div>'
            '<div class="tag" style="left:36px;">A-CAM · PUSH-IN</div><div class="tag" style="right:36px;">B-CAM · DETAIL</div>' % (IMG['E'],IMG['K']))
    p1='<div class="scene clip" data-start="0" data-duration="8">%s</div>' % inner1
    # part 2 single + grid + focus
    inner2=('<img id="s2-img" class="ph" src="assets/img/%s" style="bottom:190px;">'
            '<div class="grid3" style="bottom:190px;"></div>'
            '<div id="focus" class="focus" style="left:200px;top:160px;"></div>'
            '<div class="tag" style="left:36px;">SCENE 02 · RULE-OF-THIRDS</div><div class="tag" style="right:36px;">FOCUS TRACK →</div>' % IMG['L'])
    p2='<div class="scene clip" data-start="8" data-duration="8">%s</div>' % inner2
    frame=('<div class="tl2"><div class="tllab">EDIT BREAKDOWN — MA-J106 · TIMELINE</div><div class="tc">00:00:00:00</div>'
           '<div class="ticks"></div><div id="play" class="play"></div></div>')
    parts=[p1,p2,'<div class="clip" data-start="0" data-duration="16" style="position:absolute;inset:0;">%s</div>' % frame]
    lines=['tl.fromTo("#h1-img",{scale:1.1},{scale:1.24,duration:8,ease:"none"},0);',
           'tl.fromTo("#h2-img",{scale:1.24,xPercent:3},{scale:1.08,xPercent:-2,duration:8,ease:"none"},0);',
           'tl.fromTo("#s2-img",{scale:1.05},{scale:1.16,duration:8,ease:"none"},8);',
           'tl.fromTo("#focus",{x:0,y:0},{x:1060,y:330,duration:5.5,ease:"sine.inOut"},8.6);',
           'tl.fromTo("#play",{x:60},{x:1740,duration:16,ease:"none"},0);']
    return W,H,D,css,parts,lines

# ---------------------------------------------------------------- 16 scifi HUD
def b_hud():
    W,H,D = 1920,1080,12.0
    css = BASE + """
    .hudimg{filter:brightness(.72) saturate(1.05) hue-rotate(8deg);}
    .gridov{position:absolute;inset:0;background-image:linear-gradient(rgba(80,220,255,.10) 1px,transparent 1px),linear-gradient(90deg,rgba(80,220,255,.10) 1px,transparent 1px);background-size:96px 96px;z-index:5;}
    .scan{position:absolute;left:0;right:0;height:90px;background:linear-gradient(180deg,transparent,rgba(110,235,255,.28),transparent);z-index:6;}
    .cor{position:absolute;width:90px;height:90px;border:5px solid #7ce8ff;z-index:7;}
    .data{font-family:'Courier New',monospace;color:#9fefff;font-size:27px;line-height:1.55;z-index:8;text-shadow:0 0 12px rgba(80,220,255,.6);}
    .ret{position:absolute;width:300px;height:300px;border:4px dashed #7ce8ff;border-radius:50%%;z-index:7;}
    .ht{left:0;right:0;top:44px;text-align:center;font-family:'Courier New',monospace;font-size:30px;letter-spacing:.4em;color:#9fefff;z-index:9;}
    """
    specs=[('O','TARGET: SKULL ISLAND','STORM CELL: PERMANENT','SIGNAL: DEGRADING'),('Q','DEPTH: HOLLOW EARTH','ACCESS: GUARDIAN PRESENT','ROUTE: DESCENT'),('P','CONTAINMENT: DOME 01','SUBJECT: EXILE','STATUS: LISTENING')]
    parts=[]; lines=[]
    for i,(im,l1,l2,l3) in enumerate(specs):
        st=i*4.0; sid='s%d'%(i+1)
        corners=''
        for cls,pos in [('tl','left:36px;top:36px;border-right:none;border-bottom:none;'),('tr','right:36px;top:36px;border-left:none;border-bottom:none;'),('bl','left:36px;bottom:36px;border-right:none;border-top:none;'),('br','right:36px;bottom:36px;border-left:none;border-top:none;')]:
            corners += '<div class="cor" style="%s"></div>' % pos
        inner=('<div class="gridov"></div>%s%s'
               '<div id="%s-ret" class="ret" style="right:180px;top:330px;"></div>'
               '<div id="%s-d1" class="lab data" style="left:70px;top:300px;">%s<br>%s<br>%s</div>'
               '<div id="%s-d2" class="lab data" style="left:70px;bottom:110px;font-size:22px;">LAT — · LON — · AUTO-SCAN</div>'
               % (corners, grad('background:linear-gradient(90deg,rgba(0,40,55,.55),transparent 55%);'), sid, sid, l1,l2,l3, sid))
        parts.append(scene(sid,im,st,4.0,inner,imgcls='ph hudimg'))
        lines.append(P(sid,4.0,st,1.08,1.18))
        lines.append('tl.fromTo("#%s-ret",{rotation:0},{rotation:180,duration:4,ease:"none"},%s);' % (sid,f2(st)))
        lines.append(fadein(sid+'-d1',st+0.4,0.5,10))
        lines.append(fadein(sid+'-d2',st+1.2,0.5,10))
    parts.append('<div id="scan" class="scan clip" data-start="0" data-duration="12" style="z-index:6;"></div>')
    parts.append('<div id="ht" class="lab ht clip" data-start="0" data-duration="12">MYTHIC ARCHIVES // FIELD SCAN</div>')
    lines.append('tl.fromTo("#scan",{y:-120},{y:1180,duration:3.0,ease:"sine.inOut",yoyo:true,repeat:3},0);')
    return W,H,D,css,parts,lines

BUILDERS = [
 ('01_cinematic_trailer', b_trailer), ('02_depth_documentary', b_depth), ('03_paper_collage', b_collage),
 ('04_vertical_reel', b_vertical), ('05_comic_book', b_comic), ('06_silent_film', b_silent),
 ('07_investigation_board', b_board), ('08_breaking_news', b_news), ('09_beat_cut_montage', b_montage),
 ('10_kinetic_type', b_kinetic), ('11_motion_graphic', b_motion), ('12_3d_gallery', b_gallery),
 ('13_watercolour_storybook', b_story), ('14_quiz_short', b_quiz), ('15_edit_breakdown', b_breakdown),
 ('16_scifi_scan_hud', b_hud),
]

def used_images(parts_html):
    used=set()
    for k,v in IMG.items():
        if ('assets/img/'+v) in parts_html: used.add(v)
    return used

def main():
    if not os.path.exists(GSAP):
        sys.exit('GSAP missing at '+GSAP)
    only = sys.argv[1:] or None
    base = os.path.join(ROOT,'projects')
    for slug, fn in BUILDERS:
        if only and slug not in only: continue
        W,H,D,css,parts,lines = fn()
        css = css.replace('%%','%')
        html_parts = NL.join(parts)
        pdir = os.path.join(base, slug)
        idir = os.path.join(pdir,'assets','img')
        os.makedirs(os.path.join(pdir,'assets'), exist_ok=True); os.makedirs(idir, exist_ok=True)
        shutil.copy(GSAP, os.path.join(pdir,'assets','gsap.min.js'))
        for v in used_images(html_parts):
            src=os.path.join(IMGDIR,v)
            if not os.path.exists(src): sys.exit('MISSING '+src)
            shutil.copy(src, os.path.join(idir,v))
        script = ('<script>' + NL + 'const tl = gsap.timeline({ paused: true });' + NL
                  + NL.join(lines) + NL + 'window.__timelines["main"] = tl;' + NL + '</'+'script>')
        doc = ("<!doctype html>\n<html>\n<head><meta charset=\"utf-8\"><script src=\"assets/gsap.min.js\"></script>\n"
               "<style>" + css + "</style></head>\n<body>\n"
               '<div id="root" data-composition-id="main" data-start="0" data-duration="' + f2(D) + '" data-width="' + str(W) + '" data-height="' + str(H) + '">\n'
               + html_parts + "\n</div>\n" + script + "\n</body>\n</html>\n")
        open(os.path.join(pdir,'index.html'),'w').write(doc)
        print(slug, W, 'x', H, 'dur', D, 'scenes?', len(parts))

if __name__=='__main__':
    main()
