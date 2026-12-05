# Assets (local only, gitignored)

Brand logos are private files. Copy them into this folder locally and never commit them (`video/.gitignore` excludes everything here except this `README.md`).

| File | Source | Used by |
|---|---|---|
| `coastline_logo.svg` | Brand Assets: `Official_White..svg` (white monochrome wordmark for dark surfaces) | Coastline end screen |
| `coastline_logo_light.svg` | Brand Assets: `Official SA.svg` (charcoal monochrome wordmark for light surfaces, clear space included) | Light-mode cards |
| `pme_logo.svg` | None on file yet. Add one here if a PME logo is made. | PME end screen (optional) |

Logo rules (CE Brand Guidelines V3, 2025): monochrome only, never recolored or stretched, clear space X on every side (X = height of the wordmark `c` or `e`).

With `"logo": ""` in the episode file (or if the local SVG is absent), the end screen automatically falls back to the crisp Montserrat Bold uppercase typographic lockup.

## YouTube End-Screen Placement Zones

All text and logos in `compositions/endscreen.html` stay inside 80% title-safe (`x: 192..1728, y: 108..972`) and occupy only the left column (`x: 192..1052, y: 108..852`):

- **Bottom clearance:** `y: 860..1080` (`220px`) reserved for YouTube playback controls and captions.
- **Right-side widget zone:** `x: 1120..1728, y: 140..840` reserved for YouTube Studio end-screen video cards and the subscribe element during the final 20 seconds.
