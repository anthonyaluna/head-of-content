# Video Design System — Tooling Upgrade, Skill/MCP Verification & Plugin Evaluation (v1.3)

**Audit Date:** 2026-12-05
**HyperFrames Target Version:** `0.10.15` (upgraded from `0.10.11`)

---

## 1. HyperFrames `0.10.15` Upgrade & Skill Surface Sync

### 1.1 Template & Workflow Pin Upgrades
- Updated all template `package.json` CLI invocations from `hyperframes@0.10.11` to `hyperframes@0.10.15` across:
  - `video/templates/reel-data/package.json`
  - `video/templates/overlay-lower-third/package.json`
  - `video/templates/overlay-vertical/package.json` (new)
  - `video/templates/youtube-longform/package.json` (new)
- Updated `video/desktop-hybrid-workflow.md` to `0.10.15` and documented new `0.10.15` capabilities:
  - Strict multi-platform safe-zone checks (`check --safe-zone reels|tiktok|shorts|standard --strict`)
  - Automated `--craft` & `--contrast` WCAG auditing
  - Declarative `index.motion.json` (`"version": 1`, `appearsBy`, `before`, `staysInFrame`, `keepsMoving`)
  - `snapshot --review` multi-timestamp contact sheets
  - Audio analysis/loudness tooling (`beats`, `audio`, `normalize-audio`) for episodes with licensed tracks.

### 1.2 Local Agent Skill Surface Sync (`v0.10.15`)
- Verified all **6 core HyperFrames skills** (`hyperframes`, `hyperframes-cli`, `hyperframes-registry`, `media-use`, `reverse-any-video`, `style-sampling`) are installed and `current` (`coreMissing: 0`) across the local Antigravity (`~/.agents/skills`), Claude (`~/.claude/skills`), and Codex (`~/.codex/skills`) skill surfaces.
- **Codex `figma` MCP Skill Preservation:** `~/.codex/skills/figma` holds the pre-existing Codex Figma MCP skill rather than HyperFrames' optional `figma` skill. During sync, the existing Codex Figma MCP skill was preserved untouched; consequently, `hyperframes skills check` reports `figma` as hash-mismatched (`outdated`) on the Codex skill directory by design.
- **Antigravity Skill Import Boundary:** Antigravity's `skills.json` intentionally scopes `~/.codex/skills` imports via `include_only`, while loading HyperFrames skills directly from `~/.agents/skills`. No existing `skills.json` filter rules were disrupted.

---

## 2. Installed Skills & MCP Server Invocation Log

| Skill / MCP Server | Action Executed | Recorded Output / Takeaway |
|---|---|---|
| **`social-intelligence` MCP (`score_social_draft`)** | Scored full concatenated approved Reel script + captions (`layout-demo-coastline.json`) at both `15s` and `12s` across all platforms | **FB:** 90.6 (Breakout); **IG:** 80.1 (81.4 Trial Reel); **TikTok:** 83.7 (15s) / 79.3 (12s); **YT Shorts:** 78.7; **LinkedIn:** 78.3 (`first_hand_evidence` `1.18x` bonus); **X:** 76.5. Flagged DM-share prompt opportunity on IG post copy and tri-modal keyword alignment on TikTok. |
| **`social-intelligence` MCP (`diagnose_retention_dropoff`)** | Audited empirical `13–25s` IG Reels trough (`29.3%` 3s hold, `35.0%` midpoint, `26.2%` completion) | Returned **29.5 / 100** retention health, flagging two critical/high bottlenecks: `0–3s Opening Cliff` and `Final 15% Outro Abandonment` — directly validating tightening `reel-data` from `15s` to `12s` and cutting outro drag. |
| **`social-intelligence` MCP (`build_video_beat_sheet`)** | Generated 6 ranked scroll-stop hooks and second-by-second retention beat sheet for multifamily unit turnover topic | Confirmed `<0.4s` dead-air removal, 3.5s visual cadence shifts, progressive numbered checklist/bar pops for saves, and loop-bridge transitions without sign-off telegraphing. |
| **`social-intelligence` MCP (`run_eos_brand_aeo_qa_gate`)** | Evaluated full demo script through ICP, AEO, compliance, and EOS seat QA gates | Composite `62.8` (`HOLD_FOR_REVISION` expected for illustrative template demo); `0` compliance/anti-ICP/scam flags; confirms production episodes should pair the template with SoCal regional entities and spoken hooks in approved scripts. |
| **`open-design` MCP + `open-design-social-post` + `open-design-critique`** | Configured isolated external scratch workspace (outside repo), prepared brief (`od:prototype:poster-hero`, `format: ig-portrait`), built a 4:5 light-mode Coastline companion stat card (`1080×1350`), registered and ran `check_open_design_artifact`, and applied the fixed 7-area critique rubric across v1.2 frames | Companion 4:5 light card passed automated preflight (**0 errors**); visual inspection caught tight horizontal spacing between footer strings (confirming visual review beats automated preflight alone). Applied fixed critique rubric (`polish` verdict) to all four v1.2 deliverables. |
| **`canva_canva` MCP (`list-brand-kits`)** | Read-only check of authenticated Canva workspace Brand Kits | Confirmed active Brand Kits for **Coastline Brand Style Guide**, **PME**, **Owner Mindset**, **AAL Personal Brand**, and **CE (Legacy)** — providing a clear handoff lane for photographic thumbnails (`1280×720`) and multi-slide carousels while keeping motion graphics in HyperFrames. |
| **`frontend-ui-engineering` + `chrome-devtools` / Headless Chrome** | Applied CSS tabular numeral alignment (`font-variant-numeric: tabular-nums`), WCAG AA `var(--ink)` contrast fixes, two-band safe-zone geometry, and HyperFrames headless Chrome verification (`check --strict`, `snapshot --review`) | Reduced automated safe-zone/craft warnings across all templates from **7 warnings** (v1.2) to **0 errors, 0 warnings** (v1.3). |
| **`social-content-optimizer` / `social-data-calibrator` / `aal-growth-engine` / `aal-media-intelligence`** | Referenced calibrated empirical weights (`n=1,188` posts), platform scoring matrices, and Content & IP Library brand/template hierarchy | Grounded bimodal duration curve (`<=12s` vs `45–65s`), personal-vs-corporate lift (motivating `overlay-vertical`), and V3 2025 Brand Guidelines fidelity. |
| **`gemini-api-cli`** | Checked local `GEMINI_API_KEY` environment availability for multimodal video review | **SKIPPED (`GEMINI_API_KEY` unset in shell environment)** — recorded honestly without fallback fabrication. |
| **`generative_ui`** | Built self-contained interactive before/after v1.2 vs v1.3 visual review board in the local session artifact folder (base64-embedded PNGs, kept out of Git) | Verified non-zero image dimensions across all rendered comparison strips for inline executive review. |

---

## 3. Installed Plugin Inventory & Marketplace Recommendations

*Note: Agents cannot auto-install Marketplace plugins. The recommendations below are presented for optional user installation via the Agent Marketplace.*

### 3.1 Relevant Installed Plugins
- **Enabled:** `canva`, `chrome-devtools-plugin`, `coastline-core-skills`, `coastline-social-review`, `gemini-api`, `modern-web-guidance-plugin`, `semrush`, `agent-skills`.
- **Installed but Disabled:** `data-agent-kit-plugin` (candidate to enable if running structured SQL/CSV analytics calibration directly over exported social performance datasets).

### 3.2 Recommended Agent Marketplace Plugins (Not Yet Installed)

| Plugin | Marketplace Catalog ID | Recommendation & Fit for Coastline Video Workflow |
|---|---|---|
| **Figma** | `antigravity-plugins-partners/plugin/figma` | **High fit (optional):** Useful if Coastline moves static thumbnail/lower-third masters or component tokens into Figma, enabling direct design-to-HyperFrames CSS/SVG parity alongside Canva Brand Kits. |
| **Scriptivox** | `antigravity-plugins-partners/plugin/scriptivox` | **High fit for Mode B / YouTube Long-Form:** Transcribes Anthony's spoken talking-head videos and *The Owner Mindset Podcast* episodes to generate timestamped captions, chapter titles, and YouTube show notes that feed directly into `reel-data`, `overlay-vertical`, and `youtube-longform` episode JSONs. |
| **invideo** | `antigravity-plugins-partners/plugin/invideo` | **Evaluate for B-roll / rough cuts:** AI-native timeline editor for quick B-roll assembly and audio mixing on talking-head videos before dropping in HyperFrames ProRes 4444 alpha overlays. *(Not a replacement for HyperFrames brand-locked motion graphics.)* |
| **Kling AI** | `antigravity-plugins-partners/plugin/kling-ai` | **Low priority / selective B-roll only:** Useful only if Coastline wants stylized AI-generated architectural or conceptual B-roll clips; real Southern California property footage remains higher-trust for owner/investor audiences. |
