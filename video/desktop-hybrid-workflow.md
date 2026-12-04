# Coastline Desktop Hybrid Video Workflow (macOS)

**Setup:** macOS + DaVinci Resolve / Premiere Pro / CapCut · HyperFrames 0.10.11 · Spec: `video/brand/design.json` + `video/brand/frame.md`

```mermaid
flowchart LR
  A["Script (approved, exact text)"] --> B["Antigravity agent<br/>writes HyperFrames HTML"]
  B --> C["hyperframes check<br/>--safe-zone reels"]
  C --> D["HyperFrames Studio<br/>preview & tweak"]
  D --> E1["Reel MP4<br/>(full graphic video)"]
  D --> E2["Overlay MOV ProRes 4444<br/>(alpha)"]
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
npx --yes hyperframes doctor
```

- **HyperFrames Studio** (optional desktop app). `npx hyperframes open` from a project folder opens it. The browser preview works without it: `npx hyperframes preview`.
- **Antigravity Desktop**: open the `coastline-video/` folder (below) as a workspace. The HyperFrames skills are installed by you, not by the agent: `npx hyperframes skills update`.

## 2. Folder layout

Templates and the brand spec live in this repo. Footage, logos and renders stay outside git.

```
~/Coastline/
├── head-of-content/                 # git repo
│   └── video/
│       ├── brand/                   # design.json, frame.md, design.md
│       └── templates/
│           ├── reel-data/           # 9:16 data Reel (Coastline or PME)
│           └── overlay-lower-third/ # transparent lower third + stat card
└── coastline-video/                 # NOT in git
    ├── logos/                       # Drive + OneDrive Content/IP logos (SVG preferred)
    ├── episodes/2026-12-xx-<slug>/
    │   ├── script.md                # approved exact text
    │   ├── episode.json             # template variables built from script.md
    │   ├── footage/
    │   └── renders/
    └── research/                    # yt-dlp outputs
```

Copy the logos into each template's `assets/` folder once. That folder is gitignored.

## 3. Agent prompt pattern (prevents invented copy)

> Using `video/brand/frame.md` and `video/brand/design.json`, fill `episode.json` for the `reel-data` template from `script.md`.
> **Render exact script text only. Add no other words, taglines, CTAs or numbers.**
> Any number not marked Verified must show "Illustrative figures".
> Then run `npx hyperframes check --safe-zone reels` and snapshot the key moments before you reply.

## 4. Render

```bash
cd ~/Coastline/head-of-content/video/templates/reel-data
npx hyperframes check --safe-zone reels                     # must be ok:true
npx hyperframes render --quality delivery \
  --variables-file ~/Coastline/coastline-video/episodes/<slug>/episode.json \
  -o ~/Coastline/coastline-video/episodes/<slug>/renders/reel.mp4

cd ../overlay-lower-third
npx hyperframes render --format mov  --variables-file episodes/anthony-coastline.json -o renders/lt.mov    # ProRes 4444 + alpha
npx hyperframes render --format webm --variables-file episodes/anthony-coastline.json -o renders/lt.webm   # VP9 + alpha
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

## 6. Research with yt-dlp, locally

Cloud VMs are often blocked by YouTube. Your home IP is not, so run research on the Mac:

```bash
cd ~/Coastline/coastline-video/research
yt-dlp --skip-download --write-auto-subs --sub-langs en --write-info-json -o "%(channel)s/%(title)s.%(ext)s" "<URL>"
```

Use transcripts and metadata to study **structure** (hook timing, card cadence) only. Never reuse someone else's footage, music, or exact wording.

## 7. QA handoff

1. Run `npx hyperframes check --safe-zone reels` (ok:true) and look at the snapshots.
2. Open the final MP4 on a phone **muted**. The hook should read in under 3 seconds.
3. Run the head-of-content QA gate on the script and caption copy (hook 0–3s, captions burned in, visual change every 3–5s, length 15–75s, no em dashes in FB copy).
4. Commit only the script and QA result to head-of-content. **Never commit** renders, footage, or Drive logos.

## Coastline rules (always)
- Exact script text only. No invented slogans or stats.
- No client addresses, unit numbers, tenant names, or internal staff names on screen.
- Legal topics (AB 1482, rent control, eviction) get the CA disclaimer card.
- Music and footage only with a license on file.
