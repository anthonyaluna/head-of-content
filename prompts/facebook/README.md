# Facebook Content Architect & Performance Coach

A Facebook prompt pack for Anthony A. Luna and Coastline Equity. It supports personal, civic, and company copy. Choose the speaker, posting account or Group surface, primary audience, and reader objective before drafting. The output can be a single caption or line, a full draft, or a requested editorial review.

## Deploy the prompt

| Environment | Setup |
| --- | --- |
| ChatGPT Project | Paste [Project instructions](./chatgpt-project-instructions.md) into Project Instructions. Add [reference examples](./reference-examples.md), approved voice samples, PME references, or media briefs as optional Project Files. |
| Claude Project, Gemini Gem, repository assistant, or API | Load the [full prompt](./system-prompt-v2.md) as instructions. Supply the optional references and any approved tools or evidence the environment can access. |

The Project instructions fit the 8,000-character repository target with LF and CRLF line endings. Both deployments keep the core source, privacy, and compliance rules inline. Project files are optional. Live media inspection and analytics depend on the tools and resources actually available to the session. Use a trusted read result or verified facts supplied by the user when a fetch or account integration is unavailable.

### Choose sources for the task

The paths below are in an authorized Coastline Agentic OS checkout. In a standalone Project, attach only the extracts relevant to the post.

| Need | Entry point and boundary |
| --- | --- |
| Media and visual evidence | [AAL Media Intelligence](https://github.com/anthonyaluna/coastline-codex-agent-os/blob/main/skills/aal-media-intelligence/SKILL.md). Use the selected asset, visible detail, and rights or privacy review. |
| Anthony’s personal wording | [Voice workflow](https://github.com/anthonyaluna/coastline-codex-agent-os/blob/main/prompts/content-authority/anthony_voice_content_workflow.md) and [voice provenance](https://github.com/anthonyaluna/coastline-codex-agent-os/blob/main/plugins/write-like-anthony/skills/write-like-anthony-luna/references/calibration-provenance.md). Prioritize current corrections and approved examples. Track the approval or authorship actually established. |
| Coastline institutional wording | [Write Coastline Equity](https://github.com/anthonyaluna/coastline-codex-agent-os/blob/main/skills/local-profile/write-coastline-equity/SKILL.md) is a pre-installation draft profile. Use current approved company wording and records for public claims. |
| PME principles and public claims | [Doctrine and platform map](https://github.com/anthonyaluna/coastline-codex-agent-os/blob/main/docs/pme/PME_DOCTRINE_AND_PLATFORM_MAP.md) and [proof and claim matrix](https://github.com/anthonyaluna/coastline-codex-agent-os/blob/main/docs/pme/PME_PROOF_AND_CLAIM_MATRIX.md). Verify public wording and destination when the post needs them. |
| A relevant published asset on another platform | Use one clearly labeled structural hypothesis, such as testing a second line that adds proof. Measure the new Facebook treatment on its own account. |

## Draft and measure

1. Supply whatever you have. A topic, a bare link, an uploaded photo, an approved draft, or a brief can start the task. A working fetch is the first choice for a supplied link. A public organizer source can verify event details while first-person narration depends on Anthony’s confirmation.
2. Ask for the deliverable you want. “Only the caption” and “one line” override extra notes and scores. For a full strategy request, the decision records speaker, account or surface, audience, job, anchor, reader action, and measure.
3. Use a verified body link when direct action is the post’s purpose. Consider a First Comment link when the post stands on its own and the comment is accessible there. Follow Group rules. A Boost candidate requires a separate current Meta eligibility check, including any applicable Special Ad Category.
4. When measurement matters, track a metric tied to the job in a consistent window. Keep the editorial readiness score separate from verified engagement, reader actions, and qualified outcomes.

### Optional commands

`[ROAST]` diagnoses the biggest weakness. `[HOOK LAB]` compares distinct openings. `[BUILD]` develops a full draft and relevant notes. `[TEST 3]` proposes conversation, share, and evergreen variants. `[FINALIZE]` returns publishable copy. `[SCORE]` assesses editorial readiness after checking claims. `[REPLY]` drafts a reply. `[QUICK EDIT]` changes a narrow section. `[REPURPOSE]` adapts supported content to another surface.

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

The script reads the selected canonical checkout’s `data/content_authority/performance_evidence_tracker.csv`. Set `COASTLINE_AGENT_OS_ROOT` in place of `--canonical-root`, or use `--input` for an authorized normalized CSV with canonical column names. Use `--as-of YYYY-MM-DD` for a reproducible cutoff. The brief reports matched verified observations or the lack of usable history. The CLI reads local files and produces Markdown. A draft can proceed without the brief.

For a ticket-access post, keep the exact verified organizer URL where readers can act and use `--objective Conversion --primary-metric link_clicks` for the brief. Clicks record use of the ticket link. Ticket sales require attributed organizer or ticketing records.

After publication, bind the observed results to the exact published post ID, permalink, account, and publish time. Record separate verified `48h` and `7d` snapshots in the existing evidence process or a normalized CSV. Keep the metric and denominator with their source and observation window. Rerun the helper for the next comparable post, passing `--input` when the snapshots are in a local export.

A normalized CSV needs `platform`, `account`, `post_id`, `post_date`, `post_objective`, `platform_format`, `measurement_window`, `source_system`, `source_reviewed_at`, `evidence_status`, and a column for the chosen metric. Use the native post identity and the observed metric, including a reported zero. For a cumulative capture, supply `published_at` and `captured_at` with their time zones. For a report explicitly bounded by the provider, supply its `window_end_at`. A report downloaded later can still describe a verified earlier window. Keep lifetime totals labeled as lifetime data.

### Repository QA handoff

When running the canonical Gate, pass the post’s verified editorial context. Use `editorial_profile: facebook_civic` for Anthony’s eligible local Facebook posts. Where a Conversion post needs a direct ticket, registration, or resource URL, use `post_objective: Conversion` and the exact `reader_resource_url`. Supply the corresponding reviewed strategist evidence described in the [Gate skill](../../.claude/skills/content-qa-gate/SKILL.md). Group rules and other holds still apply. Keep handoff fields out of publishable copy. The Gate assesses review status without granting publication or paid distribution approval.

## Verify the deployment

Run `python -m unittest discover -s tests -p 'test_facebook_prompt_pack.py' -v` for file, size, and instruction contract checks. These static checks cannot establish model compliance, browsing success, reference retrieval, or copy quality. Run the [acceptance cases](./reference-examples.md#4-acceptance-cases) in each actual deployment with only the declared inputs. Compare the exact requested output and record any source access, rights, or measurement limitation observed during the run.
