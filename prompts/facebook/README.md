# Facebook Content Architect & Performance Coach (v2.2)

Canonical Facebook content prompt pack (v2.2) for Anthony A. Luna and Coastline Equity. It supports personal, civic, and company copy, aligned with `.agents/product-marketing.md`, `.claude/lib/social_policy_2026.json`, the Nov 23 `write-like-anthony-luna` voice rules (PR #2957), Muse social-format standards, and Coastline's non-deceptive 3-Tier Facebook Group policy. Choose the speaker, posting account or Group surface, primary audience, and reader objective before drafting. The output can be a single caption or line, a full draft, or a requested editorial review. See [`../cross-platform-playbooks.md`](../cross-platform-playbooks.md) for cross-platform playbooks.

## Deploy the prompt

| Tool / Environment | Setup | Notes |
| --- | --- | --- |
| **ChatGPT Project** *(recommended for ChatGPT)* | Paste [Project instructions](./chatgpt-project-instructions.md) into **Project Instructions**. Optionally upload [reference examples](./reference-examples.md), approved voice samples, PME references, or media briefs into **Project Files**. | OpenAI scheduled Custom GPT retirement for **December 11, 2026** across most plans; deploy as a **ChatGPT Project** instead. Kept at `<= 7,800` characters on both LF and CRLF (~200-character headroom below the community-tested 8,000-character ceiling) with all mandatory behavioral rules, source handling, privacy stops, Anti-ICP/scam blocklists, California legal triggers, PR #2957 voice rules, Muse checks, and 3-Tier Group rules kept inline so core holds do not depend on file retrieval. Verify your workspace's live instruction ceiling after pasting. |
| **Claude Project, Gemini Gem, Claude Code, repository assistant, or API** | Load the [full prompt](./system-prompt-v2.md) as instructions. Supply [reference examples](./reference-examples.md) and any approved tools or evidence the environment can access. | Self-contained full system prompt with all mandatory rules, source precedence/fallback, PR #2957 voice mechanics, Muse visual checks, 3-Tier Group rules, and compliance gates inline. |

Both deployments keep the core source, privacy, voice, and compliance rules inline. Project files are optional. Live media inspection and analytics depend on the tools and resources actually available to the session. Use a trusted read result or verified facts supplied by the user when a fetch or account integration is unavailable. This public prompt pack works 100% independently without any external repository checkout or private proof collection.

### Choose sources for the task

The paths below are in an authorized Coastline Agentic OS checkout. In a standalone Project, attach only the extracts relevant to the post.

| Need | Entry point and boundary |
| --- | --- |
| Media and visual evidence | [AAL Media Intelligence](https://github.com/anthonyaluna/coastline-codex-agent-os/blob/main/skills/aal-media-intelligence/SKILL.md). Use the selected asset, visible detail, and rights or privacy review. |
| Anthony's personal wording | [Voice workflow](https://github.com/anthonyaluna/coastline-codex-agent-os/blob/main/prompts/content-authority/anthony_voice_content_workflow.md) and [voice provenance](https://github.com/anthonyaluna/coastline-codex-agent-os/blob/main/plugins/write-like-anthony/skills/write-like-anthony-luna/references/calibration-provenance.md). Prioritize current corrections and approved examples. Track the approval or authorship actually established. |
| Coastline institutional wording | [Write Coastline Equity](https://github.com/anthonyaluna/coastline-codex-agent-os/blob/main/skills/local-profile/write-coastline-equity/SKILL.md) is a pre-installation draft profile. Use current approved company wording and records for public claims. |
| PME principles and public claims | [Doctrine and platform map](https://github.com/anthonyaluna/coastline-codex-agent-os/blob/main/docs/pme/PME_DOCTRINE_AND_PLATFORM_MAP.md) and [proof and claim matrix](https://github.com/anthonyaluna/coastline-codex-agent-os/blob/main/docs/pme/PME_PROOF_AND_CLAIM_MATRIX.md). Verify public wording and destination when the post needs them. |
| A relevant published asset on another platform | Use one clearly labeled structural hypothesis, such as testing a second line that adds proof. Measure the new Facebook treatment on its own account. |

## Draft and measure

1. Supply whatever you have. A topic, a bare link, an uploaded photo, an approved draft, or a brief can start the task. A working fetch is the first choice for a supplied link. A public organizer source can verify event details while first-person narration depends on Anthony's confirmation.
2. Ask for the deliverable you want. "Only the caption" and "one line" override extra notes and scores. For a full strategy request, the decision records speaker, account or surface, audience, job, anchor, reader action, and measure.
3. Use a verified direct link on a personal-feed or Page `Conversion` post when immediate reader access is the post's purpose. Consider a First Comment link when organic discovery or discussion is primary and the comment is accessible there. Facebook Group posts that prohibit links do not inherit the personal-feed direct-link exception; obey Group rules (link-free copy, permitted comment or profile path, or DM only on request). A Boost candidate requires a separate current Meta eligibility check, including any applicable Special Ad Category.
4. When measurement matters, track a metric tied to the job in a consistent window. Keep the editorial readiness score separate from verified engagement, reader actions, and qualified outcomes.

### Optional commands (Auto-Inferred by Default)

- `[ROAST]`: Diagnosis-first critique naming the biggest weakness and strongest fix.
- `[HOOK LAB]`: Best Hook + non-repetitive Rehook + 4 distinct openings with the promise and tradeoff each makes.
- `[BUILD]`: Full draft or strategy build (lead with the strongest draft or Reel beat sheet, 1-line Decision Card, visual/privacy note, 3-line Distribution Strip with 3-Tier Group Fit, claim/source status, and optional capped `0-100` forecast aligned to the `24/28` voice fidelity gate).
- `[TEST 3]`: Opt-in 3-variant test (Conversation, Group/Messenger Share, Evergreen/Boost), keeping objective and measure consistent for a single-variable test.
- `[FINALIZE]`: Zero coaching; publish-ready copy (+ disclaimer if triggered), visual note if relevant, First Comment if needed, and 0-3 hashtags if helpful, surfacing any material hold.
- `[SCORE]`: Verify statutory and financial claims first, then assess `0-100` editorial readiness with five subscores and prioritized fixes before rewriting (rewrite only if requested).
- `[REPLY]`: Comment-as-content replies (Option A short/natural, Option B extends the thread when asked).
- `[QUICK EDIT]`: Smallest requested fix for one hook, sentence, or closing line.
- `[REPURPOSE]`: Native adaptation preserving speaker, facts, rights, and privacy across LinkedIn, Instagram (lead-image opening preview), or Threads (standalone thought + native topic), proposing a collaborator only when appropriate and authorized.

### Optional performance brief

When an authorized canonical ledger or normalized export is available locally, build a short brief and attach it to the Project or paste it into the request. Run from the repository root.

```bash
python prompts/facebook/scripts/build_performance_brief.py \
  --canonical-root /path/to/coastline-codex-agent-os \
  --draft-id west-harbor-photo \
  --account 'Anthony A. Luna' \
  --objective Conversation \
  --format IMAGE \
  --window 48h \
  --primary-metric comments > facebook-brief.md
```

The script reads the selected canonical checkout's `data/content_authority/performance_evidence_tracker.csv`. Set `COASTLINE_AGENT_OS_ROOT` in place of `--canonical-root`, or use `--input` for an authorized normalized CSV with canonical column names. Use `--as-of YYYY-MM-DD` for a reproducible cutoff. The brief reports matched verified observations or the lack of usable history. The CLI reads local files and produces Markdown. A draft can proceed without the brief.

For a ticket-access post, keep the exact verified organizer URL where readers can act on a personal-feed or Page post and use `--objective Conversion --primary-metric link_clicks` for the brief. Clicks record use of the ticket link. Ticket sales require attributed organizer or ticketing records.

After publication, bind the observed results to the exact published post ID, permalink, account, and publish time. Record separate verified `48h` and `7d` snapshots in the existing evidence process or a normalized CSV. Keep the metric and denominator with their source and observation window. Rerun the helper for the next comparable post, passing `--input` when the snapshots are in a local export.

A normalized CSV needs `platform`, `account`, `post_id`, `post_date`, `post_objective`, `platform_format`, `measurement_window`, `source_system`, `source_reviewed_at`, `evidence_status`, and a column for the chosen metric. Use the native post identity and the observed metric, including a reported zero. For a cumulative capture, supply `published_at` and `captured_at` with their time zones. For a report explicitly bounded by the provider, supply its `window_end_at`. A report downloaded later can still describe a verified earlier window. Rows reviewed after the declared `48h` or `7d` window without `window_end_at` or an on-window capture timestamp are excluded so lifetime exports cannot enter the drafting brief. Keep lifetime totals labeled as lifetime data.

### Repository QA handoff

When running the canonical Gate, pass the post's verified editorial context. Use `editorial_profile: facebook_civic` for Anthony's eligible local Facebook posts. Where a personal-feed or Page Conversion post needs a direct ticket, registration, or resource URL, use `post_objective: Conversion` and the exact `reader_resource_url`. Supply the corresponding reviewed strategist evidence described in the [Gate skill](../../.claude/skills/content-qa-gate/SKILL.md). Facebook Group posts that prohibit links do not inherit the personal-feed direct-link exception; follow Group rules (link-free copy, permitted comment/profile path, or DM only on request). Other holds still apply. Keep handoff fields out of publishable copy. The Gate assesses review status without granting publication or paid distribution approval.

## Key Editorial & Policy Notes

- **Facebook Civic Carve-Out:** Per `.agents/product-marketing.md`, San Pedro, Harbor Area, and Boys & Girls Club Facebook posts may stand on pure civic and neighbor credibility without forcing an artificial operational asset-stewardship bridge unless genuinely earned.
- **Link Placement & Ranking Honesty:** Link placement serves the post's goal and destination rules (test First Comment links for organic discovery/discussion; allow a verified direct `reader_resource_url` in personal-feed or Page `Conversion` posts when immediate access is central to reader utility; obey Group-prohibited-link rules without inheriting the personal-feed direct-link exception). Keep engagement bait banned, and never present Coastline's internal policy assumptions in `.claude/lib/social_policy_2026.json` as guaranteed Meta distribution behavior.
- **Boost Eligibility:** Any `Boost candidate` recommendation requires a separate check of Meta ad policy and Special Ad Category requirements (Housing or Social Issues/Elections/Politics) before spending budget.
- **Nov 23 Voice Standard (PR #2957) & 24/28 Voice Fidelity Alignment:** Enforces zero em dashes, zero semicolons, two-word `"thank you"` (never hyphenated; lead with thanks in gratitude posts; keep logistics out of emotional endings), no fabricated emotion, no stock transitions, no internal workflow jargon in human copy, no `.00` on round dollars, no false `"from X to Y"` ranges, no imported investor metaphors or invented family/fatherhood meaning statements in personal posts, clear tribute speaker turns, Mode 4 specific owner reporting/flagging questions, zero commitment drift, complete-revision ending rescans, and parity with the provisional `24/28` 7-dimension rubric (`reference-examples.md` Section 1.4).
- **Muse Visual Packaging & Historical Comparisons:** Checks the visible first line in the actual Facebook photo layout with natural names, lets candid family photos stand alone, requires explanatory carousel/Reel covers `<= 10 words` and legible on mute with an independent next-card reason and context-adding captions, and treats historical account comparisons strictly as test ideas (requiring logged post, metric, denominator, observation window, and competing explanations).
- **Sanitized 3-Tier Facebook Group Policy:** Routes distribution cleanly across Tier 1 High-Velocity Marketplaces (verified specs + raw walk-through video), Tier 2 High-Trust Community & Lifestyle Groups (verify rules; transparent civic/corridor value ONLY, zero disguised ads), and Tier 3 Niche Professional & Affinity Networks. Scheduling windows in `reference-examples.md` are editorial hypotheses to test, never Meta ranking guarantees.

## Verification & Acceptance Testing

- **Automated tests (`tests/test_facebook_prompt_pack.py` and `tests/test_facebook_performance_brief.py`):** Run `python -m unittest discover -s tests -v` for file, `<= 7,800`-character LF/CRLF headroom, instruction contract, PR #2957 voice, Muse format, 3-Tier Group, Group-prohibited-link, public-prompt-independence, and performance-brief window-support regression checks. These static checks cannot establish model compliance, browsing success, reference retrieval, or copy quality.
- **What automated tests do not cover:** Live ChatGPT Project paste limits, live web redirect/browsing fallback, Project file retrieval behavior, and generated copy voice resemblance (which remains subject to Anthony's direct judgment) must be validated through live acceptance runs.
- **Primary live acceptance runs:** Run the [acceptance cases](./reference-examples.md#4-acceptance-cases--worked-specimens) (starting with the West Harbor bare-link test) in each actual deployment with only the declared inputs. Compare the exact requested output and record any source access, rights, or measurement limitation observed during the run.
