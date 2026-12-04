# Coastline Visual Design Spec: Decision Log

Status: **Draft for review** · Machine spec: `design.json` · Agent frame: `frame.md` · Governing source: **CE Brand Guidelines V3, 2025**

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
| 2026-12-03 | **v1.2 logos** | Official Negative SA.svg on dark and Official SA.svg on light, both local only and gitignored. No PME logo exists, so PME keeps the typographic cover title. | Official SVGs from the Q4 2023 rebrand. The SA versions include the clear space. |
| 2026-12-03 | **v1.2 type sizes** | Hook 112 to 104 px, headline 80 to 76 px, wordmark lockup 96 to 88 px | Montserrat is wider than Oswald. The smaller sizes keep lines inside the 768 px safe width. |

## Brand evidence

| Source | What it gives |
|---|---|
| CE Brand Guidelines V3, 2025 (OneDrive: Content and IP Library, Brand and Template System, 00_Brand Guidelines) | Primary palette Black #333333, Gray #8A8A8A, White #F5F5F5. Secondary palette Blue Sapphire #126180, Yellow Tuscany #F6B51F, Imperial Red #ED2939. Typefaces Montserrat (primary) and Abril Fatface (secondary). Logo construction, clear space X, monochrome logo variants. Partner-brand colors #5E17EB, #00BF63, #F77F00, #5271FF. |
| CE New Branding logo assets, Q4 2023 (OneDrive: Documents - Marketing) | Official, Horizontal, Vertical, Logo Mark and Sub-brand SVGs, positive and negative, with and without clear space (SA) |
| PME book cover (Drive) | Midnight #000322 and gradient start #0B1A4A. Tri-color rule matching the guide's secondary palette. |
| Muse Social Format Reference (Drive) | Opening card legible on mute, every card earns the next, respect safe areas |
| Superseded: identity package 12CE006 (2012) and pre-2023 logo files | PANTONE 8223 C #00597C, PANTONE 311 U #63B8D2, Cool Gray 9, gold #FECF52, Trade Gothic LT Std. History only. |

Note: the guide prints Yellow Tuscany's RGB as 256, 181, 31. 256 is not a valid value; the hex #F6B51F (246, 181, 31) is used.

## Contrast checks (WCAG 2.x)

| Pair | Ratio | Use |
|---|---|---|
| White #F5F5F5 on charcoal #333333 | 11.6:1 | Any text |
| Yellow #F6B51F on charcoal | 6.9:1 | Any text (accent words, numbers) |
| Charcoal on yellow | 6.9:1 | Caption chips |
| White on Blue Sapphire #126180 | 6.3:1 | Evidence tags |
| Charcoal on White | 11.6:1 | Light-mode text |
| Blue Sapphire on White | 6.3:1 | Light-mode headings and data |
| Gray #8A8A8A on charcoal | 3.7:1 | Large text only (32 px+ labels) |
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
5. Em dashes in Facebook copy.
6. Yellow as text on light backgrounds, or Blue Sapphire as text on charcoal.
7. Colors outside the V3 guide palette, including the retired 2012 blue and gold.
8. Text outside the 9:16 safe zone (288 to 1248 vertical, 120 to 888 horizontal).
9. Imperial Red in Coastline videos except warnings. PME red belongs only to PME content.
10. Recolored, stretched, or redrawn logos.
11. Music, footage, or images without a license on file.

## Open items
- [x] Review the written brand guide and reconcile hex values, typefaces and logo clear space (v1.2).
- [ ] Copy the Coastline SVG logos into each template's `assets/` folder (local only, never committed). Located in OneDrive: Documents - Marketing / MARKETING Q4 2023 / CE New Branding / Logo Assets. **Pending** OneDrive download on the desktop machine.
- [x] Trade Gothic licensing: moot. The V3 guide uses Montserrat, so Trade Gothic is retired.
- [ ] Minimum logo size: **Pending**. The V3 guide does not set one.
- [ ] PME logo: **Pending**. None found in OneDrive. The end card uses the typographic cover title.
- [ ] Decide on a licensed music source, or no music at all.
