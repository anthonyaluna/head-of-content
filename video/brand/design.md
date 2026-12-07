# Coastline Visual Design Spec: Decision Log

Status: **Draft for review (v1.5.0)** · Machine spec: `design.json` · Agent frame: `frame.md` · Governing source: **CE Brand Guidelines V3, 2025**

## Decisions

| Date | Decision | Choice | Why |
|---|---|---|---|
| 2026-12-03 | Palette structure | Dual-mode: dark for video, light for LinkedIn | Strong on mute in Reels, calm and native in the LinkedIn feed |
| 2026-12-03 | Caption placement | Lower-middle, bottom edge at or above y 1248 | Clear of the IG/TikTok handle, caption and button UI |
| 2026-12-03 | Overlay format | ProRes 4444 MOV for editing, VP9 WebM for web | Both keep alpha. Premiere and CapCut read ProRes alpha reliably. |
| 2026-12-03 | End-card brands | Coastline Equity or Property Management Excellence, chosen per video | PME gets its own sub-brand palette from the book cover |
| 2026-12-03 | ~~v1.1 brand match~~ | ~~Brand blue #00597C (PANTONE 8223 C), deep blue #003A5E, sky, gold~~ | Superseded by v1.2. These came from the 2012 identity package, which the 2023 rebrand replaced. |
| 2026-12-03 | **v1.2 brand guide reconcile** | Matched the spec to CE Brand Guidelines V3 (2025). Dark mode is charcoal #333333 with White #F5F5F5 text, Yellow Tuscany #F6B51F accents and caption chips, and Blue Sapphire #126180 for data and tags. Light mode is White #F5F5F5 with charcoal text. | Approved by Anthony. Matches the guide's primary and secondary palettes and the Owner Mindset thumbnail treatment shown in the guide. |
| 2026-12-03 | **v1.2 typography** | Montserrat Bold 700 uppercase titles, Montserrat Medium body, JetBrains Mono numbers. Trade Gothic and Oswald retired. Abril Fatface reserved for sub-brand names. | Approved by Anthony. Montserrat is the guide's primary typeface and Abril Fatface its secondary. Trade Gothic belonged to the 2012 identity and is not in the guide, so licensing it for video is moot. |
| 2026-12-03 | **v1.2 red** | Imperial Red #ED2939 replaces #DE2828 as the warning color. Coastline videos still use red for warnings only. PME keeps red as its accent. | Approved by Anthony. Keeps every color inside the guide palette and keeps red meaning "warning" in Coastline videos. |
| 2026-12-03 | **v1.2 PME rule** | Tri-color rule set to the exact guide hexes #126180 / #F6B51F / #ED2939 | The colors sampled from the cover (#166180 / #F5B41C / #EB2B3A) are the guide's secondary palette within sampling error |
| 2026-12-03 | **v1.2 logos (superseded by v1.3)** | ~~Official Negative SA.svg on dark~~ and Official SA.svg on light, both local only and gitignored. | `Official Negative SA.svg` is a black-filled negative cutout; corrected in v1.3 to `Official_White..svg` for dark mode. |
| 2026-12-03 | **v1.2 type sizes** | Hook 112 to 104 px, headline 80 to 76 px, wordmark lockup 96 to 88 px | Montserrat is wider than Oswald. The smaller sizes keep lines inside the 768 px safe width. |
| 2026-12-05 | **v1.3 dark-mode logo** | `Official_White..svg` (`571×163`, placed locally as gitignored `assets/coastline_logo.svg`) on dark; `Official SA.svg` (`assets/coastline_logo_light.svg`) on light. | `Official_White..svg` is the live white monochrome SVG on dark charcoal/midnight; `Official Negative SA.svg` was a solid black rectangle with cutouts. |
| 2026-12-05 | **v1.3 two-band 9:16 safe zone** | `universal_9x16_1080x1920`: upper band `768 px` wide (`x: 120..888, y: 288..840`), lower band `660 px` wide (`x: 120..780, y: 840..1248`). | Clears TikTok's right-rail action icons (`x > 780` below `y=840`) while keeping `768 px` upper width so `104px`/`96px` Montserrat uppercase words never wrap/overflow. |
| 2026-12-05 | **v1.3 16:9 80% title-safe** | `192 px` horizontal / `108 px` vertical margins (`x: 192..1728, y: 108..972`), plus bottom `220 px` clearance in the final `20s` of YouTube long-form end screens. | Eliminates HyperFrames `--safe-zone standard` warnings and keeps overlays and chapter cards out of broadcast/TV overscan and YouTube end-screen widgets. |
| 2026-12-05 | **v1.3 bimodal duration rule** | Short-form Reels/TikTok target **Mode A (`10–12s` tight loop)** or **Mode B (`45–65s` spoken commentary)**; avoid the `13–25s` empirical trough. | Coastline empirical calibration (`n=1,188` posts) shows `13–25s` IG Reels lag both `<=12s` loops (`242` median views, `55.6%` retention) and `46–90s` spoken commentary. |
| 2026-12-05 | **v1.3 role-based motion & legibility** | `expo.out`/`power4.out` arrivals, `power3.in` exits `40–50%` shorter, dead-still landed titles, zero creeping `scale`, no scene opacity crossfades, zero frame-0 specks/`first_frame_empty`, `tabular-nums` for percentages/metrics, `var(--ink)` on `.stat-label`/`.ec-line2`. | Fixes HyperFrames v1.2 critique issues: removes `1 -> 1.03` scale creep, removes the `scaleX: 0.15` frame-0 rule speck, prevents `20%` reading like `28%` on mobile, and raises `.stat-label`/`.ec-line2` contrast from `3.7:1` gray to `11.6:1`/`21:1`. |
| 2026-12-05 | **v1.3 HyperFrames 0.10.15 & format pack** | Pin `hyperframes@0.10.15` across templates; add `overlay-vertical` (9:16 transparent) and `youtube-longform` (16:9 chapter/callout/endscreen) alongside `reel-data` and `overlay-lower-third`, all validated with `index.motion.json` (`version: 1`) and `--strict` safe-zone gates. | Covers every active short-form, talking-head overlay, and YouTube long-form format under deterministic motion and safe-zone assertions. |
| 2026-12-07 | **v1.4 Collision-free 9:16 overlays, visual depth & PME purity** | Compact `overlay-vertical` `stat-card` (`y: 288..406`), lift `lower-third` to `bottom: 792px` (`y: 978..1128`), reserve `y: 1148..1244` for Montserrat captions; add subtle architectural grid/vignette, glass borders, and optional `bg_image` / `book_cover` episode vars (VO/licensed audio muxed post-render via FFmpeg or NLE because HyperFrames `0.10.15` reads static authored `<audio src>` only); forbid `coastline_logo.svg` on PME content and enforce zero em dashes across all video copy. | Visual audit on real 4K footage showed `y: 304..540` stat cards hit seated hairlines and `bottom: 688px` overlapped lower captions; `n=1,188` multi-platform calibration (FB `300`, IG `241`, LI `468`, TikTok `38`, YouTube `141`) backs studio depth, real footage, and zero-placeholder thumbnails. |
| 2026-12-07 | **v1.5 mobile typography and placement** | Coastline titles use Montserrat Black, PME titles use uppercase Oswald Bold and both brands use Montserrat ExtraBold captions. Mode A chips start at x=120. Mode B shows the name first, then the stat, with centered 64 px captions below. | The stagger keeps the name off the chin during punch-ins. Short, width-checked cues clear the TikTok rail without shifting the caption center. |

## Brand evidence

| Source | What it gives |
|---|---|
| CE Brand Guidelines V3, 2025 (OneDrive: Content and IP Library, Brand and Template System, 00_Brand Guidelines) | Primary palette Black #333333, Gray #8A8A8A, White #F5F5F5. Secondary palette Blue Sapphire #126180, Yellow Tuscany #F6B51F, Imperial Red #ED2939. Typefaces Montserrat (primary) and Abril Fatface (secondary). Logo construction, clear space X, monochrome logo variants. Partner-brand colors #5E17EB, #00BF63, #F77F00, #5271FF. |
| CE New Branding logo assets, Q4 2023 (OneDrive: Documents - Marketing) | Official, Horizontal, Vertical, Logo Mark and Sub-brand SVGs, positive and negative, with and without clear space (SA); `Official_White..svg` for dark backgrounds and `Official SA.svg` for light backgrounds. |
| PME book cover (Drive) | Midnight #000322 and gradient start #0B1A4A. Tri-color rule matching the guide's secondary palette. |
| Muse Social Format Reference (Drive) | Opening card legible on mute, every card earns the next, respect safe areas |
| Coastline empirical social calibration (2026, `n=1,188` posts) | Bimodal IG/TikTok duration curve (`<=12s` tight loop vs `45–65s` spoken commentary; `13–25s` trough), mute-first 3s hold threshold, and visual cadence targets. |
| Superseded: identity package 12CE006 (2012) and pre-2023 logo files | PANTONE 8223 C #00597C, PANTONE 311 U #63B8D2, Cool Gray 9, gold #FECF52, Trade Gothic LT Std. History only. |

Note: the guide prints Yellow Tuscany's RGB as 256, 181, 31. 256 is not a valid value; the hex #F6B51F (246, 181, 31) is used.

## Contrast checks (WCAG 2.x)

| Pair | Ratio | Use |
|---|---|---|
| White #F5F5F5 on charcoal #333333 | 11.6:1 | Any text (including `.stat-label` and `.ec-line2` via `var(--ink)`) |
| Yellow #F6B51F on charcoal | 6.9:1 | Any text (accent words, numbers) |
| Charcoal on yellow | 6.9:1 | Caption chips |
| White on Blue Sapphire #126180 | 6.3:1 | Evidence tags |
| Charcoal on White | 11.6:1 | Light-mode text |
| Blue Sapphire on White | 6.3:1 | Light-mode headings and data |
| Gray #8A8A8A on charcoal | 3.7:1 | Large text / muted rules only (never for small labels or `.stat-label`/`.ec-line2`) |
| Gray on White | 3.2:1 | Large text only |
| Yellow on Blue Sapphire | 3.8:1 | Large text only |
| White #FFFFFF on Imperial Red #ED2939 | 4.2:1 | Large text only (bold warning tag) |
| Blue Sapphire on charcoal | 1.8:1 | Never as text (data fills only) |
| Imperial Red on charcoal | 2.99:1 | Never as text |
| Yellow text on White | 1.7:1 | Never as text (filled block only) |
| PME red #ED2939 on midnight #000322 | 4.8:1 | Large text only (hook accent word, stat number) |

## Never list
1. Invented copy, slogans, taglines, CTAs, quotes, or on-screen text not in the approved script.
2. Unverified metrics shown as fact. Demo numbers carry "Illustrative figures". Real numbers carry a source. Missing evidence stays **Pending**.
3. Client street addresses, unit numbers, tenant names, or internal staff names.
4. Legal topics (AB 1482, rent control, eviction, just cause, fair housing) without the CA disclaimer card.
5. Em dashes or a hyphen in “move out” in Coastline or PME video copy, captions, overlays, or Facebook posts.
6. Yellow as text on light backgrounds, or Blue Sapphire as text on charcoal.
7. Colors outside the V3 guide palette, including the retired 2012 blue and gold.
8. Text outside the 9:16 universal safe zone (`upper` 288..840 vertical × 120..888 horizontal; `lower` 840..1248 vertical × 120..780 horizontal) or 16:9 80% title-safe (108..972 vertical × 192..1728 horizontal).
9. Imperial Red in Coastline videos except warnings. PME red belongs only to PME content.
10. Recolored, stretched, or redrawn logos.
11. Generated-motion tells: creeping `scale` on landed headlines/endcards, uniform scene opacity crossfades, frame-0 rule specks, or empty frame-0 compositions (`first_frame_empty`).
12. Music, footage, or images without a license on file.

## Open items
- [x] Review the written brand guide and reconcile hex values, typefaces and logo clear space (v1.2).
- [x] Place the Coastline SVG logos (`Official_White..svg` as `coastline_logo.svg` for dark mode, `Official SA.svg` as `coastline_logo_light.svg` for light mode) into local gitignored template `assets/` folders (v1.3).
- [x] Trade Gothic licensing: moot. The V3 guide uses Montserrat, so Trade Gothic is retired.
- [ ] Minimum logo size: **Pending**. The V3 guide does not set one.
- [ ] PME logo: **Pending**. None found in OneDrive. The end card uses the typographic cover title.
- [ ] Decide on a licensed music source, or no music at all.
