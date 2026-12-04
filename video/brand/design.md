# Coastline Visual Design Spec: Decision Log

Status: **Draft for review** · Machine spec: `design.json` · Agent frame: `frame.md`

## Decisions

| Date | Decision | Choice | Why |
|---|---|---|---|
| 2026-12-03 | Palette structure | Dual-mode: dark for video, light for LinkedIn | Strong on mute in Reels, calm and native in the LinkedIn feed |
| 2026-12-03 | Typography | Oswald 700 uppercase titles, Montserrat 500 body, JetBrains Mono numbers | Oswald is the free stand-in for the Trade Gothic logo face. Montserrat and Oswald are on coastlineequity.net. All three are bundled in HyperFrames. |
| 2026-12-03 | Caption placement | Lower-middle, bottom edge at or above y 1248 | Clear of the IG/TikTok handle, caption and button UI |
| 2026-12-03 | Overlay format | ProRes 4444 MOV for editing, VP9 WebM for web | Both keep alpha. Premiere and CapCut read ProRes alpha reliably. |
| 2026-12-03 | **v1.1 brand match** | Primary background moved from harbor navy #001725 to **brand blue #00597C** (PANTONE 8223 C), with deep blue #003A5E and Cool Gray 9 added | Matches the identity package and current logos. Navy was a website footer color, not a brand color. |
| 2026-12-03 | **End-card brands** | Coastline Equity or Property Management Excellence, chosen per video | PME gets its own sub-brand palette from the book cover |

## Brand evidence

| Source | What it gives |
|---|---|
| Identity package 12CE006 (2012, Drive) | PANTONE 8223 C (metallic blue), PANTONE 311 U (sky), PANTONE Cool Gray 9 U, Trade Gothic LT Std Bold No. 2 |
| Current logo files (Drive) | Digital blue #00597C, sky #63B8D2, gold #FECF52 C arc |
| coastlineequity.net | #01587C, #003A5E, #CCDEE5, #E8EEF3, #FAFAFA; Montserrat, Oswald |
| PME book cover (Drive) | Midnight #000322, red #EB2B3A, tri-color rule #166180 / #F5B41C / #EB2B3A |
| Muse Social Format Reference (Drive) | Opening card legible on mute, every card earns the next, respect safe areas |

## Contrast checks (WCAG 2.x)

| Pair | Ratio | Use |
|---|---|---|
| White on blue #00597C | 7.7:1 | Any text |
| Gold on blue | 5.2:1 | Any text |
| Tint #CCDEE5 on blue | 5.6:1 | Any text |
| Sky on blue | 3.4:1 | Large text (48px+ bold) only |
| White on deep blue #003A5E | 11.9:1 | Any text |
| Deep blue on gold | 8.1:1 | Caption chips |
| Deep blue on sky | 5.3:1 | Tags |
| Blue on paper #FAFAFA | 7.4:1 | Light-mode headings |
| Cool Gray 9 on paper | 4.25:1 | Large labels only |
| Sky on white | 2.25:1 | Never as text |
| Gold text on paper | 1.4:1 | Never as text (filled block only) |
| PME red #EB2B3A on midnight #000322 | 4.8:1 | Large text only (hook accent word, stat number) |

## Never list
1. Invented copy, slogans, taglines, CTAs, quotes, or on-screen text not in the approved script.
2. Unverified metrics shown as fact. Demo numbers carry "Illustrative figures". Real numbers carry a source. Missing evidence stays **Pending**.
3. Client street addresses, unit numbers, tenant names, or internal staff names.
4. Legal topics (AB 1482, rent control, eviction, just cause, fair housing) without the CA disclaimer card.
5. Em dashes in Facebook copy.
6. Sky or gold as small text on light backgrounds.
7. Near-black navy as a full background.
8. Text outside the 9:16 safe zone (288 to 1248 vertical, 120 to 888 horizontal).
9. Red in Coastline videos except warnings. PME red belongs only to PME content.
10. Recolored, stretched, or redrawn logos.
11. Music, footage, or images without a license on file.

## Open items
- [ ] Review the written brand guide in the OneDrive Content/IP folders, and reconcile hex values, clear space and minimum logo size.
- [ ] Get SVG logos for Coastline and PME from OneDrive.
- [ ] Confirm whether Trade Gothic is licensed for video use on the desktop machine.
- [ ] Decide on a licensed music source, or no music at all.
