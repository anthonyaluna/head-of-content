# Video Design System (HyperFrames)

Brand-locked, agent-friendly motion templates for Coastline Equity and Property Management Excellence (PME) video. Compositions are HTML + GSAP, rendered with [HyperFrames](https://github.com/heygen-com/hyperframes) (Apache-2.0).

```
video/
├── brand/
│   ├── design.json     # tokens: colors (PMS refs), fonts, safe zones, motion, Never list
│   ├── frame.md        # agent-facing frame: exact tokens + do/don't
│   └── design.md       # decision log, brand evidence, contrast table, open items
├── templates/
│   ├── reel-data/              # 9:16, 15s: hook, stat, breakdown, end card, captions
│   └── overlay-lower-third/    # 16:9, 6s, transparent: lower third + stat card
└── desktop-hybrid-workflow.md  # Mac + DaVinci / Premiere / CapCut workflow
```

## Requirements
Node 22.19+, FFmpeg and Chrome. Check with `npx hyperframes doctor`. Set `HYPERFRAMES_NO_TELEMETRY=1` to turn off usage data.

## Make an episode
1. Copy an episode file, for example `templates/reel-data/episodes/layout-demo-coastline.json`, and fill it with the **approved script text only**.
2. Pick the brand with `"brand": "coastline"` or `"brand": "pme"`. This switches the palette and the end card.
3. Set the evidence fields:
   - Demo numbers: keep `"illustrative": true`. The video shows **Illustrative figures**.
   - Real numbers: set `"illustrative": false` and `"data_source": "..."`. The video shows the source.
   - If `illustrative` is false and `data_source` is empty, the video shows a red **Source pending** tag and must not be published.
4. Copy the logos into `assets/` (see `assets/README.md`). They are gitignored.
5. Check, look, render:

```bash
cd video/templates/reel-data
npx hyperframes check --safe-zone reels
npx hyperframes render --quality delivery --variables-file episodes/<file>.json -o renders/<slug>.mp4

cd ../overlay-lower-third
npx hyperframes render --format mov  --variables-file episodes/anthony-coastline.json -o renders/lt.mov   # ProRes 4444 + alpha
npx hyperframes render --format webm --variables-file episodes/anthony-coastline.json -o renders/lt.webm  # VP9 + alpha
```

## How the templates are wired
- `index.html` declares every editable value in `data-composition-variables` and copies the merged values to `window.__episode`.
- Scene files in `compositions/` read `window.__episode`. Render-time `--variables` only reach the top-level composition, so this hand-off is required.
- Brand tokens are CSS custom properties. `html[data-brand="pme"]` swaps in the PME sub-brand.
- End cards hold only verified brand facts. Coastline: family-owned since 1972, Southern California multifamily and commercial property management. PME: the book title, subtitle and author.

## Gotchas (already hit, don't repeat)
- **No template literals in selectors** (`` `${S} .x` ``). The bundler fails with `template_literal_selector`. Get the scene root once with `const R = document.querySelector('[data-composition-id="hook"]')` and use `R.querySelector(".x")`.
- **No two static `<img>` tags with the same empty `src` in one scene** (`duplicate_media_discovery_risk`). The end card creates its logo `<img>` in JavaScript.
- **The caption host needs `data-track-kind="captions"`.**
- **Frame 0 is the social thumbnail.** The hook and first caption must be visible at t=0, so don't fade them in from opacity 0.
- **`tl.set(..., 0)` does not apply at playhead 0.** To hide something at frame 0, use `element.style.display = "none"`.
- **`hyperframes check` ignores episode variables.** It only tests each variable's default. To check the PME layout, run it on a scratch copy with the `brand` default set to `pme`.
- **Never pipe a render into `| tail -0`.** It kills the render with a broken pipe and leaves no output file.
- **Reading VP9 alpha with ffmpeg:** put `-c:v libvpx-vp9` before `-i`, or the alpha channel is dropped.
- **Premiere and CapCut:** use the ProRes 4444 `.mov`, not WebM.
- **Montserrat is wide.** Check long words (for example "MANAGEMENT") against the 768 px safe width after any title size change.

## Guardrails
- Exact script text only. No invented slogans, CTAs, quotes or statistics.
- No client street addresses, unit numbers, tenant names or internal staff names.
- Legal topics need the CA disclaimer card.
- Never commit logos, footage or renders. `video/.gitignore` enforces this.
- `tests/test_video_design_spec.py` checks tokens, computed WCAG contrast, safe zones, template wiring and repo hygiene.
