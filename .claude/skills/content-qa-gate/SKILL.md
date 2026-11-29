---
name: content-qa-gate
description: Evaluate Coastline authority drafts against the brand ICP, local AEO, legal-topic disclaimer, and three-seat editorial policy. Use for prepublication review, Trial Reel evidence checks, and five-asset operational story bundles.
---

# Content QA and atomization

Read `.agents/product-marketing.md` for the complete v2.1 policy and `.claude/lib/SCORING.md` for evidence limits. Use the canonical Coastline engine, explicitly selected with `--canonical-root` or `COASTLINE_AGENT_OS_ROOT`. Do not silently discover the old Social Intelligence Engine or load synthetic calibration.

```bash
python .claude/skills/content-qa-gate/scripts/run_qa_gate.py qa \
  --input draft-and-evidence.json --canonical-root /path/to/coastline-codex-agent-os
python .claude/skills/content-qa-gate/scripts/run_qa_gate.py atomize \
  --input verified-story.json --canonical-root /path/to/coastline-codex-agent-os
```

Pass source-supported `content`, `platform`, `format_name`, optional editorial `algo_score`, `editor_evidence`, `distribution_evidence`, `trial_metrics`, `authority_post`, `local_post`, and `entities` using the canonical CLI's schema. Inspect its help and schema if an input is rejected. Do not manufacture video runtime, slide count, seat approval, future response compliance, or audience retention. Unknown evidence stays Pending.

Apply strategist >=72, ICP >=75, and the supplied composite thresholds on the authority route. A high composite never overrides hard brand flags or an unreviewed required seat. Trial graduation requires actual matching-window non-follower hold and sends/reach. Public shares are not DM sends. Availability and measurement must be verified separately from account eligibility.

For Anthony's San Pedro, Harbor Area or Boys & Girls Club community posts, set `editorial_profile` to `facebook_civic`, `platform` to `Facebook`, `account` to `Anthony A. Luna`, `authority_post` to false, and `post_job` to `Civic / Community Leadership`. Supply the canonical reviewer evidence for the exact draft, including `strategist_evidence.local_entities_verified` and the reviewed local context. On this route, a green review returns `READY_FOR_DRAFT_HANDOFF` with `publication_authorized: false`. A Page post speaking for Coastline or a commercial authority post requires its own account and review path.

For a Facebook post whose main reader action requires a direct URL, pass `post_objective: "Conversion"` and `reader_resource_url` at the top level. Bind `strategist_evidence.reader_resource_verified: true` to the reviewed draft only after checking that exact destination. This direct-link exception applies only where destination rules allow links (such as a personal-feed or Page Conversion post); a Facebook Group post in a Group that prohibits links does not inherit the personal-feed direct-link exception and must obey Group rules (link-free copy, permitted comment/profile path, or DM only on request). Record the platform post ID and the observable outcome after publication. Registration or ticket sales require organizer attribution. A link click is evidence of a click.

For atomization, provide one operational story and one supported metric or lesson. Produce the requested LinkedIn post, seven-slide carousel, canonical webpage, owner audit, and five practitioner prompts. Missing claims remain unresolved in every derivative. Review the returned assets for length, source accuracy, originality, and audience fit. Valid Article/FAQPage JSON-LD does not promise indexing or FAQ rich results. No command authorizes publication or sends messages.
