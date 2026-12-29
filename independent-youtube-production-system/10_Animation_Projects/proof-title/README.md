# Proof Title Render — reproduce recipe (verified 2026-12-29)

A 4-second channel title card (`THE MYTHIC ARCHIVES`) composed in HyperFrames and rendered
to 1920×1080 30 fps H.264 MP4 inside this sandbox. Output:
`../../12_Quality_Control/proof-title.mp4` (+ frame `proof-frame.jpg`).

## Why the recipe looks like this
Sandbox egress allows npm/PyPI/GitHub only. The stock template loads GSAP from a CDN and
downloads Chrome from Google — both blocked. Verified workaround: vendor everything from npm.

## Steps
```bash
# 1) media tools from npm
mkdir -p /tmp/ffbin/bin && cd /tmp/ffbin
npm init -y && npm i @ffmpeg-installer/ffmpeg @ffprobe-installer/ffprobe @sparticuz/chromium
ln -sf $PWD/node_modules/@ffmpeg-installer/linux-x64/ffmpeg /tmp/ffbin/bin/ffmpeg
ln -sf $PWD/node_modules/@ffprobe-installer/linux-x64/ffprobe /tmp/ffbin/bin/ffprobe

# 2) Chromium + its shared libraries (sparticuz ships stock libs compressed)
node -e "const c=require('@sparticuz/chromium');(c.default||c).executablePath().then(p=>console.log(p))"
#    -> /tmp/chromium
node -e "const fs=require('fs'),z=require('zlib');fs.writeFileSync('/tmp/al2023.tar',z.brotliDecompressSync(fs.readFileSync('node_modules/@sparticuz/chromium/bin/al2023.tar.br')))"
python3 -c "import tarfile;tarfile.open('/tmp/al2023.tar').extractall('/tmp/al2023x')"

# 3) project deps (local GSAP, no CDN)
cd <this proof-title dir> && npm init -y && npm i gsap@3.15.0
mkdir -p assets && cp node_modules/gsap/dist/gsap.min.js assets/

# 4) check + render
export PATH=/tmp/ffbin/bin:$PATH LD_LIBRARY_PATH=/tmp/al2023x/lib HYPERFRAMES_BROWSER_PATH=/tmp/chromium
npx -y hyperframes check --json     # verified: 0 errors, 0 warnings
npx -y hyperframes render . -o proof.mp4
ffprobe -v error -show_entries format=duration,size -show_entries stream=codec_name,width,height,r_frame_rate proof.mp4
```
Verified result: `proof.mp4` 529,160 bytes · h264 · 1920×1080 · 30/1 fps · 4.000 s ·
rendered in 11.4 s via screenshot capture (software GL; BeginFrame needs the real
chrome-headless-shell, downloadable only where egress allows).

## Notes for production scenes
- `assets/gsap.min.js` must be present in every composition root (local reference).
- Fonts: vendor licensed files into `assets/fonts/` + `@font-face`; system fallback only
  for proofs (DejaVu here).
- Long films: render per scene, concat losslessly, seam-check (Maps doc §21).
- /tmp artifacts (chromium, libs, npm caches) are **not** persisted across sessions;
  re-run steps 1–2 each fresh sandbox. This README is the durable recipe.
