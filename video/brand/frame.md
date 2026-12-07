---
name: Coastline Equity
version: 1.5.0
source: CE Brand Guidelines V3, 2025
mode_default: dark
colors:
  charcoal: "#333333"    # Black, primary palette (dark background)
  gray: "#8A8A8A"        # Gray, primary palette (rules, muted accents only; use --ink on .stat-label/.ec-line2)
  white: "#F5F5F5"       # White, primary palette
  sapphire: "#126180"    # Blue Sapphire, secondary palette (data, tags)
  yellow: "#F6B51F"      # Yellow Tuscany, secondary palette (accent)
  red: "#ED2939"         # Imperial Red, secondary palette (warnings only in Coastline videos)
pme:
  title: { family: Oswald, weight: 700, transform: uppercase }
  midnight: "#000322"
  red: "#ED2939"
  yellow: "#F6B51F"
  rule: ["#126180", "#F6B51F", "#ED2939"]
fonts:
  title: { family: Montserrat, weight: 900, transform: uppercase, tracking: -0.02em }
  body: { family: Montserrat, weight: 500 }
  caption: { family: Montserrat, weight: 800, tracking: -0.02em }
  metrics: { family: Montserrat, weight: 700, numerals: tabular-nums }
  secondary: { family: Abril Fatface, use: "sub-brand names only; not used in current templates" }
logo:
  on_dark: assets/coastline_logo.svg        # Official_White..svg
  on_light: assets/coastline_logo_light.svg # Official SA.svg
  clear_space: "X on every side, X = height of the wordmark c or e"
type_px_1080w: { hook: 104, headline: 76, caption: 64, stat: 200, label: 32, min: 28 }
safe_zone_9x16:
  reels: { top: 288, bottom: 1248, left: 120, right: 888 }
  universal_upper: { top: 288, bottom: 840, left: 120, right: 888 }   # 768 px wide for large titles
  universal_lower: { top: 840, bottom: 1248, left: 120, right: 780 }  # 660 px wide clearing TikTok right rail
  overlay_vertical_bands: { stat_card: "288..406", speaker_face: "420..940", lower_third: "1040..1150", captions: "1165..1244" }
  shorts: { top: 288, bottom: 1248, left: 48, right: 888 }
safe_zone_16x9:
  title_safe_80pct: { top: 108, bottom: 972, left: 192, right: 1728 }
  youtube_endscreen_clearance: { bottom_clearance_px: 220, last_seconds: 20 }
duration_bimodal_s: { short_loop_mode_a: "10-12s", spoken_mode_b: "45-65s", avoid_dead_zone: "13-25s" }
motion:
  arrival: "0.35-0.50s expo.out / power4.out"
  exit: "power3.in (40-50% shorter than arrival)"
  landed_titles: "dead-still (zero creeping scale)"
  transitions: "hard card rhythm (no scene opacity crossfades)"
  frame_0: "hook + first caption visible at t=0; no rule specks or first_frame_empty"
  change_every: "3-5s"
---

# Coastline Frame Spec (HyperFrames)

## Look
Calm, institutional and operator-grade. Southern California multifamily and commercial property management, family-owned since 1972. The graphics should look like a well-run building: orderly and legible, with nothing flashy. Charcoal and white lead, Yellow Tuscany points at the one thing that matters, and Blue Sapphire carries data.

## Do
- Render **only** the exact script text supplied. No other words on screen.
- Dark mode is a flat charcoal #333333 background with White #F5F5F5 text, Yellow Tuscany accents and Blue Sapphire data. Use it for Reels, TikTok, Shorts, YouTube long-form graphics, and overlays.
- Light mode is White #F5F5F5 with charcoal headings and body, Blue Sapphire data, and yellow only as a filled block. Use it for LinkedIn cards.
- Use uppercase Montserrat Black (900) with `-0.02em` tracking for Coastline titles. Switch only PME display titles to uppercase Oswald Bold (700). Use Montserrat for both brands’ body text (500), tabular metrics (700) and captions (800).
- Use `var(--ink)` (`#F5F5F5` on Coastline dark, `#FFFFFF` on PME) on `.stat-label` and `.ec-line2` instead of dim muted gray so labels remain legible on phone screens.
- Left-align Mode A caption chips with the headline and bars at `x=120`. Cap the width at 660 px. Use charcoal on yellow for Coastline and midnight on white for PME.
- Overlay panels are charcoal at 92% opacity with a yellow edge bar.
- Use the official monochrome logo files only: `Official_White..svg` (`assets/coastline_logo.svg`) on dark and `Official SA.svg` (`assets/coastline_logo_light.svg`) on light, with clear space X on every side. For `brand: "pme"`, use the stacked PME typographic wordmark and optional `book_cover` (`assets/pme_book_cover.png`), never Coastline's logo.
- In Mode B, hold the name on the torso at `y 1040..1150` from 0.0 to 3.2s. Leave a 0.2s gap, then show the stat at `y 288..406` from 3.4 to 7.5s. Check the tightest crop for hair and chin clearance.
- Burn one line of up to three words at `y 1165..1244` with Montserrat ExtraBold at 64 px (62–66 px), centered at `x=540`. Set ASS alignment 2, MarginL=150, MarginR=150 and MarginV=676. Split cues when the rendered text including outline exceeds 480 px.
- Check automatic transcripts against the recording before grouping words. Correct the verified mishearing “we were” to “we're” and the glued phrase “amenities-you” to “amenities, you” only where the audio supports them. Always write “move out” as two words without a hyphen. Use no em dashes.
- Optional episode depth variables (`bg_image`, `book_cover`) may be supplied on local gitignored runs behind the calibrated dark scrim while keeping text contrast >= 4.5:1 AA and zero em dashes anywhere in on-screen text (mux VO or licensed audio post-render via FFmpeg/NLE).
- Follow the two-band universal 9:16 safe zone: `768 px` upper band (`x: 120..888, y: 288..840`) for large `104px`/`96px` titles, and `660 px` lower band (`x: 120..780, y: 840..1248`) for captions, breakdown bars, and lower overlays so nothing hits TikTok's right rail.
- Keep all 16:9 overlays, lower thirds, and YouTube long-form graphics inside 80% title-safe (`192 px` horizontal, `108 px` vertical: `x: 192..1728, y: 108..972`), and preserve bottom `220 px` clearance in the final 20s of YouTube long-form videos for end-screen widgets.
- Follow the bimodal short-form duration rule: ship **Mode A (`10–12s` tight loop)** or **Mode B (`45–65s` spoken commentary)**; exit the `13–25s` empirical dead zone.
- Use role-based motion discipline: `expo.out` or `power4.out` arrivals, `power3.in` exits `40–50%` shorter, dead-still landed titles, crisp card boundaries, and a loop bridge back to Frame 0.
- Keep Frame 0 publication-ready: the hook, hook rule, and first caption (or overlay anchor bar) must be visible cleanly at `t=0` with no frame-0 specks (`scaleX: 0.15`) and no `first_frame_empty`.
- End cards hold verified brand facts only (Coastline: family-owned since 1972, Southern California multifamily and commercial property management; PME: the book title, subtitle, and author) with zero invented CTAs or slogans.
- Demo numbers show "Illustrative figures". Real numbers show their source, or "Source pending" (Imperial Red tag) until one is supplied.
- For PME (book) content, switch to the PME sub-brand: midnight gradient, Imperial Red accent, tri-color rule.

## Don't
- Invent slogans, taglines, CTAs, statistics, or quotes.
- Show client addresses, unit numbers, tenant names, or internal staff names.
- Use colors outside the V3 guide palette. The 2012 blue #00597C and gold #FECF52 are retired.
- Set yellow as text on light backgrounds, or Blue Sapphire as text on charcoal.
- Recolor, stretch, or redraw the logo, or use `Official Negative SA.svg` (black cutout) on dark backgrounds.
- Apply creeping `scale` (`1 -> 1.03`) to landed headlines or end cards, uniform `power2.out` fade-slide across every card, or scene opacity crossfades.
- Leave frame-0 dot artifacts or empty `t=0` frames (`first_frame_empty`), or place text/bars past `x=780` below `y=840` in 9:16 or outside 80% title-safe in 16:9.
- Use bounce, elastic, spin, glitch, or emoji effects.
- Use Imperial Red in Coastline videos, except as a warning.
- Cover legal topics (AB 1482, rent control, eviction, just cause, fair housing) without the CA disclaimer card: "General information only, not legal advice. Consult a California attorney."
