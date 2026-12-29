# Scene Spec / Storyboard Template (HyperFrames)
Distilled from owner Maps Follow-ups doctrine. One scene = one HyperFrames
sub-composition. No scene is a still image with a zoom.

## Scene Spec fields
- Scene ID / Job / Chapter / Beat refs / Narration span (start–end words)
- **Type:** MAP · DOC (text/documents) · OBJECT · HYBRID (chain) · ENV (environment) · TYPE (kinetic type) · GRAPHIC (chart/tree/timeline)
- **IN-STATE:** camera pos/scale, light, palette at entry · **OUT-STATE:** at exit
- **Chain link:** shared shape / motion direction / word that hands to next scene
- **Layers (≥2 always moving):** FG parallax · subject · BG plate · atmosphere (smoke/dust/rain/embers/energy) · light sweep · film grain
- **Timeline beats:** t=0.0 orient (where/what/when) → reveals synced to narration →
  payoff frame (route completes / quote isolates / seal lands)
- **Anchors:** anchor word per reveal; visual lands −0.2 s … +0.3 s of anchor; extract
  frames at anchors for QC. Timing from measured narration clip durations.
- **Camera:** dolly/push/track/orbit/parallax/rack-focus — purpose stated; never two
  identical zoom moves back-to-back without narrative reason.
- **Transition out:** match cut · dissolve · mask reveal · atmosphere wipe · whip ·
  focus pull · light transition · map-to-landscape — logged; same transition ≤2× per 3 scenes.
- **Text:** on-screen strings verbatim, font, size floors (titular ≥30 px @1080p,
  captions ≥24 px), safe areas (critical text inside 90%×90%, captions inside 80% title-safe), reading time ≥ sentence rule.
- **SFX cue sheet:** time · sound · layer · level (peaks ≤ −3 dBFS; hits −18…−12) ·
  license/source · visible-event justification. Sparse & motivated only.
- **Authenticity label:** PRIMARY plate / reconstruction / dramatization / AI illustration —
  recorded in Asset Log; on-screen where deception is possible.

## Engine notes
- **MAP:** vector skeleton → styled plate → ≥6 registration control points → code overlays
  in plate coordinates (routes follow terrain/sea, never straight lines through oceans) →
  animate along narration anchors; uncertainty visible where sources disagree.
- **DOC:** blank plate with clear writing area → surface quad/homography → period type →
  ink integration (opacity/blend/bleed); plate itself must contain no readable text
  (verify by OCR); decorative illegible text must look unmistakably decorative.
- **OBJECT:** hero on clean backdrop → matte (inspect edges @200%) → decompose layers +
  pivots → depth map for 2.5D parallax → grounded shadow/AO contact layer.
- **HYBRID/CHAIN:** in/out states must match; handoff is a true visual link, not a fade.
- **Living hold:** held frames get slow drift (0.5–2% scale/s) or atmosphere motion;
  QC flags any 1.0 s window with ~zero luminance change (motion test) and freeze/black
  via ffmpeg freezedetect/blackdetect.

## Render/QC per scene (before assembly)
ffprobe specs · frame extraction at start/mid/end/anchors/payoff · OCR of readable-text
frames vs spec text (exact match) · label-collision + contrast + safe-area checks ·
segment render (scene-level) → lossless concat · seam check · loudness/peak log ·
determinism spot-check (re-render 2 s excerpt). Score SQI per scene; gate ≥90 with no
criterion <80% (owner-adopted strict rule) before film assembly.
