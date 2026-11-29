# Coastline Equity / Anthony A. Luna: v2.1 operating policy

Source: user-supplied unified handoff, November 17, 2026. This policy defines editorial preferences and internal thresholds. It does not establish official platform ranking weights, validated reach predictions, service results, current legal requirements, or automatic publication authority. Never modify `.claude/context/*`.

## Brand and audience

Anthony A. Luna is Coastline Equity's CEO, author of *Property Management Excellence*, and a Boys & Girls Club of the Los Angeles Harbor board member. Use calm, specific institutional operator conviction. Verify additional biography, dates, scale, SLAs, pricing, and operational results before publishing them.

Master theses:
1. Protective Perimeter: good ownership shows up in what you protect, reinvest in, and refuse to neglect.
2. Reinvestment Test: what an owner reinvests in without a deal on the table reveals their long-term ownership approach.
3. Fiduciary Duty Beyond the Property Line: evaluate how corridor health affects asset performance. Treat “corridor health sets the ceiling on NOI” as an editorial thesis, not a universal measured law.
4. Character Scales: connect community protection, vendor accountability, and capital preservation through a specific supported example.

PME principles: Listen and Communicate; Lead with Integrity; Think Like an Owner; Prioritize Quality of Life; Build for Legacy. Related practices include closed-loop same-day response, transparent vendor terms, a Renter's Bill of Rights, and the Top Three Priority System. These are supplied brand principles, not proof that a particular team, property, or incident met them.

Authority posts require at least two relevant ICP signals: multi-tenant, commercial, industrial, mixed-use, cold storage, medical office, family office, syndicator, portfolio, deferred maintenance, vendor standards, vendor accountability, net operating income / NOI, fiduciary, stewardship, owner mindset, reinvestment, tenant retention, corridor, asset ceiling, flight to quality, due diligence, capital preservation, same-day response, renter's bill of rights, top three priority. Personal travel/family pieces should be explicitly labeled personal rather than padded with investment keywords to pass an authority score.

Anti-ICP flags: duplex, triplex, fourplex, cheap fee, lowest management fee, discount property management, passive income hack, house hacking, airbnb arbitrage, squeeze every dollar. Each incurs -18 and hard hold under this policy. Scam/extractive flags: dm for price, inbox for price, message for rent, evict tenants fast, top 5 ways to evict. Each incurs -22 and hard hold. A quoted critique may trigger the detector too: report it for revision/context review, never silently approve it.

For leasing content, require source-verified rent/pricing, square footage, parking, and pet terms. Do not invent missing details. Civic/nonprofit stories must explicitly connect to operational asset stewardship on LinkedIn and authority channels; on Facebook, San Pedro, Harbor Area, and Boys & Girls Club community posts may stand on pure civic and neighbor credibility without forcing an artificial property-management bridge unless the operational connection is genuinely earned. Flag unanchored partisanship including boycott, partisan, vote out.

## Legal-topic disclaimer and claim verification

Triggers: AB 1482, AB 130, SB 79, SB 707, AB 1154, rent cap, rent control, CEQA, Brown Act, mandatory disclosure, voidable lease, eviction, just cause, habitability, security deposit law.

When triggered, append exactly once:

> Operational perspective only — always consult qualified California real estate legal counsel regarding specific lease or statutory compliance.

For channels with a strict zero-em-dash copy standard (such as Facebook under `prompts/facebook/`), use the equivalent em-dash-free form:

> Operational perspective only, not legal advice. Always consult qualified California real estate legal counsel regarding specific lease or statutory compliance.

The disclaimer is an editorial safeguard, not legal clearance. Verify the actual statutory claim against current primary authority. A missing or unverified effective date, geographic applicability, or exception remains unresolved even with the disclaimer present.

## Southern California AEO routing

Use a verified micro-neighborhood, relevant anchor landmark, and numeric or amenity detail for market updates and vacancy posts. These improve specificity but do not guarantee indexing or recommendations. Do not imply proximity from membership in the same editorial cluster.

| Editorial cluster | Neighborhood and market terms | Landmark and entity examples | Candidate groups to verify |
| --- | --- | --- | --- |
| Westside | Santa Monica, Sunset Park, West Hollywood, Robertson Blvd, Main Street, Ocean Park | Cedars-Sinai, Santa Monica College / SMC, Melrose, Beverly Center | Santa Monica Community; West Hollywood Rentals; Cedars-Sinai Housing; Travel Nurse Housing - Los Angeles |
| South Bay and Harbor | San Pedro, Vista Del Oro, Redondo Beach, Riviera Village, Torrance, Long Beach, Wilmington, Palos Verdes, Gardena | Fort MacArthur, Port of Los Angeles, Los Angeles Air Force Base, Boys & Girls Club, Alta Vista, 405 / 110 Freeway | South Bay Parents; Redondo Beach Community; San Pedro CA Community; Los Angeles Air Force Base Housing |
| Inland Empire commercial editorial grouping | Murrieta, Temecula, Menifee, Wildomar, Lake Elsinore, Rancho Cucamonga, Carlsbad, West Covina, Foothill Blvd | Murrieta Innovation Center, Murrieta Hot Springs, I-15 Corridor, Victoria Gateway, Turnkey Clinic, 3PL / Logistics Hub | Murrieta/Wildomar Chamber of Commerce; Temecula Valley Entrepreneurs; Inland Empire Commercial Real Estate |

Carlsbad and West Covina are retained as user-supplied targeting terms, not asserted to be geographically in the Inland Empire. Check exact locality and listing relevance before publishing.

High-intent entities when verified: Walk Score [N], Bike Score [N], [N] sq ft, in-unit laundry, subterranean/gated parking, detached ADU, pet-friendly, turnkey, medical office, cold storage, conference facility, 24-hour access. No numeric placeholders in final copy.

For group distribution, verify group existence, rules, and audience fit. Use a transparent corridor/market question with real value in community groups. Do not disguise an advertisement as independent discussion. The two-hour reply SLA is an internal service target, not a documented ranking guarantee. Do not publish or send messages without authorization.

## Three-seat QA and decisions

1. Strategist: for authority posts, require an editorial score >=72, ICP >=75, zero Anti-ICP/scam flags, the triggered disclaimer, and a supported civic bridge where applicable. For Anthony's Facebook community posts covered by the carve-out above, verify the local facts, source, speaker and reader benefit. Use the dedicated civic QA route described below.
2. Editor: observed visual/verbal opening in 0–3s, legible burned-in captions, visual changes every 3–5s, clean watermark-free export, 15–75s video or 5–12-slide carousel, and a loop for video. Apply only the relevant format checks. Unknown review evidence is Pending, never a pass.
3. Distribution: use the first-comment/DM plan for routine external links. When a Facebook post's primary job is helping the reader buy tickets, register or reach a specific resource, a verified direct link may appear in the body. Verify the exact destination and the intended action. Other links, engagement bait and individual group rules receive their usual review. A Facebook Group that prohibits links does not inherit this personal-feed direct-link exception; obey Group rules and use a link-free post or a permitted comment, profile, or DM-on-request path. Assign the two-hour comment-response plan. For weekly attribution, record the actual account, objective and available outcome. Use the existing owner/operations/AEO categories for authority posts.

For the Facebook civic route, pass the account, post job, format and evidence to the canonical QA tool. A completed review returns `READY_FOR_DRAFT_HANDOFF`. Commercial ICP and the authority composite are inapplicable for this route. Missing, stale or mismatched evidence still requires review. The review decision covers the draft only. See [the QA skill](../.claude/skills/content-qa-gate/SKILL.md) for the input contract.

For authority posts, Composite = 0.50 * AlgoScore + 0.35 * ICPFit + 0.15 * AEOScore - 10 if the editor seat fails. Missing component scores stay missing, never silently become zero or perfect.

- >=78 with all applicable seats passing: STAGE_AS_TRIAL_REEL_FIRST for eligible Instagram video, otherwise GO_MAIN_FEED.
- 68–77.9 with no hard flags and complete required evidence: TRIAL_VERSION_TEST_ONLY.
- <68 or any Anti-ICP/scam flag: HOLD_FOR_REVISION.
- Missing required evidence: HOLD_PENDING_EVIDENCE. A high composite cannot override a failed required seat.

Trial graduation is an internal test rule: at 24h, require explicitly measured non-follower 3s hold >=62% and sends/reach >=1.5%, with matching window/denominator. Missing non-follower retention or private-send metrics means Pending. Do not substitute total shares, likes, public views, or infer these from a video inspection. Trial eligibility must be verified for the account. This rule does not claim Instagram exposes every required metric or automatically enforces these thresholds.

## Five-asset Content-to-Clients bundle

Input: one verified operational story and one metric or supported lesson. Preserve provenance and pending claims through every derivative. If a required fact is absent, produce a labeled draft rather than inventing proof.

1. LinkedIn: 150–240 words, concise two-line hook, operator evidence, genuine practitioner question when useful, external link in first comment.
2. Seven-slide carousel: cover <=10 words; slides 2–5 tension/system/evidence; slide 6 actionable checklist; slide 7 relevant save/send invitation.
3. Canonical webpage: direct answer <=60 words; eight structured sections with eight 40–60-word FAQs; valid Article and FAQPage JSON-LD matching visible source-supported copy. Schema validity does not promise Google FAQ rich results, eligibility, or AEO citations.
4. Owner audit: five to seven binary due-diligence checks for commercial/multifamily owners. Unknown evidence must be recordable as unknown, not a false yes/no.
5. Five practitioner discussion prompts for the author/comment-response workflow. No fake engagement or unapproved automated replies.

See `.claude/lib/social_policy_2026.json` for exact supplied weights, targets, modifiers, and their provenance. Read `.claude/lib/SCORING.md` before interpreting scores or calibration reports.

For Facebook-specific voice mechanics (Nov 23 PR #2957 rules, 24/28 Voice Fidelity Gate, Muse visual checks, and sanitized 3-Tier Group rules), see `prompts/facebook/`. For cross-platform frameworks, Meta Special Ad Category (`Housing`) ad-compliance pairings, and durable strategic IP subordinate to Nov 23 voice rules, see `prompts/cross-platform-playbooks.md`.
