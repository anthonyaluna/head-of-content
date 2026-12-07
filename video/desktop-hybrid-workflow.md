# Coastline Desktop Hybrid Video Workflow

**Setup:** macOS/Windows + DaVinci Resolve / Premiere Pro / CapCut · HyperFrames 0.10.15 · Spec: `video/brand/design.json` (v1.5.0) + `video/brand/frame.md`

```mermaid
flowchart LR
  A["Script (approved, exact text)"] --> B["Antigravity agent<br/>writes HyperFrames HTML"]
  B --> C["hyperframes check<br/>--safe-zone reels/tiktok/shorts/standard --strict"]
  C --> D["hyperframes snapshot --review<br/>& Studio preview"]
  D --> E1["Reel / YouTube MP4<br/>(graphic video)"]
  D --> E2["Overlay MOV ProRes 4444<br/>(16:9 or 9:16 alpha)"]
  E2 --> F["NLE: DaVinci / Premiere / CapCut<br/>over talking-head footage"]
  E1 --> G["content-qa-gate"]
  F --> G
  G --> H["Publish"]
```

## 1. One-time install (about 15 min)

```bash
# Homebrew (skip if installed): https://brew.sh
brew install node@22 ffmpeg yt-dlp
node -v          # must be >= 22.19
ffmpeg -version  # any 6.x/7.x/8.x

# Turn off HyperFrames telemetry for every project
echo 'export HYPERFRAMES_NO_TELEMETRY=1' >> ~/.zshrc && source ~/.zshrc

# Verify the environment (Chrome is used for rendering)
npx --yes hyperframes@0.10.15 doctor
```

- **HyperFrames Studio** (optional desktop app). `npx --yes hyperframes@0.10.15 open` from a project folder opens it. The browser preview works without it: `npx --yes hyperframes@0.10.15 preview`.
- **Antigravity Desktop**: open the `coastline-video/` folder (below) as a workspace. The HyperFrames skills are installed by you, not by the agent: `npx --yes hyperframes@0.10.15 skills update` (back up any pre-existing Codex `figma` skill before running).

### Verify fonts before the first render on each machine

HyperFrames 0.10.15 resolves Oswald and Montserrat by family name. Use its bundled faces when available. For an editor or renderer missing either family, install [Oswald](https://fonts.google.com/specimen/Oswald) Bold (700) and [Montserrat](https://fonts.google.com/specimen/Montserrat) Medium through Black (500–900) for the current user, then restart the editor. Keep font files outside Git. FFmpeg needs its own static Montserrat ExtraBold face as described in Mode B.

1. Preview a PME episode and a Coastline episode. The default check alone only exercises Coastline. Inspect a visible title (`.title` or `.lt-name`) in Chrome DevTools under **Computed → Rendered Fonts**. Verify Oswald Bold (700) on PME and Montserrat Black (900) on Coastline. Check a Reel chip for Montserrat ExtraBold (800).
2. Confirm the rendered family and weight, since a declared CSS font stack can still fall back. If the face is missing, install the fonts above and repeat the preview and strict checks before delivery. Compare the rendered frame with the preview, especially the longest headline and role.

## 2. Folder layout

Templates and the brand spec live in this repo. Footage, logos and renders stay outside git.

```
~/Coastline/
├── head-of-content/                 # git repo
│   └── video/
│       ├── brand/                   # design.json, frame.md, design.md
│       └── templates/
│           ├── reel-data/           # 9:16 data Reel (12s Mode A loop, Coastline or PME)
│           ├── overlay-lower-third/ # 16:9 transparent lower third + stat card (80% title-safe)
│           ├── overlay-vertical/    # 9:16 transparent talking-head overlay (two-band safe)
│           └── youtube-longform/    # 16:9 YouTube chapter, callout & end-screen pack
└── coastline-video/                 # NOT in git
    ├── logos/                       # Official_White..svg (dark) & Official SA.svg (light)
    ├── episodes/2026-12-xx-<slug>/
    │   ├── script.md                # approved exact text
    │   ├── episode.json             # template variables built from script.md
    │   ├── footage/
    │   └── renders/
    └── research/                    # yt-dlp outputs
```

Copy the logos into each template's `assets/` folder once (`Official_White..svg` as `coastline_logo.svg` for dark mode, `Official SA.svg` as `coastline_logo_light.svg` for light mode). That folder is gitignored.

## 3. Agent prompt pattern (prevents invented copy)

> Using `video/brand/frame.md` and `video/brand/design.json`, fill `episode.json` for the `reel-data` template from `script.md`.
> **Render exact script text only. Add no other words, taglines, CTAs or numbers.**
> Any number not marked Verified must show "Illustrative figures".
> Then run `npx --yes hyperframes@0.10.15 check --safe-zone tiktok --strict` (plus `reels` and `shorts`) and `snapshot --review` before you reply.

## 4. Verify & Render (`hyperframes@0.10.15`)

Each template includes an `index.motion.json` (`"version": 1`) assertion manifest (`appearsBy`, `before`, `staysInFrame`, `keepsMoving`) validated automatically by `hyperframes check`.

```bash
# 1. 9:16 Data Reel (12s Mode A loop; universal two-band safe zone)
cd ~/Coastline/head-of-content/video/templates/reel-data
npx --yes hyperframes@0.10.15 lint
npx --yes hyperframes@0.10.15 check --safe-zone reels --strict
npx --yes hyperframes@0.10.15 check --safe-zone tiktok --strict
npx --yes hyperframes@0.10.15 check --safe-zone shorts --strict
npx --yes hyperframes@0.10.15 check --craft --contrast
npx --yes hyperframes@0.10.15 snapshot --review
npx --yes hyperframes@0.10.15 render --quality delivery \
  --variables-file ~/Coastline/coastline-video/episodes/<slug>/episode.json \
  -o ~/Coastline/coastline-video/episodes/<slug>/renders/reel.mp4

# 2. 16:9 Transparent Talking-Head Overlay (80% title-safe)
cd ../overlay-lower-third
npx --yes hyperframes@0.10.15 lint
npx --yes hyperframes@0.10.15 check --safe-zone standard --strict
npx --yes hyperframes@0.10.15 render --format mov  --variables-file episodes/anthony-coastline.json -o renders/lt.mov    # ProRes 4444 + alpha
npx --yes hyperframes@0.10.15 render --format webm --variables-file episodes/anthony-coastline.json -o renders/lt.webm   # VP9 + alpha

# 3. 9:16 Transparent Vertical Talking-Head Overlay (two-band safe)
cd ../overlay-vertical
npx --yes hyperframes@0.10.15 lint
npx --yes hyperframes@0.10.15 check --safe-zone reels --strict
npx --yes hyperframes@0.10.15 check --safe-zone tiktok --strict
npx --yes hyperframes@0.10.15 check --safe-zone shorts --strict
npx --yes hyperframes@0.10.15 render --format mov  --variables-file episodes/anthony-coastline.json -o renders/lt-vertical.mov
npx --yes hyperframes@0.10.15 render --format webm --variables-file episodes/anthony-coastline.json -o renders/lt-vertical.webm

# 4. 16:9 YouTube Long-Form Chapter / Callout / End-Screen Pack
cd ../youtube-longform
npx --yes hyperframes@0.10.15 lint
npx --yes hyperframes@0.10.15 check --safe-zone standard --strict
npx --yes hyperframes@0.10.15 render --quality delivery --variables-file episodes/demo-coastline.json -o renders/yt-pack.mp4
```

To add verified Anthony voiceover or licensed audio to a rendered `reel-data` / `youtube-longform` MP4, mux post-render via FFmpeg (or in your NLE) because HyperFrames `0.10.15` requires static authored audio `src` files rather than dynamic `data-var-src` paths:

```bash
ffmpeg -i reel.mp4 -i vo.mp3 -filter_complex "[1:a]adelay=200|200,apad=whole_dur=12.0[a]" -map 0:v -map "[a]" -c:v copy -c:a aac -b:a 192k -t 12.0 -movflags +faststart reel-with-vo.mp4
```

Use `"brand": "pme"` in the episode file for Property Management Excellence content.

## 5. Import alpha overlays into your NLE

| NLE | Use | Steps |
|---|---|---|
| **DaVinci Resolve** | `overlay.mov` (ProRes 4444) | Drag onto V2 above the footage. Alpha is detected automatically. If you see black: Clip Attributes → Alpha Mode → **Straight**. |
| **Premiere Pro** | `overlay.mov` (ProRes 4444) | Import and drop on V2. Premiere reads ProRes alpha natively. It does **not** reliably read VP9 WebM alpha, so use the MOV. |
| **CapCut Desktop** | `overlay.mov` | Import, then drag to an overlay track. If alpha shows black, re-export from Resolve as ProRes 4444, or use the PNG sequence as a last resort. |

To convert a WebM you already have to ProRes 4444:

```bash
ffmpeg -c:v libvpx-vp9 -i overlay.webm -c:v prores_ks -profile:v 4444 -pix_fmt yuva444p10le overlay.mov
```

> [!IMPORTANT]
> Use `-c:v libvpx-vp9` *before* `-i`. FFmpeg's default VP9 decoder drops the alpha channel.

### Mode A · Reel chips

Start the chip at x=120, flush with the headline and chart. Left-align the text inside the chip. Keep the entire chip inside x=120..780 and above y=1248. Use Montserrat ExtraBold (800) at 44 px with -0.02em tracking. Use Montserrat Black (900) for Coastline hooks and uppercase Oswald Bold (700) for PME hooks. Both brands use Montserrat for supporting text.

### Mode B · Talking-head captions

1. Review the automatic transcript against the audio and approved script **before** grouping cues. In the reviewed clip, correct “we were” to “we're” and “amenities-you” to “amenities, you”. Preserve genuine past tense and legitimate compound words in other clips. Check punctuation and contractions across cue boundaries. Write “move out” as two words, never hyphenated. Remove em dashes from all copy.
2. Time one to three words per cue using the original word timestamps. Split on pauses and punctuation. Use one line at 64 px (allowed range 62–66 px). On a 1080×1920 canvas, ASS alignment 2, MarginL=150, MarginR=150 and MarginV=676 center the line at x=540 with its bottom at y=1244. Reset per-event margins to zero to inherit the style.
3. Measure the rendered cue including its outline. At x=540 the nearer rail is only 240 px away. Split any cue wider than 480 px and inspect single long words separately. Keep ink inside y=1165..1244. Equal margins alone do not enforce the rail.
4. Place the 7.5s alpha overlay over the reframed shot. The name sits on the torso at y=1040..1150 from 0.0 to 3.2s. The stat appears at y=288..406 from 3.4 to 7.5s. Reframe the footage if the speaker crosses either band. Check that the full name and role fit on one line each.

Use this header for a local UTF-8 `captions.ass`. Append timed Dialogue events using the Speech style. The spacing is -0.02 × 64 px. Keep the static Montserrat ExtraBold font in a local `fonts` directory and verify the selected face in FFmpeg’s `fontselect` output.

```ass
[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920
WrapStyle: 2
ScaledBorderAndShadow: yes

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Speech,Montserrat ExtraBold,64,&H00F5F5F5,&H00F5F5F5,&H00333333,&H00333333,0,0,0,0,100,100,-1.28,0,1,4,0,2,150,150,676,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
```

Composite from the local episode directory with a 1080×1920 source. Let the footage continue after the overlay ends.

```bash
ffmpeg -i talking-head.mp4 -i lt-vertical.mov -filter_complex "[0:v][1:v]overlay=eof_action=pass,ass=captions.ass:fontsdir=fonts[v]" -map "[v]" -map 0:a? -c:v libx264 -pix_fmt yuv420p -c:a aac proof.mp4
```

## 6. Research with yt-dlp, locally

Cloud VMs are often blocked by YouTube. Your home IP is not, so run research on the Mac:

```bash
cd ~/Coastline/coastline-video/research
yt-dlp --skip-download --write-auto-subs --sub-langs en --write-info-json -o "%(channel)s/%(title)s.%(ext)s" "<URL>"
```

Use transcripts and metadata to study **structure** (hook timing, card cadence) only. Never reuse someone else's footage, music, or exact wording.

## 7. QA handoff

1. Run `npx --yes hyperframes@0.10.15 lint` and `check --safe-zone tiktok|reels|shorts|standard --strict` (`--craft --contrast` where applicable) and inspect `snapshot --review` contact sheets.
2. Open the final MP4 on a phone **muted**. The hook and first caption must read at Frame 0 (`t=0`) in under 3 seconds.
3. Check the approved hook at 0–3s, a visual change every 3–5s and copy against the approved script. On a tight punch-in, inspect the chin, hairline and caption band at full size. Check the name, the gap at 3.3s, the stat and the last caption.
4. Commit only the script and QA result to head-of-content. **Never commit** renders, footage, `.hyperframes/` caches, or local SVG logos.

## Coastline rules (always)
- Exact script text only. No invented slogans or stats.
- No client addresses, unit numbers, tenant names, or internal staff names on screen.
- Legal topics (AB 1482, rent control, eviction) get the CA disclaimer card.
- Music and footage only with a license on file.
