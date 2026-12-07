# Video Design System (HyperFrames)

Brand-locked, agent-friendly motion templates for Coastline Equity and Property Management Excellence (PME) video. Compositions are HTML + GSAP, rendered with [HyperFrames](https://github.com/heygen-com/hyperframes) (`0.10.15`, Apache-2.0).

```
video/
├── brand/
│   ├── design.json             # v1.5.0 tokens: colors (PMS refs), fonts, safe zones, overlay bands, Never list
│   ├── frame.md                # agent-facing frame: exact tokens + do/don't
│   └── design.md               # decision log, brand evidence, contrast table, open items
├── templates/
│   ├── reel-data/              # 9:16, 12s (Mode A loop): hook, stat, breakdown, end card, captions
│   ├── overlay-lower-third/    # 16:9, 6s, transparent (80% title-safe): lower third + stat card
│   ├── overlay-vertical/       # 9:16, 7.5s, transparent: name, then stat
│   └── youtube-longform/       # 16:9, 12s (80% title-safe): chapter, callout, end-screen pack
└── desktop-hybrid-workflow.md  # Mac + DaVinci / Premiere / CapCut workflow
```

## Requirements
Node 22.19+, FFmpeg and Chrome. Check with `npx --yes hyperframes@0.10.15 doctor`. Set `HYPERFRAMES_NO_TELEMETRY=1` to turn off usage data.

## Make an episode
1. Copy an episode file, for example `templates/reel-data/episodes/layout-demo-coastline.json`, and fill it with the **approved script text only**.
2. Pick the brand with `"brand": "coastline"` or `"brand": "pme"`. This switches the palette and the end card.
3. Set the evidence fields:
   - Demo numbers: keep `"illustrative": true`. The video shows **Illustrative figures**.
   - Real numbers: set `"illustrative": false` and `"data_source": "..."`. The video shows the source.
   - If `illustrative` is false and `data_source` is empty, the video shows a red **Source pending** tag and must not be published.
4. Place the official monochrome SVG logos into each template's `assets/` folder (`Official_White..svg` as `coastline_logo.svg` for dark mode, `Official SA.svg` as `coastline_logo_light.svg` for light mode; see `assets/README.md`). For `brand: "pme"`, leave `logo` empty (or supply local `book_cover` PNG) and never reference `coastline_logo.svg`. All files in `assets/` are gitignored. Optional `bg_image` and `book_cover` variables support real property stills behind dark scrims and PME 3D book covers.
5. Check (`--strict` + `index.motion.json`), snapshot, and render:

```bash
cd video/templates/reel-data
npx --yes hyperframes@0.10.15 lint
npx --yes hyperframes@0.10.15 check --safe-zone reels --strict
npx --yes hyperframes@0.10.15 check --safe-zone tiktok --strict
npx --yes hyperframes@0.10.15 check --safe-zone shorts --strict
npx --yes hyperframes@0.10.15 render --quality delivery --variables-file episodes/<file>.json -o renders/<slug>.mp4

cd ../overlay-lower-third
npx --yes hyperframes@0.10.15 check --safe-zone standard --strict
npx --yes hyperframes@0.10.15 render --format mov  --variables-file episodes/anthony-coastline.json -o renders/lt.mov   # ProRes 4444 + alpha
npx --yes hyperframes@0.10.15 render --format webm --variables-file episodes/anthony-coastline.json -o renders/lt.webm  # VP9 + alpha

cd ../overlay-vertical
npx --yes hyperframes@0.10.15 check --safe-zone tiktok --strict
npx --yes hyperframes@0.10.15 render --format mov  --variables-file episodes/anthony-coastline.json -o renders/lt-vertical.mov   # ProRes 4444 + alpha
npx --yes hyperframes@0.10.15 render --format webm --variables-file episodes/anthony-coastline.json -o renders/lt-vertical.webm  # VP9 + alpha

cd ../youtube-longform
npx --yes hyperframes@0.10.15 check --safe-zone standard --strict
npx --yes hyperframes@0.10.15 render --quality delivery --variables-file episodes/demo-coastline.json -o renders/yt-pack.mp4
```

Before rendering on a new machine, [verify the rendered Oswald and Montserrat faces](desktop-hybrid-workflow.md#verify-fonts-before-the-first-render-on-each-machine) for both brands.

## How the templates are wired
- `index.html` declares every editable value in `data-composition-variables` and copies the merged values to `window.__episode`.
- Scene files in `compositions/` read `window.__episode`. Render-time `--variables` only reach the top-level composition, so this hand-off is required.
- `index.motion.json` (`"version": 1`) defines deterministic HyperFrames motion assertions (`appearsBy`, `before`, `staysInFrame`, `keepsMoving`) checked during `hyperframes check`.
- Brand tokens are CSS custom properties. `html[data-brand="pme"]` switches display titles to uppercase Oswald. Coastline titles use Montserrat Black. Both use Montserrat for captions and body text.
- End cards hold only verified brand facts. Coastline: family-owned since 1972, Southern California multifamily and commercial property management. PME: the book title, subtitle and author.

## Gotchas (already hit, don't repeat)
- **No template literals in selectors** (`` `${S} .x` ``). The bundler fails with `template_literal_selector`. Get the scene root once with `const R = document.querySelector('[data-composition-id="hook"]')` and use `R.querySelector(".x")`.
- **No two static `<img>` tags with the same empty `src` in one scene** (`duplicate_media_discovery_risk`). The end card creates its logo `<img>` in JavaScript.
- **The caption host needs `data-track-kind="captions"`.**
- **Frame 0 is the social thumbnail.** The hook and first caption must be visible at t=0, so don't fade them in from opacity 0. Keep the hook rule full-width at `t=0` (avoid `scaleX: 0.15` dot artifacts) and keep overlay anchor bars visible at `t=0` (`first_frame_empty`).
- **`tl.set(..., 0)` does not apply at playhead 0.** To hide something at frame 0, use `element.style.display = "none"`.
- **Two-band 9:16 safe zone.** Upper titles keep `768 px` (`x: 120..888, y: 288..840`) so wide Montserrat words fit; lower-band captions, bars, and overlays (`y >= 840`) use `660 px` (`x: 120..780`) so nothing hits TikTok's right rail.
- **16:9 uses 80% title-safe (`192 px` H / `108 px` V).** `96 px` insets fail `--safe-zone standard`.
- **`hyperframes check` ignores episode variables.** It only tests each variable's default. To check the PME layout, run it on a scratch copy with the `brand` default set to `pme`.
- **Never pipe a render into `| tail -0`.** It kills the render with a broken pipe and leaves no output file.
- **Reading VP9 alpha with ffmpeg:** put `-c:v libvpx-vp9` before `-i`, or the alpha channel is dropped.
- **Premiere and CapCut:** use the ProRes 4444 `.mov`, not WebM.
- **Montserrat is wide + tabular numerals.** Check long words (for example "MANAGEMENT") against the 768 px upper safe width after any title size change, and apply `font-variant-numeric: tabular-nums` on `%` and metric readouts.
- **Audio extraction reads static authored `<audio src>` only.** HyperFrames `0.10.15` ignores JS-injected `<audio>` and flags fallback-less `data-var-src` audio under `--strict`; keep public templates cleanly silent and mux VO or licensed audio post-render via FFmpeg (`-c:v copy -c:a aac -b:a 192k`) or your NLE.

## Guardrails
- Write “move out” as two words without a hyphen. Keep all copy free of em dashes.
- Exact script text only. No invented slogans, CTAs, quotes or statistics.
- No client street addresses, unit numbers, tenant names or internal staff names.
- Legal topics need the CA disclaimer card.
- Never commit logos, footage or renders. `video/.gitignore` enforces this.
- `tests/test_video_design_spec.py` checks tokens, computed WCAG contrast, safe zones, template wiring, `index.motion.json`, and repo hygiene.
