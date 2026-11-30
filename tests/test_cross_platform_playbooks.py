from pathlib import Path
import re
import subprocess
import unittest

ROOT = Path(__file__).resolve().parents[1]
PLAYBOOK = ROOT / "prompts" / "cross-platform-playbooks.md"
CLAUDE_MD = ROOT / "CLAUDE.md"
ROOT_README = ROOT / "README.md"
FB_README = ROOT / "prompts" / "facebook" / "README.md"
GITIGNORE = ROOT / ".gitignore"
CONTEXT_DIR = ROOT / ".claude" / "context"


class CrossPlatformPlaybooksAndHygieneTests(unittest.TestCase):
    def test_playbook_file_exists_and_docs_index_it(self):
        self.assertTrue(PLAYBOOK.is_file(), f"Missing {PLAYBOOK}")
        content = PLAYBOOK.read_text(encoding="utf-8")
        self.assertGreater(len(content), 5000)

        for doc in (CLAUDE_MD, ROOT_README, FB_README):
            text = doc.read_text(encoding="utf-8")
            with self.subTest(doc=doc.name):
                self.assertIn("cross-platform-playbooks.md", text)

        for doc in (CLAUDE_MD, ROOT_README):
            text = doc.read_text(encoding="utf-8")
            with self.subTest(doc=doc.name):
                self.assertIn("prompts/facebook/", text)
                self.assertIn("v2.2", text)

    def test_marketingskills_social_carousels_and_short_form_video_coverage(self):
        lower = PLAYBOOK.read_text(encoding="utf-8").lower()
        for token in (
            "anthonyaluna/marketingskills",
            "2026.11",
            "platforms.md",
            "carousel-frameworks.md",
            "short-form-video.md",
            "user_supplied_policy",
            "value-stack",
            "problem-proof",
            "hack list",
            "rant callout",
            "demo walkthrough",
            "0-3s",
            "mid-video",
            "pre-end",
            "tri-modal",
            "pending_evidence",
            "62%",
            "1.5%",
            "<=3",
            "360brew",
            "not the current deployed feed ranker",
        ):
            self.assertIn(token, lower, f"Playbook missing marketingskills social token: {token}")

    def test_marketingskills_aiseo_may_2026_faq_retirement_okf_and_5_engines(self):
        lower = PLAYBOOK.read_text(encoding="utf-8").lower()
        for token in (
            "platform-ranking-factors.md",
            "may 7, 2026",
            "retired faq rich results",
            "open knowledge format",
            "okf",
            "360brew",
            "google ai overviews",
            "chatgpt",
            "perplexity",
            "microsoft copilot",
            "claude",
            "brave search",
            "gptbot",
            "perplexitybot",
            "claudebot",
        ):
            self.assertIn(token, lower, f"Playbook missing AI-SEO token: {token}")

    def test_marketingskills_copy_editing_ad_creative_andromeda_housing_and_community(self):
        text = PLAYBOOK.read_text(encoding="utf-8")
        lower = text.lower()
        # Copy-editing Seven Sweeps + Plain English + PR #2957 Sweep 6 override
        for token in (
            "seven sweeps",
            "clarity",
            "voice and tone",
            "so what",
            "prove it",
            "specificity",
            "heightened emotion",
            "zero risk",
            "plain english",
            "no fabricated emotion",
        ):
            self.assertIn(token, lower, f"Playbook missing copy-editing token: {token}")

        # Ad-creative Diagnostic Funnel + On-Ramp Rule + 15 static templates
        for token in (
            "diagnostic funnel",
            "thumbstop",
            "hold rate",
            "ctr",
            "cvr",
            "on-ramp",
            "3-15",
            "15 static ad templates",
            "headline statement",
            "stat callout",
            "problem / solution",
        ):
            self.assertIn(token, lower, f"Playbook missing ad-creative token: {token}")

        # Paid Ads 2026 Meta Andromeda MUST be paired directly inside Section 3.3 with
        # Meta Housing Special Ad Category + Fair Housing guardrails.
        sec_3_3_match = re.search(r"### 3\.3 .*?(?=\n### 3\.4 )", text, re.S)
        self.assertIsNotNone(sec_3_3_match, "Playbook missing Section 3.3 (Meta Andromeda + Housing compliance)")
        sec_3_3_lower = sec_3_3_match.group(0).lower()
        for token in (
            "andromeda",
            "special ad category",
            "housing",
            "fair housing",
            "age, gender, or zip",
            "social issues",
        ):
            self.assertIn(
                token,
                sec_3_3_lower,
                f"Section 3.3 missing Meta Andromeda / Housing compliance token: {token}",
            )

        # Community marketing Flywheel + health metrics + non-deceptive 3-Tier Groups
        for token in (
            "community flywheel",
            "dau/mau",
            "reply rate",
            "non-staff",
            "3-tier facebook group",
            "zero disguised ads",
        ):
            self.assertIn(token, lower, f"Playbook missing community-marketing token: {token}")

    def test_security_hygiene_and_knowledge_work_plugins_coverage(self):
        text = PLAYBOOK.read_text(encoding="utf-8")
        lower = text.lower()
        # CSV formula neutralization & safe JSON encoding
        for token in ("csv formula neutralization", "`=`", "`+`", "`-`", "`@`", r"\u003c", "json-ld"):
            self.assertIn(token, lower, f"Playbook missing security hygiene token: {token}")

        # knowledge-work-plugins brand-review & performance-report
        for token in (
            "anthonyaluna/knowledge-work-plugins",
            "brand-review",
            "unsubstantiated claims",
            "missing disclaimers",
            "comparative claims",
            "regulatory language",
            "testimonial",
            "copyright",
            "performance-report",
            "| metric | this period | prior period | change | target | status |",
            "pending / insufficient evidence",
        ):
            self.assertIn(token, lower, f"Playbook missing knowledge-work-plugins token: {token}")

    def test_brand_voice_2_0_strategic_ip_subordination_and_exclusions(self):
        text = PLAYBOOK.read_text(encoding="utf-8")
        lower = text.lower()
        for token in (
            "brand voice 2.0",
            "mayer's method",
            "fiduciary responsibility",
            "risk mitigation",
            "operational excellence",
            "proactive tenant relationship",
            "marketing mastery",
            "core framework",
            "community building",
            "outreach",
            "responsiveness",
            "engagement",
            "investment success formula",
            "assessment",
            "risk management",
            "value addition",
            "growth scaling",
            "equity for all",
            "3 c's",
            "team equity",
            "customer equity",
            "community equity",
            "tenant-owner bridge",
            "pr #2957",
        ):
            self.assertIn(token, lower, f"Playbook missing Brand Voice 2.0 strategic IP token: {token}")

        self.assertTrue(
            "supersede" in lower or "subordinate" in lower or "override" in lower,
            "Brand Voice 2.0 must be explicitly subordinate to Nov 23 PR #2957 voice rules",
        )

        # Section 6 must explicitly document exclusion of private financial splits and personal-history narratives.
        section_6_match = re.search(r"## 6\.\s+.*?(?=\n## 7\.|\Z)", text, re.S)
        self.assertIsNotNone(section_6_match, "Playbook missing Section 6 (Brand Voice 2.0)")
        section_6_lower = section_6_match.group(0).lower()
        for token in (
            "private equity-split percentages",
            "private personal-history narratives",
            "explicitly excluded",
            "opt-in only",
        ):
            self.assertIn(token, section_6_lower, f"Section 6 missing public-safe exclusion rule token: {token}")

        # Generic structural guard against private financial/equity-split percentages (zero private source vocabulary).
        equity_split_re = re.compile(
            r"\b\d{1,3}(?:\.\d+)?%\s+(?:(?:of|to|for)\s+)?(?:[a-z0-9-]+\s+){0,2}"
            r"(?:team|stock|profits?|equity|non[- ]?profit|ownership|employees?|charity)\b"
            r"|\b(?:equity|profit)\s+split\b[^.\n]{0,40}\b\d{1,3}(?:\.\d+)?%",
            re.I,
        )
        for sample_eq in (
            "25" + "% of net profits",
            "30" + "% of company equity",
            "100" + "% equity",
            "40" + "% ownership",
            "equity split of " + "30%",
            "25" + "% to employees",
            "10" + "% to charity",
        ):
            self.assertTrue(equity_split_re.search(sample_eq), f"equity_split_re missed {sample_eq}")
        self.assertEqual(
            equity_split_re.findall(text),
            [],
            "Playbook must not include private equity-split or profit-sharing percentages",
        )

    def test_social_spark_personas_golden_rule_and_supplementation(self):
        lower = PLAYBOOK.read_text(encoding="utf-8").lower()
        for token in (
            "social spark",
            "golden rule",
            "mentor, not a vendor",
            "reluctant landlord",
            "the scaler",
            "legacy builder",
            "how-to",
            "blind spots",
            "math breakdown",
            "pr #2957",
            "california legal",
            "prompts/facebook/",
        ):
            self.assertIn(token, lower, f"Playbook missing Social Spark token: {token}")

    def test_synthetic_calibration_ban_and_public_repo_hygiene(self):
        text = PLAYBOOK.read_text(encoding="utf-8")
        lower = text.lower()
        self.assertIn("235", lower)
        self.assertIn("calibrated_weights.json", lower)
        self.assertIn("synthetic", lower)
        self.assertIn("never", lower)

        forbidden_unicode = (
            ("\u00ad", "soft hyphen (U+00AD)"),
            ("\u2010", "hyphen (U+2010)"),
            ("\u2011", "non-breaking hyphen (U+2011)"),
            ("\u2012", "figure dash (U+2012)"),
            ("\u2013", "en dash (U+2013)"),
            ("\u2014", "em dash (U+2014)"),
            ("\u2015", "horizontal bar (U+2015)"),
            ("\u2212", "minus sign (U+2212)"),
            ("\u00a0", "non-breaking space (U+00A0)"),
            ("\u200b", "zero-width space (U+200B)"),
            ("\u200c", "zero-width non-joiner (U+200C)"),
            ("\u200d", "zero-width joiner (U+200D)"),
            ("\u2060", "word joiner (U+2060)"),
            ("\ufeff", "BOM / zero-width no-break space (U+FEFF)"),
        )
        for char, label in forbidden_unicode:
            self.assertNotIn(char, text, f"Playbook must contain zero {label}")

        inv = r"[\u00ad\u200b-\u200d\u2060\ufeff]*"
        dash = r"[\-\u00ad\u2010-\u2015\u2212]"
        sep = r"[\s\-\u00ad\u200b-\u200d\u2010-\u2015\u2060\u2212\ufeff]"
        banned_re = re.compile(
            rf"thank{inv}{dash}+{inv}you"
            rf"|trojan{sep}+horse"
            rf"|edge{sep}*rank"
            rf"|rent{sep}+control{sep}+exempt",
            re.I,
        )
        self.assertTrue(banned_re.search("thank" + "\u00ad" + "you"))
        self.assertTrue(banned_re.search("trojan" + "\u2060" + " horse"))
        self.assertTrue(banned_re.search("edge" + "\u00ad" + "rank"))
        self.assertEqual(banned_re.findall(text), [])

        street_re = re.compile(
            r"\b\d{2,5}(?:[A-Za-z]|[\-\u2010-\u2015]\d{1,5}|[ \t\u00a0]+1/2)?[ \t\u00a0]+"
            r"(?:(?:[NS]\.?[EW]\.?|[NSEW]\.?|North|South|East|West)[ \t\u00a0]+)?"
            r"(?:"
            r"(?:[A-Za-z][A-Za-z0-9.'-]*|\d{1,3}(?:st|nd|rd|th))[ \t\u00a0]+"
            r"(?:(?:[A-Za-z][A-Za-z0-9.'-]+|\d{1,3}(?:st|nd|rd|th))[ \t\u00a0]+){0,2}"
            r"(?:St|Street|Ave|Avenue|Blvd|Boulevard|Dr|Drive|Rd|Road|Way|Ln|Lane|Ct|Court|Pl|Place|"
            r"Pkwy|Parkway|Cir|Circle|Hwy|Highway|Ter|Terrace|Trl|Trail|Plz|Plaza|Walk|Loop)\b"
            r"|"
            r"(?:Avenue|Ave\.?)[ \t\u00a0]+(?:[A-Za-z]\b|\d{1,3}\b)"
            r"|"
            r"(?:Paseo|Via|Calle|Camino|Avenida)[ \t\u00a0]+[A-Za-z][A-Za-z0-9.'-]*"
            r"(?:[ \t\u00a0]+[A-Za-z][A-Za-z0-9.'-]*){0,3}\b"
            r")",
            re.I,
        )
        for parts in (
            ("1234", "Paseo", "Del", "Mar"),
            ("1234", "Camino", "Real"),
            ("1234", "Avenida", "Aprenda"),
            ("1234A", "Oak", "St"),
            ("1234", "1/2", "Oak", "Walk"),
            ("1234", "Harbor", "Loop"),
        ):
            self.assertTrue(street_re.search(" ".join(parts)), f"street_re missed {parts}")
        self.assertEqual(street_re.findall(text), [], "Playbook must contain zero numbered street addresses")

        listing_portal_re = re.compile(
            r"\b(?:zillow|redfin|apartments|loopnet|propertyshark|crexi|costar|rentcafe|trulia|realtor)\.com\b",
            re.I,
        )
        self.assertEqual(listing_portal_re.findall(text), [])

        email_re = re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}")
        phone_re = re.compile(r"(?<!\d)(?:\+?1[-.\s]?)?(?:\(\d{3}\)[-.\s]?|\d{3}[-.\s])\d{3}[-.\s]\d{4}(?!\d)")
        at_handle_re = re.compile(r"(?<![A-Za-z0-9._%+-])@[a-z]+\.[a-z]+", re.I)
        private_artifact_re = re.compile(
            r"\.(?:csv\.gz|ipynb|parquet|xlsx|xls|sqlite3?)\b"
            r"|(?:/content/|colab\.research\.google\.com|drive\.google\.com/(?:file|drive|open|uc\b)|docs\.google\.com/(?:document|spreadsheets|presentation|forms)/d/)"
            r"|\b[a-z][a-z0-9_]*[_-]\d{8}(?:\s*\(\d+\))?\.(?:csv|tsv|json|zip)\b"
            r"|\b[a-z][a-z0-9]*_[a-z0-9_]+\.[a-z][a-z0-9_]+\.[a-z][a-z0-9_]+\b",
            re.I,
        )
        self.assertTrue(phone_re.search("(" + "310" + ")" + "555" + "-" + "1234"))
        self.assertTrue(at_handle_re.search("@" + "sample" + "." + "user"))
        for sample_art in (
            "https://docs.google.com/" + "presentation/d/1EXAMPLE123/edit",
            "https://docs.google.com/" + "forms/d/1EXAMPLE123/viewform",
            "https://drive.google.com/" + "uc?id=1EXAMPLE123",
            "backup" + ".sqlite3",
            "metrics" + ".xls",
        ):
            self.assertTrue(private_artifact_re.search(sample_art), f"private_artifact_re missed {sample_art}")
        self.assertEqual(email_re.findall(text), [])
        self.assertEqual(phone_re.findall(text), [])
        self.assertEqual(at_handle_re.findall(text), [])
        self.assertEqual(
            private_artifact_re.findall(text),
            [],
            "Playbook must not reference private data exports, notebooks, or internal module paths",
        )

    def test_gitignore_and_claude_context_protection(self):
        ignore_lines = [
            line.strip()
            for line in GITIGNORE.read_text(encoding="utf-8").splitlines()
            if line.strip() and not line.strip().startswith("#")
        ]
        self.assertIn("linkedin-research/*/", ignore_lines)
        self.assertIn(".agents/teamwork/", ignore_lines)

        for name in (
            "instagram-accounts.md",
            "tiktok-accounts.md",
            "x-accounts.md",
            "youtube-channel.md",
        ):
            self.assertTrue((CONTEXT_DIR / name).is_file(), f"Missing user context template {name}")

        if (ROOT / ".git").exists():
            for sample_path in (
                "linkedin-research/2026-11-29_000000/",
                "linkedin-research/2026-11-29_000000/raw.json",
                ".agents/teamwork/test.md",
            ):
                res = subprocess.run(
                    ["git", "check-ignore", sample_path],
                    cwd=ROOT,
                    capture_output=True,
                    text=True,
                    check=False,
                )
                self.assertEqual(res.returncode, 0, f".gitignore does not ignore {sample_path}")

            tracked = subprocess.run(
                ["git", "ls-files", ".agents/teamwork", "linkedin-research"],
                cwd=ROOT,
                capture_output=True,
                text=True,
                check=True,
            )
            self.assertEqual(tracked.stdout.strip(), "", "Private scratch/research dirs must have 0 tracked files")

            has_main = subprocess.run(
                ["git", "rev-parse", "--verify", "main"],
                cwd=ROOT,
                capture_output=True,
                text=True,
                check=False,
            )
            if has_main.returncode == 0:
                diff_ctx = subprocess.run(
                    ["git", "diff", "--name-only", "main", "--", ".claude/context"],
                    cwd=ROOT,
                    capture_output=True,
                    text=True,
                    check=True,
                )
                self.assertEqual(diff_ctx.stdout.strip(), "", ".claude/context/* must remain untouched vs main")
            else:
                status_ctx = subprocess.run(
                    ["git", "status", "--porcelain", "--", ".claude/context"],
                    cwd=ROOT,
                    capture_output=True,
                    text=True,
                    check=True,
                )
                self.assertEqual(status_ctx.stdout.strip(), "", ".claude/context/* must remain untouched")


    def test_public_prompts_and_playbooks_independent_of_private_proof_bank(self):
        private_dep_re = re.compile(
            r"\bproof[ _-]?bank\b|\bappfolio_(?:work_order|verified)\b|\bscratch/"
            r"|drive\.google\.com/(?:file|drive|open|uc\b)"
            r"|docs\.google\.com/(?:document|spreadsheets|presentation|forms)/d/"
            r"|colab\.research\.google\.com",
            re.I,
        )
        appfolio_re = re.compile(r"\bappfolio\b", re.I)
        boundary_neg_re = re.compile(
            r"\b(?:"
            r"keep\s+private"
            r"|outside\b"
            r"|prohibit\w*"
            r"|never\s+(?:in|commit|put|include|store|expose|use|depend)"
            r"|not\s+in\s+(?:`?head-of-content`?|this\s+public\s+repo)"
            r"|do\s+not\s+(?:commit|put|include|store|use|depend|expose)"
            r")",
            re.I,
        )
        # H-2 self-check: double-negative 'do not forget' must NOT pass as a boundary prohibition.
        self.assertNotRegex("Do not forget to check AppFolio records before posting.", boundary_neg_re)
        self.assertRegex("Keep private AppFolio records outside this public repo.", boundary_neg_re)

        prompts_dir = ROOT / "prompts"
        checked = 0
        for path in sorted(prompts_dir.rglob("*")):
            if not path.is_file() or path.suffix not in {".md", ".py"} or "__pycache__" in path.parts:
                continue
            checked += 1
            text = path.read_text(encoding="utf-8")
            rel = path.relative_to(ROOT).as_posix()
            with self.subTest(file=rel):
                self.assertEqual(
                    private_dep_re.findall(text),
                    [],
                    f"Public prompt/playbook {rel} must not reference private proof banks or Drive files",
                )
                if rel.startswith("prompts/facebook/"):
                    self.assertIsNone(
                        appfolio_re.search(text),
                        f"Public Facebook prompt {rel} must remain independent of AppFolio references",
                    )
                else:
                    for lineno, line in enumerate(text.splitlines(), start=1):
                        if appfolio_re.search(line):
                            self.assertRegex(
                                line,
                                boundary_neg_re,
                                f"{rel}:{lineno} mentions AppFolio without explicit boundary prohibition",
                            )
        self.assertGreaterEqual(checked, 6, "Expected >= 6 public prompt/playbook files scanned")

        playbook_lower = PLAYBOOK.read_text(encoding="utf-8").lower()
        self.assertIn("prompts/facebook/", playbook_lower)
        self.assertTrue(
            "outside this public" in playbook_lower or "never commit" in playbook_lower or "public repository" in playbook_lower,
            "Playbook must state private operational data stays outside the public repository",
        )


if __name__ == "__main__":
    unittest.main()
