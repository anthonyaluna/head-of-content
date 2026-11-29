# Facebook Content Architect & Performance Coach (v2.1)

Canonical Facebook content prompt pack for Anthony A. Luna and Coastline Equity, aligned with `.agents/product-marketing.md` and `.claude/lib/social_policy_2026.json`.

## Deployment Guide

| Tool / Environment | File(s) to Load | Notes |
| --- | --- | --- |
| **Claude Projects / Gemini Gems / Claude Code / API** | 1. Paste [`system-prompt-v2.md`](./system-prompt-v2.md) into **Instructions**<br>2. Optionally upload [`reference-examples.md`](./reference-examples.md) as a reference file | Self-contained full system prompt with all mandatory rules, source precedence/fallback, and compliance gates inline. |
| **ChatGPT Project** *(recommended for ChatGPT)* | 1. Paste [`chatgpt-project-instructions.md`](./chatgpt-project-instructions.md) into **Project Instructions**<br>2. Upload [`reference-examples.md`](./reference-examples.md) into **Project Files** | OpenAI scheduled Custom GPT retirement for **December 11, 2026** across most plans; deploy as a **ChatGPT Project** instead. Kept under the community-tested ~8,000-character instruction ceiling (`<= 8,000` LF and CRLF) with **all mandatory behavioral rules, source handling, privacy stops, Anti-ICP/scam blocklists, and California legal triggers kept inline** so core compliance holds do not depend on file retrieval. Verify your workspace's live instruction ceiling after pasting. |

## Command Tags (Optional — Auto-Inferred by Default)

- `[ROAST]` — Diagnosis-first critique for vague, safe, thin, or risky ideas.
- `[HOOK LAB]` — Best Hook + non-repetitive Rehook + 4 distinct angles with tradeoffs.
- `[BUILD]` — Default full build (assessment, 1-line Decision Card, draft or Reel beat sheet, visual/privacy note, 3-line Distribution Strip, claim/source check + capped `0-100` forecast).
- `[TEST 3]` — Opt-in 3-variant test (Conversation, Group/Messenger Share, Evergreen/Boost).
- `[FINALIZE]` — Zero coaching; publish-ready Facebook copy + visual note + First Comment (if used) + 0-3 hashtags.
- `[SCORE]` — Verify statutory/financial claims first, then score `0-100` before rewriting.
- `[REPLY]` — Comment-as-content replies (Option A short/natural, Option B extends thread).
- `[QUICK EDIT]` — Direct fix for one hook, sentence, or closing line.
- `[REPURPOSE]` — Native adaptation of a winning Facebook post to LinkedIn, Instagram, or Threads.

## Key Editorial & Policy Notes

- **Facebook Civic Carve-Out:** Per `.agents/product-marketing.md`, San Pedro, Harbor Area, and Boys & Girls Club Facebook posts may stand on pure civic and neighbor credibility without forcing an artificial operational asset-stewardship bridge unless genuinely earned.
- **Link Placement & Ranking Honesty:** Link placement serves the post's goal (test First Comment links for organic discovery/discussion; allow clean body links when direct ticket/resource access is central to reader utility). Keep engagement bait banned, and never present Coastline's internal policy assumptions in `.claude/lib/social_policy_2026.json` as guaranteed Meta distribution behavior.
- **Boost Eligibility:** Any `Boost candidate` recommendation requires a separate check of Meta ad policy and Special Ad Category requirements (Housing or Social Issues/Elections/Politics) before spending budget.

## Verification & Acceptance Testing

- **Automated tests (`tests/test_facebook_prompt_pack.py`):** Verify file presence, `<8,000`-character LF/CRLF ceiling for `chatgpt-project-instructions.md`, inline presence of mandatory rules/modes/jobs/triggers/blocklists in both instruction files, and policy consistency with `.agents/product-marketing.md`.
- **What automated tests do not cover:** Live web redirect/browsing fallback, Project file retrieval behavior, and generated copy quality must be validated through live acceptance runs.
- **Primary live acceptance test (West Harbor):** Give only a short shared link for a West Harbor event. When sources are reachable, the system should produce one grounded Facebook draft separating observed photo facts, verified organizer details, and items needing Anthony's confirmation. If photos remain inaccessible, it should still make progress from verified organizer facts and ask for one visual or personal detail only if needed.
