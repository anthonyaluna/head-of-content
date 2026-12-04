# Handoff: Coastline / PME Video Design System (finish locally)

**From:** Antigravity cloud session, 2026-12-03
**To:** Antigravity Desktop on Anthony's Mac (has OneDrive access)
**Repo:** `anthonyaluna/head-of-content` · **Branch:** `antigravity/video-design-system` · **PR:** #6 (open, not merged)

## 1. Goal
Finish the brand-locked video system so it matches the **written Coastline brand guide** in OneDrive, add the **real SVG logos** for Coastline Equity and Property Management Excellence (PME), then get PR #6 ready to merge.

## 2. Already done (on the branch)

| Path | What it is |
|---|---|
| `video/brand/design.json` | Tokens v1.1: colors with PMS refs, fonts, safe zones, motion, PME sub-brand, Never list, recorded contrast ratios |
| `video/brand/frame.md` | Agent-facing spec (frontmatter tokens and do/don't) |
| `video/brand/design.md` | Decision log, brand evidence, contrast table, open items |
| `video/templates/reel-data/` | 9:16, 15s Reel: `index.html` (variables plus brand tokens) and `compositions/{hook,stat,breakdown,captions,endcard}.html` |
| `video/templates/overlay-lower-third/` | 16:9, 6s transparent overlay: `compositions/{lower-third,stat-card}.html` |
| `video/templates/*/episodes/*.json` | Episode variable files (demo content, marked illustrative) |
| `video/desktop-hybrid-workflow.md` | Mac + DaVinci / Premiere / CapCut workflow |
| `video/README.md` | How to make an episode |
| `tests/test_video_design_spec.py` | 13 offline tests: computed WCAG contrast, safe zones, template wiring, episode keys, gitignore and address hygiene |

Verified in the cloud:
- `hyperframes lint`: 0 errors and 0 warnings on both templates.
- `hyperframes check --safe-zone reels`: no findings.
- Repo tests: 81 pass (1 existing skip).
- Renders: both brands rendered. Reel 1080×1920 at 15.000s. Overlay alpha verified in ProRes 4444 and VP9 WebM.

### Current brand evidence (v1.1)

| Token | Hex | Source |
|---|---|---|
| Brand blue (primary background) | `#00597C` | PANTONE 8223 C, from identity package 12CE006 (2012) and current logos |
| Deep blue | `#003A5E` | coastlineequity.net |
| Sky | `#63B8D2` | PANTONE 311 U |
| Gold | `#FECF52` | Logo "C" arc |
| Cool Gray 9 | `#75787B` | PANTONE Cool Gray 9 U (hex is the standard conversion; **verify against the guide**) |
| Logo typeface | Trade Gothic LT Std Bold No. 2 | Identity package. Oswald is the free stand-in in videos. |
| PME | `#000322`, red `#EB2B3A`, rule `#166180 / #F5B41C / #EB2B3A` | Sampled from the book cover |

## 3. Remaining work (in order)

### Step 1: Reconcile with the written brand guide (OneDrive: Content and IP folders)
1. Find the current brand guide (PDF or deck) and both logo sets (SVG preferred, PNG fallback) for **Coastline Equity** and **Property Management Excellence**.
2. Compare the guide with `video/brand/design.json`. Check:
   - Official HEX/RGB for each PMS color, especially 8223 C, 311 U, Cool Gray 9, and the gold.
   - Any navy or other colors the guide defines that the spec is missing.
   - Primary and secondary typefaces, plus any approved web or video substitutes.
   - Logo clear space, minimum size, and allowed backgrounds.
   - Any PME brand rules.
3. Update `design.json` (bump `_meta.version` to 1.2.0 and replace the PENDING entry in `_meta.sources` with the guide name and date), then `frame.md` and `design.md` (add a dated row to Decisions).
4. If any hex changes, update the CSS custom properties in:
   - `video/templates/reel-data/index.html` (`:root` and `html[data-brand="pme"]`)
   - `video/templates/overlay-lower-third/index.html`
5. Recompute contrast. The test asserts that recorded ratios match computed ones within ±0.1:
   ```bash
   PYTHONDONTWRITEBYTECODE=1 python3 -B -m unittest tests/test_video_design_spec.py -v
   ```
   If a pair changes, update `contrast_wcag` in `design.json` and the table in `design.md`. If a text pair drops below 4.5:1, change the pairing rather than the label.

### Step 2: Logos
1. Copy the logos into each template's `assets/` folder. It is gitignored, so **never commit logos**:
   - `assets/coastline_logo.svg`: version for blue backgrounds (light or sky wordmark)
   - `assets/coastline_logo_light.svg`: version for light backgrounds
   - `assets/pme_logo.svg`: PME logo, if one exists, for dark backgrounds
2. Point the episode files at them, e.g. `"logo": "assets/coastline_logo.svg"`, and add `"logo": "assets/pme_logo.svg"` to `layout-demo-pme.json`.
3. Update the table in `video/templates/*/assets/README.md` with the actual file names.
4. If the guide sets a minimum logo size or clear space, update the `.logo` max sizes and margins in `reel-data/compositions/endcard.html`.

### Step 3: Fonts
- If Trade Gothic LT Std is licensed for video on this Mac, add an `@font-face` in each template's `index.html` that points to a local font file under `assets/fonts/` (gitignored). Set `--font-title: "Trade Gothic LT Std", "Oswald", sans-serif;`.
- If not, keep Oswald and record "Trade Gothic not licensed for video" in `design.md`.

### Step 4: Verify (all must pass)
```bash
export HYPERFRAMES_NO_TELEMETRY=1
cd video/templates/reel-data
npx hyperframes lint                                  # 0 errors, 0 warnings
npx hyperframes check --safe-zone reels               # ok: true, no findings
npx hyperframes render --format png-sequence --fps 1 --variables-file episodes/layout-demo-coastline.json -o frames/coastline
npx hyperframes render --format png-sequence --fps 1 --variables-file episodes/layout-demo-pme.json -o frames/pme
# Look at frames 1, 6, 11 and 15 for each brand: logo sharp, colors right, nothing outside the safe zone
cd ../overlay-lower-third
npx hyperframes lint && npx hyperframes check
npx hyperframes render --format mov --variables-file episodes/anthony-coastline.json -o renders/lt.mov
cd ../../.. && PYTHONDONTWRITEBYTECODE=1 python3 -B -m unittest discover -s tests   # all pass
```
Import `renders/lt.mov` into DaVinci or Premiere over any clip and confirm the background is transparent.

### Step 5: Ship
1. `git status`: only text files should be staged. No PNG, SVG, MP4, MOV, WebM or font files.
2. Commit as "Reconcile video spec with brand guide v<X>", push to `antigravity/video-design-system`, and update the PR #6 description (remove the open items you've resolved).
3. Delete this `video/HANDOFF.md` before merging, or keep it as history if Anthony prefers.

## 4. Gotchas we already hit (don't repeat them)
- **Render-time `--variables` reach only the top-level composition.** Sub-compositions see `{}`. That's why `index.html` copies the values to `window.__episode`, and the scenes read from there. Keep that pattern.
- **No template literals in selectors** (`` `${S} .x` ``). The HyperFrames bundler fails on them (`template_literal_selector`). Get the scene root once with `const R = document.querySelector('[data-composition-id="hook"]')` and use `R.querySelector(".x")`.
- **Don't put two static `<img>` tags with the same empty `src` in one scene** (`duplicate_media_discovery_risk`). The end card creates its logo `<img>` in JavaScript.
- **The caption host needs `data-track-kind="captions"`.**
- **Frame 0 is the social thumbnail.** The hook and first caption must be visible at t=0, so don't fade them in from opacity 0.
- **Don't use `tl.set(..., 0)` to hide something at frame 0.** It doesn't apply at playhead 0, so use `element.style.display = "none"` instead.
- **Never pipe a render into `| tail -0`.** It kills the render with a broken pipe and leaves no output file.
- **Reading VP9 alpha with ffmpeg:** put `-c:v libvpx-vp9` before `-i`, or the alpha channel is dropped.
- **Premiere and CapCut:** use the ProRes 4444 `.mov`, not WebM.

## 5. Guardrails (Coastline)
- Exact approved script text only. No invented slogans, CTAs, quotes or statistics.
- Demo numbers are labeled "Illustrative figures". Real numbers need a `data_source`, and missing evidence stays **Pending**.
- No client street addresses, unit numbers, tenant names or internal staff names, in the repo or on screen.
- Legal topics (AB 1482, rent control, eviction, just cause, fair housing) need the CA disclaimer card.
- No em dashes in Facebook copy. Anthony's voice rules: no em dashes or semicolons in his copy.
- Never modify `.claude/context/*`. Never commit raw exports, logos, footage, renders or private Drive data. This repo is **public**.
- Red #DE2828 is for warnings only in Coastline videos. PME red is for PME content only.

## 6. Copy-paste prompt for the local chat
> Open `~/Coastline/head-of-content`, run `git fetch && git checkout antigravity/video-design-system`, and read `video/HANDOFF.md`. Then do Steps 1 through 5. The brand guide and SVG logos are in my OneDrive Content and IP folders. Keep logos and renders out of git. Show me the before/after colors and the PME and Coastline end-card frames before you push.
