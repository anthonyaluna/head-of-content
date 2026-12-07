# Coastline Equity & PME: Multi-Platform Video Coverage Specification (v1.4)

**Scope:** Reels (Instagram & Facebook), TikTok, YouTube Shorts, YouTube Long-Form, Transparent Talking-Head Overlays (16:9 & 9:16), and Supporting Social Static/Carousel Formats.

---

## 1. Live Calibrated Performance Benchmarks (`n=1,188` Coastline Posts)

Grounded in Coastline's calibrated platform dataset (`300` Facebook, `241` Instagram, `468` LinkedIn, `38` TikTok, `141` YouTube) and June Instagram Performance OS Baseline:
- **Facebook (`300` posts, baseline AVS `18.81`):** Image `1.387x`, Reel `1.172x`; micro `<15s` loops deliver `1.637x` lift and mid `36–65s` commentary delivers `1.152x`; `contrarian_pattern_break` (`1.328x`) and `data_metric_lead` (`1.154x`) lead hooks.
- **Instagram (`241` posts, baseline AVS `17.56`):** Carousel `1.036x`, Reel `0.997x`; strong bimodal split between `<=12s` micro loops (`1.109x`) / `45–65s`–`121–180s` founder commentary (`0.953x–1.497x`) vs the `15–35s` trough (`0.697x`). Highest-intent topics: business/family delegation & presence, local commercial reality, property-tax/insurance owner math, and management standards (`5/5` lead value).
- **TikTok (`38` posts, baseline AVS `22.83`):** `36–55s` mid commentary leads (`1.150x`), backed by `tactical_framework` (`1.084x`) and `contrarian_pattern_break` (`1.061x`).
- **LinkedIn (`468` posts, baseline AVS `20.56`):** Native Video leads all formats (`1.310x`), ahead of PDF Carousel (`1.280x`).
- **YouTube (`141` posts, baseline AVS `18.68`):** Curiosity questions (`1.066x`), tactical frameworks (`1.061x`), and metric-led breakdowns (`1.024x`) lead hook lifts.

---

## 2. Platform & Format Coverage Matrix

| Platform / Format | Canvas & FPS | Safe Zone (`px`) | Target Runtime & Pacing | Hook & Payoff Rules | Coastline / PME Template | v1.2 Status -> v1.4 Closure |
|---|---|---|---|---|---|---|
| **Instagram Reels** | `1080×1920` (9:16), 30fps | Upper (`y: 288..840`): `x: 120..888`<br>Lower (`y: 840..1248`): `x: 120..780` | **Mode A:** `10–12s` tight data loop<br>**Mode B:** `45–65s` spoken commentary<br>*(Avoid `13–25s` dead zone)* | 0–3s mute-readable hook; Trial Reels 24h graduation targets: `>=62%` 3s hold, `>=1.5%` DM sends/reach | `reel-data` (Mode A) + `overlay-vertical` (Mode B talking head) | **v1.2:** 15s trough, no vertical overlay<br>**v1.4:** Closed (`reel-data` 12s depth + collision-free `overlay-vertical`) |
| **Facebook Reels** | `1080×1920` (9:16), 30fps | Same universal 9:16 two-band box | `<15s` quick proof OR `36–65s` operator commentary | Mute-first high-contrast captions; **zero em dashes** in FB copy; `>=65%` 3s hold target | `reel-data` + `overlay-vertical` | **v1.2:** 15s edge, faint labels<br>**v1.4:** Closed (12s loop, `var(--ink)` labels, Montserrat captions) |
| **TikTok** | `1080×1920` (9:16), 30fps | Upper (`y: 240..840`): `x: 120..960`<br>**Lower (`y: 840..1260`): `x: 120..780`** | `6–12s` punchy clip, `36–55s` core commentary, or `62–110s` deep story | Tri-Modal 0–3s SEO (spoken + OCR + caption keyword); **zero third-party watermarks**; `>=70%` completion gate on short clips | `reel-data` + `overlay-vertical` | **v1.2:** 3 right-rail warnings (`x=888 > 780`)<br>**v1.4:** Closed (`0` warnings on `--safe-zone tiktok --strict`) |
| **YouTube Shorts** | `1080×1920` (9:16), 30fps | `x: 48..888`, `y: 288..1248` *(covered by universal 9:16 box)* | `18–35s` optimal spoken target (`10–12s` acceptable for micro-data loops) | Value payoff within `<=5s`; `>=76%` viewed-vs-swiped target; clean loop reset | `reel-data` + `overlay-vertical` | **v1.2:** Passed safe zone, lacked talking-head overlay<br>**v1.4:** Closed (`0` warnings + `overlay-vertical`) |
| **YouTube Long-Form** | `1920×1080` (16:9), 30fps | **80% title-safe:** `x: 192..1728`, `y: 108..972`<br>**End-screen clearance:** bottom `220px` + right video/subscribe card zone (last `20s`) | `8–18 min` deep dives; chapter bumpers `3–4s`, metric callouts `4s`, end screens `4–20s` | No slow logo intros; open on stakes/outcome; visual state change every 15–30s via chapters & overlays | `youtube-longform` + `overlay-lower-third` | **v1.2:** No long-form pack; lower third breached 80% title-safe<br>**v1.4:** Closed (`youtube-longform` w/ 3D book cover + fixed `overlay-lower-third`) |
| **16:9 Talking-Head Overlay** | `1920×1080` (16:9), 30fps, alpha | 80% title-safe (`192..1728`, `108..972`) | `6s` modular drop-in (ProRes 4444 `.mov` for NLE + VP9 `.webm` for web) | Frame 0 non-empty (`lt-bar` visible at `t=0s`), crisp `expo.out` / `power3.in` | `overlay-lower-third` | **v1.2:** 3 safe-zone + 1 `first_frame_empty` warnings<br>**v1.4:** Closed (`0` errors, `0` warnings) |
| **9:16 Talking-Head Overlay** | `1080×1920` (9:16), 30fps, alpha | Universal `x: 120..780`, `y: 288..1248` | `6s` modular drop-in (ProRes 4444 `.mov` + VP9 `.webm`) | Clears IG/TikTok/Shorts UI overlays simultaneously; includes bounded top stat pill (`y: 288..406`) and lifted lower-third (`y: 978..1128`) | `overlay-vertical` | **v1.2:** Missing<br>**v1.4:** Closed (collision-free 3-band layout, `0` warnings across all 3 vertical zones) |
| **YouTube Thumbnails** | `1280×720` (16:9), static PNG/JPG (`<=2 MB`) | `48px` outer margin; avoid bottom-right timestamp badge (`200×80px`) | Static high-contrast frame | 3–5 words max, Montserrat Bold uppercase, CE V3 palette, human expression + single focal number | Live Figma masters (`vduJLI73JVV0EKDfso8tx2`) + `open-design-social-post` (`yt-thumbnail`) / Canva Brand Kit | **v1.2:** Documented in guide only<br>**v1.4:** Closed (publish-ready photography, 3D cover, Coastline White SVG, zero placeholders) |
| **LinkedIn / IG Static & Carousel Cards** | `1080×1350` (4:5) & `1080×1080` (1:1), light mode | `48–80px` margin | Multi-slide carousel (`6–8` slides) or single stat card | Light mode `#F5F5F5` bg, `#333333` ink, `#126180` data fills, `#F6B51F` accent chip w/ `#333333` text | `open-design-social-post` (`ig-portrait` / `ig-square`) & Canva Brand Templates | **v1.2:** Mentioned in `design.json`<br>**v1.4:** Verified via Open Design preflight (`0` errors) + Canva Brand Kit alignment |

---

## 3. Two-Band Universal 9:16 Safe-Zone Rule

Rather than shrinking top headlines to fit TikTok's lower-right rail (which would crush large uppercase words like `MANAGEMENT` on PME covers), v1.4 locks a **two-band 9:16 universal safe box** that satisfies **Instagram Reels, Facebook Reels, TikTok, and YouTube Shorts simultaneously**:

- **Upper Band (`y: 288..840`, `x: 120..888`, width `768px`):** Reserved for bold display headlines (`hook`), stat numbers (`stat`), and brand lockups (`endcard`). Clears top platform chrome (`288px`) and IG/Shorts right edges (`888px`) while sitting above TikTok's action button stack (`y >= 840`).
- **Lower Band (`y: 840..1248`, `x: 120..780`, width `660px`):** Mandatory for burned-in captions (`.cap-band`), multi-row bar charts (`.rows`), and vertical talking-head lower thirds (`overlay-vertical`). Clears TikTok's right-rail icons (`x > 780`) AND all vertical bottom caption/audio chrome (`y > 1248`).

---

## 4. Remaining External / NLE Production Scope (Intentionally Outside HyperFrames Templates)

1. **Live Camera Footage, Color Grading & Multi-Cam Switching:** Captured and assembled in Premiere Pro / CapCut Desktop; HyperFrames supplies drop-in ProRes 4444 `.mov` alpha overlays (`overlay-lower-third`, `overlay-vertical`) and full-screen motion cards (`reel-data`, `youtube-longform`).
2. **Voiceover / Licensed Audio Beds & Loudness Normalization:** Audio tracks require verified licenses on file (`design.json` `music: "none-unless-licensed"`). HyperFrames `0.10.15` supports `normalize-audio` and `beats` analysis when licensed audio is added to an episode.
3. **Platform-Native End-Screen Interactive Elements (YouTube Studio) & Trial Reels Graduation (Instagram):** Interactive subscribe/video cards are attached in YouTube Studio inside the reserved clearance zones left empty by `youtube-longform/compositions/endscreen.html`.
4. **Photographic Thumbnails & Carousel Exports:** Authored in our live Figma thumbnail masters (`Coastline & PME Video Thumbnails`), Canva (`Coastline Brand Style Guide` / `PME` Brand Kits), or Open Design (`ig-portrait`, `ig-square`, `yt-thumbnail`), keeping visual parity with `design.json` v1.4.0 tokens.
