---
name: Coastline Equity
version: 1.2.0
source: CE Brand Guidelines V3, 2025
mode_default: dark
colors:
  charcoal: "#333333"    # Black, primary palette (dark background)
  gray: "#8A8A8A"        # Gray, primary palette (rules, large labels only)
  white: "#F5F5F5"       # White, primary palette
  sapphire: "#126180"    # Blue Sapphire, secondary palette (data, tags)
  yellow: "#F6B51F"      # Yellow Tuscany, secondary palette (accent)
  red: "#ED2939"         # Imperial Red, secondary palette (warnings only in Coastline videos)
pme:
  midnight: "#000322"
  red: "#ED2939"
  yellow: "#F6B51F"
  rule: ["#126180", "#F6B51F", "#ED2939"]
fonts:
  title: { family: Montserrat, weight: 700, transform: uppercase }
  body: { family: Montserrat, weight: 500 }
  mono: { family: JetBrains Mono, weight: 700 }
  secondary: { family: Abril Fatface, use: "sub-brand names only; not used in current templates" }
logo:
  on_dark: assets/coastline_logo.svg        # Official Negative SA
  on_light: assets/coastline_logo_light.svg # Official SA
  clear_space: "X on every side, X = height of the wordmark c or e"
type_px_1080w: { hook: 104, headline: 76, caption: 50, stat: 200, label: 32, min: 28 }
safe_zone_9x16: { top: 288, bottom: 1248, left: 120, right: 888 }
motion: { in: "0.4s power2.out", out: "0.35s power2.in", change_every: "3-5s" }
---

# Coastline Frame Spec (HyperFrames)

## Look
Calm, institutional and operator-grade. Southern California multifamily and commercial property management, family-owned since 1972. The graphics should look like a well-run building: orderly and legible, with nothing flashy. Charcoal and white lead, Yellow Tuscany points at the one thing that matters, and Blue Sapphire carries data.

## Do
- Render **only** the exact script text supplied. No other words on screen.
- Dark mode is a flat charcoal #333333 background with White #F5F5F5 text, Yellow Tuscany accents and Blue Sapphire data. Use it for Reels, Shorts and overlays.
- Light mode is White #F5F5F5 with charcoal headings and body, Blue Sapphire data, and yellow only as a filled block. Use it for LinkedIn cards.
- Set titles in Montserrat Bold 700 uppercase, supporting lines in Montserrat Medium, and numbers in JetBrains Mono.
- Caption chips are yellow with charcoal text. Evidence tags are Blue Sapphire with white text.
- Overlay panels are charcoal at 92% opacity with a yellow edge bar.
- Use the official logo files only: negative on dark, positive on light, with clear space X on every side.
- One idea per card. Change the visual every 3 to 5 seconds and hook within 3 seconds.
- Keep all text inside the 9:16 safe zone, with the caption bottom edge at or above y 1248.
- Demo numbers show "Illustrative figures". Real numbers show their source, or "Source pending" (Imperial Red tag) until one is supplied.
- For PME (book) content, switch to the PME sub-brand: midnight gradient, Imperial Red accent, tri-color rule.

## Don't
- Invent slogans, taglines, CTAs, statistics, or quotes.
- Show client addresses, unit numbers, tenant names, or internal staff names.
- Use colors outside the V3 guide palette. The 2012 blue #00597C and gold #FECF52 are retired.
- Set yellow as text on light backgrounds, or Blue Sapphire as text on charcoal.
- Recolor, stretch, or redraw the logo.
- Use bounce, elastic, spin, glitch, or emoji effects.
- Use Imperial Red in Coastline videos, except as a warning.
- Cover legal topics (AB 1482, rent control, eviction, just cause, fair housing) without the CA disclaimer card: "General information only, not legal advice. Consult a California attorney."
