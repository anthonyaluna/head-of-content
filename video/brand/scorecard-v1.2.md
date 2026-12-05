# Coastline Equity & PME Video Design System — v1.2 Scorecard & Benchmark Audit

**Evaluated Baseline:** `video/` v1.2 (brand guide V3 2025 reconciliation, `reel-data` 9:16 15s + `overlay-lower-third` 16:9 6s)
**Audit Date:** 2026-12-05
**Evaluation Method:** Frame-by-frame visual inspection of rendered PNG sequences + HyperFrames `0.10.15` (`lint`, `check --safe-zone`, `--craft`, `--contrast`) + Open Design fixed critique rubric (`purpose-hierarchy`, `typography`, `colour-contrast`, `layout-rhythm`, `copy`, `states`, `fit`) + Coastline 2026 platform scoring matrices (`social-intelligence` MCP) + calibrated historical performance patterns + CRE / property management market benchmarks.

---

## 1. Executive Scorecard Summary (100-Point Rubric)

| Deliverable | Visual Craft & Brand Fidelity (30) | Motion Design & Technical Hygiene (30) | Social Retention & Platform Fit (40) | **v1.2 Total (/100)** | Open Design Rubric Verdict | Primary Blockers |
|---|---|---|---|---|---|---|
| **Coastline 9:16 Reel (`reel-data`)** | 23 / 30 | 17 / 30 | 25 / 40 | **65 / 100** | `polish` | TikTok right-rail overflow (`x=888 > 780`), 15s empirical dead zone, Frame-0 rule speck, creeping title scale, >2s stat-sub dead gap, slashed `0` in `20%`, faint `#8A8A8A` secondary labels |
| **PME 9:16 Reel (`reel-data`, `brand=pme`)** | 24 / 30 | 17 / 30 | 25 / 40 | **66 / 100** | `polish` | Same motion/safe-zone/duration blockers as Coastline; Frame-0 tri-color speck (`6px` dot); slashed `0` in `20%` |
| **Coastline 16:9 Overlay (`overlay-lower-third`)** | 26 / 30 | 19 / 30 | 29 / 40 | **74 / 100** | `polish` | 3× `outside_safe_zone` warnings vs 80% title-safe (`96px` vs `192px` H / `108px` V); `first_frame_empty` warning at `t=0s`; missing 9:16 vertical counterpart |
| **PME 16:9 Overlay (`overlay-lower-third`, `brand=pme`)** | 26 / 30 | 19 / 30 | 29 / 40 | **74 / 100** | `polish` | Same 80% title-safe & `first_frame_empty` gaps; clean midnight/red brand distinction |

**Overall v1.2 Portfolio Readiness:** **69.8 / 100** — Brand identity (CE Brand Guidelines V3, 2025) and WCAG AA foundations are strong, but cross-platform safe zones (TikTok right rail & broadcast 80% title-safe), generated-motion tells, mobile numeral legibility, and bimodal duration pacing hold v1.2 back from production-grade social performance.

---

## 2. Automated Check Baseline (`hyperframes@0.10.15`)

| Template | Check Command | Result | Exact Findings |
|---|---|---|---|
| `reel-data` | `hyperframes@0.10.15 lint` | Pass (0 errors, 0 warnings) | 6 files checked; `package.json` still pinned `0.10.11` |
| `reel-data` | `check --safe-zone reels` | Pass (23/23 contrast AA) | `audio_none` info only |
| `reel-data` | `check --safe-zone shorts` | Pass (0 warnings) | Safe inside Shorts `x: 48..888` |
| `reel-data` | `check --safe-zone tiktok` | **3 warnings (`outside_safe_zone`)** | `#captions-host` (`t=0.833s, 2.5s`) and breakdown rows 3–4 (`20%`, `15%`, `t=9.167s, 10.833s`) reach `x=888 > 780` in TikTok's lower band (`y >= 840`) |
| `overlay-lower-third` | `hyperframes@0.10.15 lint` | Pass (0 errors, 0 warnings) | 3 files checked; `package.json` still pinned `0.10.11` |
| `overlay-lower-third` | `check --safe-zone standard` | **4 warnings** | `first_frame_empty` (`t=0s`, bar starts at `0.1s`) + 3× `outside_safe_zone` (`lt-name`/`lt-role` at `left: 96 < 192`, `card-label` at `right: 1824 > 1728`) |

---

## 3. Frame-by-Frame Visual & Motion Findings (P0 / P1 / P2)

### P0 — Must Fix Before Publishing
1. **TikTok Right-Rail Collision (`reel-data`, `y >= 840`)**:
   - *Evidence:* HyperFrames `check --safe-zone tiktok` flagged `#captions-host` (`top: 1070px`) and breakdown rows 3–4 extending to `x=888px` vs TikTok's `x <= 780px` lower-band rail clearance.
   - *Fix in v1.3:* Enforce a two-band 9:16 universal safe zone: keep upper band (`y: 288..840`) at `x: 120..888` (`768px`) for large Montserrat Bold headlines/endcards, and constrain lower-band elements (`.cap-band` and `.rows`) uniformly to `width: 660px` (`x: 120..780`).
2. **16:9 Broadcast 80% Title-Safe & Frame-0 Empty (`overlay-lower-third`)**:
   - *Evidence:* `96px` insets fail `--safe-zone standard` (`192px` H / `108px` V); starting `.lt-bar` at `t=0.1s` triggers `first_frame_empty`.
   - *Fix in v1.3:* Inset `.lt` to `left: 192px; bottom: 108px` and `.card` to `right: 192px; top: 108px`; render `.lt-bar` and panel entrance immediately from `t=0s`.
3. **15s Duration Inside Empirical Retention Trough (`reel-data`)**:
   - *Evidence:* Coastline's empirical multi-platform calibration (`n=1,188` deduplicated historical posts across Instagram, Facebook, TikTok, LinkedIn, and YouTube) shows a pronounced **bimodal duration curve** on Instagram Reels: `<=12s` tight loops and `45–65s` spoken commentary substantially outperform the `13–25s` trough (which averaged `29.3%` 3-second hold and `26.2%` completion). `diagnose_retention_dropoff` scored that trough baseline at **29.5 / 100** retention health, flagging both the 0–3s opening cliff and final-15% outro abandonment.
   - *Fix in v1.3:* Tighten `reel-data` Mode A runtime from **15s to 12s** (`hook 0–2.6s`, `stat 2.6–6.2s`, `breakdown 6.2–9.8s`, `endcard 9.8–12.0s`), with captions synchronized cleanly to `0–2.5s`, `2.6–6.1s`, and `6.2–9.6s`.

### P1 — High-Impact Visual Craft & Motion Upgrades
4. **Frame-0 Rule Speck (`hook.html`, `t=0s`)**:
   - *Evidence:* Visible in both `reel_after_coastline.png` (yellow dash) and `reel_after_pme.png` (tiny 6px tri-color dot) at Frame 0 because `.hook-rule` began at `scaleX: 0.15`.
   - *Fix in v1.3:* Render `.hook-rule` at full intended width (`scaleX: 1`) from `t=0s` so Frame 0 works as a finished social thumbnail.
5. **Generated-Motion Tells (`hook.html`, `stat.html`, `breakdown.html`, `endcard.html`)**:
   - *Evidence:* Continuous `scale: 1 -> 1.03` creep on landed titles and endcards; uniform `power2.out` `y: 24 -> 0` entrances across every scene; `.safe` crossfade overlaps across scene seams; and a `2.2s` blank stretch in `stat.html` before `.stat-sub` appears (visible as an empty middle band in Frame 2 of `reel_after_coastline.png`).
   - *Fix in v1.3:* Adopt role-based easing (`expo.out` / `power4.out` arrivals, `power3.in` exits 40–50% shorter), keep landed titles dead-still, eliminate crossfades, reveal `.stat-sub` at `0.5s` overlapping the `$4,200` counter, and stagger breakdown bars at `70ms`.
6. **Slashed-Zero Numeral Ambiguity (`breakdown.html`, Frame 3)**:
   - *Evidence:* In `reel_after_coastline.png` and `reel_after_pme.png`, `JetBrains Mono`'s slashed zero makes `20%` read like `28%` at 360px mobile feed width.
   - *Fix in v1.3:* Set breakdown percentages and metric labels in `Montserrat` 700 with `font-variant-numeric: tabular-nums` for crisp alignment and zero glyph confusion.
7. **Low-Contrast Secondary Labels on Phones (`stat.html`, `endcard.html`)**:
   - *Evidence:* `#8A8A8A` on `#333333` (`3.7:1`, WCAG large-text-only) appears noticeably dim on `EXAMPLE COST OF ONE TURNOVER` (32px) and `Southern California multifamily and commercial property management` (36px) when viewed on mobile screens.
   - *Fix in v1.3:* Switch `.stat-label` and `.ec-line2` to `var(--ink)` (`#F5F5F5` on Coastline dark, `#FFFFFF` on PME — `11.6:1` / `21:1` contrast) and reserve `#8A8A8A` for dividers and non-critical hairlines.

### P2 — Structural & Documentation Alignment
8. **Logo Asset Doc Drift**: `Official_White..svg` (`571×163` aspect) is the verified dark-mode transparent SVG; `Official Negative SA.svg` contains a solid black background box. Updated docs and `assets/README.md` to specify `Official_White..svg` for dark mode and `Official SA.svg` for light mode.
9. **Missing Format Templates**: v1.2 shipped only 9:16 `reel-data` and 16:9 `overlay-lower-third`. Added `overlay-vertical` (9:16 transparent talking-head overlay) and `youtube-longform` (16:9 chapter, callout, and end-screen pack) in v1.3.

---

## 4. Social Scoring & Market Benchmark Grounding

### 4.1 `social-intelligence` MCP Scoring on Approved Script (`layout-demo-coastline.json`)
Evaluated using the full concatenated approved script and on-screen captions (preserving exact approved wording):

| Platform | `score_social_draft` (15s) | `score_social_draft` (12s) | Predicted Tier | Key Signal Findings |
|---|---|---|---|---|
| **Facebook Reels** | 90.6 | 90.6 | Breakout / High Non-Follower Expansion | Strong `data_metric_lead` + numeric proof density (5 concrete figures); zero em dashes |
| **TikTok** | 83.7 | 79.3* | Strong Algorithmic Distribution | *Text scorer favors `15–35s` bucket (`+4.4` pts), while Coastline empirical TikTok winners cluster at `6–9s` punchy clips or `36–55s` spoken commentary; tri-modal spoken+OCR+caption keyword alignment needed in production voiceover |
| **Instagram Reels** | 80.1 | 80.1 (81.4 Trial Reel) | Strong Algorithmic Distribution | `data_metric_lead` lifts baseline (`1.06x`); adding an approved post-caption DM-share prompt lifts Sends/Reach (top non-follower signal) |
| **YouTube Shorts** | 78.7 | 78.7 | Strong Algorithmic Distribution | Clear numeric payoff within `<5s`; spoken commentary variant (`18–35s`) remains ideal for Shorts |
| **LinkedIn** | 78.3 | 78.3 | Strong Algorithmic Distribution | Triggered `first_hand_evidence` bonus (`1.18x`); pair video with 4:5 light-mode companion stat card |
| **X (Twitter)** | 76.5 | 76.5 | Strong Algorithmic Distribution | Pair post copy with a sharp owner trade-off question and reply within 30 minutes |

**`run_eos_brand_aeo_qa_gate` Result (Demo Template Text):** `62.8` composite (`HOLD_FOR_REVISION` as expected for a generic illustrative demo—zero compliance/anti-ICP/scam flags; production episodes supply regional SoCal AEO entities and spoken pattern-interrupt hooks in the script rather than fabricating copy inside templates).

### 4.2 Empirical Performance Patterns & Content/IP Library Alignment
- **Bimodal Duration & Human Presence:** Across Coastline's historical calibration (`n=1,188` posts) and Instagram/Facebook/TikTok scoring matrices, short data-led visual loops (`<=12s`) and founder/operator spoken commentary (`45–65s`) consistently beat generic corporate clips in the `13–25s` trough. Personal creator / collab Reels deliver order-of-magnitude higher median reach than faceless corporate posts—making the new **9:16 `overlay-vertical`** talking-head template a direct high-ROI bridge between Anthony's on-camera authority and Coastline's visual identity.
- **Content & IP Library Alignment:** Brand assets align directly with `CE Brand Guidelines V3, 2025` (`BRAND-001..014`), the Property Management Excellence cover identity (`#0B1A4A -> #000322` with `#126180 / #F6B51F / #ED2939` tri-color rule), and The Owner Mindset Podcast / shared social template lanes. Demo templates preserve strict evidence hygiene (`Illustrative figures` vs sourced `data_source` vs red `Source pending`).
- **CRE & Property Management Market Benchmarks (2025–2026):**
  - Industry leaders (e.g., BiggerPockets, Matt Faircloth, Chad Griffiths, DoorLoop) separate **short-form discovery cuts** (1–2s scroll-stop hook, concrete dollar/percentage stakes, zero logo-intro padding) from **long-form YouTube authority deep dives** (structured chapters, clean metric callouts, uncluttered end-screen card zones).
  - Cross-posting one raw export across Reels, TikTok, Shorts, and YouTube degrades retention; platform-native safe zones and pacing tiers (`10–12s` loop vs `18–35s` Shorts vs `45–65s` commentary vs `8–18m` YouTube) are required.

---

## 5. Projected v1.3 Score Improvement

| Deliverable | v1.2 Score | Projected v1.3 Score | Key Drivers Closed |
|---|---|---|---|
| **Coastline 9:16 Reel** | 65 / 100 | **89 / 100** (+24) | 0 warnings across `reels`/`tiktok`/`shorts`, 12s Mode A loop, crisp `tabular-nums`, `var(--ink)` mobile contrast, role-based motion, `index.motion.json` |
| **PME 9:16 Reel** | 66 / 100 | **90 / 100** (+24) | Same structural upgrades + clean Frame-0 tri-color rule (no speck) |
| **16:9 Lower-Third Overlay** | 74 / 100 | **92 / 100** (+18) | 0 warnings on `--safe-zone standard` (80% title-safe), Frame-0 ready (`first_frame_empty` fixed), role-based motion |
| **9:16 Vertical Overlay (New)** | N/A | **92 / 100** | Closes talking-head Reels/TikTok/Shorts gap with universal `x: 120..780` safe lock |
| **16:9 YouTube Long-Form Pack (New)** | N/A | **91 / 100** | Closes YouTube chapter/callout/end-screen gap with 80% title-safe & last-20s clearance |
