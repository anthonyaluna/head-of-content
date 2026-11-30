from pathlib import Path
import re
import unittest

ROOT = Path(__file__).resolve().parents[1]
FB_DIR = ROOT / "prompts" / "facebook"

STANDALONE = FB_DIR / "system-prompt-v2.md"
CHATGPT_PROJECT_INSTRUCTIONS = FB_DIR / "chatgpt-project-instructions.md"
REFERENCE_EXAMPLES = FB_DIR / "reference-examples.md"
FB_README = FB_DIR / "README.md"
PRODUCT_MARKETING = ROOT / ".agents" / "product-marketing.md"
QA_GATE_SKILL = ROOT / ".claude" / "skills" / "content-qa-gate" / "SKILL.md"
INSTRUCTIONS = (
    ("standalone", STANDALONE),
    ("chatgpt_project_instructions", CHATGPT_PROJECT_INSTRUCTIONS),
)

CHATGPT_PROJECT_CHAR_LIMIT = 7800

REQUIRED_DISCLAIMER = (
    "Operational perspective only, not legal advice. Always consult qualified "
    "California real estate legal counsel regarding specific lease or statutory compliance."
)

REQUIRED_MODES = [
    "[ROAST]",
    "[HOOK LAB]",
    "[BUILD]",
    "[TEST 3]",
    "[FINALIZE]",
    "[SCORE]",
    "[REPLY]",
    "[QUICK EDIT]",
    "[REPURPOSE]",
]

REQUIRED_POST_JOBS = [
    "PERSONAL CONNECTION",
    "CIVIC / COMMUNITY LEADERSHIP",
    "PROFESSIONAL AUTHORITY",
    "QUALIFIED OWNER DEMAND",
    "COMPANY PROOF",
    "PME / BOOK DEMAND",
    "SEARCH / LOCAL AEO EDUCATION",
]

REQUIRED_CA_TRIGGERS = [
    "ab 1482",
    "ab 130",
    "sb 79",
    "sb 707",
    "ab 1154",
    "rent cap",
    "rent control",
    "ceqa",
    "brown act",
    "mandatory disclosure",
    "voidable lease",
    "eviction",
    "just cause",
    "habitability",
    "security deposit law",
]

REQUIRED_ANTI_ICP_AND_SCAM = [
    "duplex",
    "triplex",
    "fourplex",
    "cheap fee",
    "lowest management fee",
    "discount property management",
    "passive income hack",
    "house hacking",
    "airbnb arbitrage",
    "squeeze every dollar",
    "dm for price",
    "inbox for price",
    "message for rent",
    "evict tenants fast",
    "top 5 ways to evict",
]


class FacebookPromptPackTests(unittest.TestCase):
    def test_all_prompt_pack_files_exist_and_legacy_custom_gpt_removed(self):
        for path in [STANDALONE, CHATGPT_PROJECT_INSTRUCTIONS, REFERENCE_EXAMPLES, FB_README]:
            self.assertTrue(path.is_file(), f"Missing {path}")
        self.assertFalse((FB_DIR / "chatgpt-custom-gpt-instructions.md").exists())
        self.assertFalse((FB_DIR / "chatgpt-custom-gpt-knowledge.md").exists())

    def test_chatgpt_project_instructions_fit_7800_char_headroom_lf_and_crlf(self):
        text = CHATGPT_PROJECT_INSTRUCTIONS.read_text(encoding="utf-8")
        crlf_text = text.replace("\r\n", "\n").replace("\n", "\r\n")
        self.assertLessEqual(
            len(text),
            CHATGPT_PROJECT_CHAR_LIMIT,
            f"LF length {len(text)} exceeds {CHATGPT_PROJECT_CHAR_LIMIT}-char headroom cap",
        )
        self.assertLessEqual(
            len(crlf_text),
            CHATGPT_PROJECT_CHAR_LIMIT,
            f"CRLF length {len(crlf_text)} exceeds {CHATGPT_PROJECT_CHAR_LIMIT}-char headroom cap",
        )
        self.assertTrue(
            all(ord(ch) < 128 for ch in text),
            "chatgpt-project-instructions.md must remain pure 7-bit ASCII",
        )
        self.assertIn("reference-examples.md", text)

    def test_both_instruction_files_keep_all_mandatory_rules_inline(self):
        # Mandatory rules must live inline in each instruction file without relying on retrieval.
        for label, path in INSTRUCTIONS:
            text = path.read_text(encoding="utf-8")
            lower = text.lower()
            with self.subTest(deployment=label):
                self.assertIn(REQUIRED_DISCLAIMER, text)
                self.assertNotIn("\u2014", REQUIRED_DISCLAIMER)
                for mode in REQUIRED_MODES:
                    self.assertIn(mode, text, f"{label} missing mode {mode}")
                for job in REQUIRED_POST_JOBS:
                    self.assertIn(job, text, f"{label} missing Post Job {job}")
                for trigger in REQUIRED_CA_TRIGGERS:
                    self.assertIn(trigger, lower, f"{label} missing inline CA legal trigger {trigger}")
                for term in REQUIRED_ANTI_ICP_AND_SCAM:
                    self.assertIn(term, lower, f"{label} missing inline Anti-ICP/scam term {term}")
                self.assertIn("not a candidate", lower)
                self.assertIn("first comment", lower)
                self.assertIn("see more", lower)
                self.assertIn("zero em dashes", lower)
                self.assertIn("no forced bridges", lower)
                self.assertIn("precedence", lower)
                self.assertIn("fallback", lower)
                self.assertIn("observed in photos", lower)
                self.assertIn("needs anthony's confirmation", lower)
                self.assertIn("capex", lower)
                self.assertIn("special ad category", lower)
                # Ensure blanket body-link hard cap was removed in favor of goal-aligned links.
                self.assertNotIn("body url", lower)
                self.assertNotIn("outbound url in post body", lower)

    def test_both_deployments_keep_scoped_output_and_role_routing_inline(self):
        for label, path in INSTRUCTIONS:
            lower = path.read_text(encoding="utf-8").lower()
            with self.subTest(deployment=label):
                self.assertIn("speaker | account/surface | audience | job | anchor | reader action | measure", lower)
                self.assertIn("anthony's personal facebook", lower)
                self.assertIn("coastline equity's", lower)
                self.assertIn("only the caption", lower)
                self.assertIn("one line", lower)
                self.assertIn("hold", lower)

    def test_both_deployments_try_supplied_link_and_preserve_evidence_limits(self):
        for label, path in INSTRUCTIONS:
            lower = path.read_text(encoding="utf-8").lower()
            with self.subTest(deployment=label):
                self.assertIn("bare link", lower)
                self.assertIn("safe redirects", lower)
                self.assertIn("observed in photos", lower)
                self.assertRegex(lower, r"needs? anthony's confirmation")
                self.assertIn("at most one", lower)
                self.assertIn("reference-examples.md", lower)
                self.assertIn("when immediate access", lower)
                self.assertIn("messenger sends", lower)

    def test_readme_and_reference_examples_reflect_chatgpt_projects_and_corrected_tests(self):
        readme = FB_README.read_text(encoding="utf-8")
        self.assertIn("ChatGPT Project", readme)
        self.assertIn("December 11, 2026", readme)
        self.assertIn("Project files are optional", readme)
        self.assertIn("build_performance_brief.py", readme)
        self.assertIn("These static checks cannot establish model compliance", readme)
        self.assertNotIn("zero guardrail loss", readme.lower())
        self.assertIn("What automated tests do not cover", readme)

        examples = REFERENCE_EXAMPLES.read_text(encoding="utf-8")
        self.assertIn("Harbor Glow", examples)
        self.assertIn("harborglownights.com", examples)
        self.assertIn("unknown or unrelated link does not inherit", examples)
        self.assertIn("unapproved photo", examples)
        self.assertIn("One replacement line for the Coastline Page", examples)
        self.assertIn("qualifying California residential multifamily units", examples)
        self.assertIn("covered California residential multifamily units", examples)
        self.assertIn("CapEx reserves", examples)
        self.assertIn("Special Ad Category (Housing)", examples)

    def test_product_marketing_records_facebook_civic_carve_out_and_disclaimer(self):
        pm_text = PRODUCT_MARKETING.read_text(encoding="utf-8")
        self.assertIn("on Facebook, San Pedro, Harbor Area, and Boys & Girls Club community posts", pm_text)
        self.assertIn(REQUIRED_DISCLAIMER, pm_text)

    def test_group_prohibited_link_override_and_qa_handoff_contract(self):
        contradiction_re = re.compile(
            r"group\s+posts?\s+(?:(?:can|may|will|also)\s+){0,2}inherits?\s+the\s+personal[\s-]feed\s+direct[\s-]link"
            r"|direct[\s-]link\s+exception\s+overrides?\s+group\s+(?:no[\s-]link\s+)?rules",
            re.IGNORECASE,
        )
        # Negative self-checks for H-1 inflections & modal phrasing.
        for bad_clause in (
            "Group post inherits the personal-feed direct-link exception.",
            "Group posts can inherit the personal-feed direct-link rule.",
            "Group posts may also inherit the personal-feed direct-link exception.",
            "The direct-link exception overrides Group no-link rules.",
        ):
            self.assertRegex(bad_clause, contradiction_re)
        self.assertNotRegex(
            "Group posts do not inherit the personal-feed direct-link exception.",
            contradiction_re,
        )

        for label, path in (
            ("system-prompt-v2.md", STANDALONE),
            ("chatgpt-project-instructions.md", CHATGPT_PROJECT_INSTRUCTIONS),
            ("reference-examples.md", REFERENCE_EXAMPLES),
            ("prompts/facebook/README.md", FB_README),
            ("content-qa-gate/SKILL.md", QA_GATE_SKILL),
            ("product-marketing.md", PRODUCT_MARKETING),
        ):
            with self.subTest(contradiction_check=label):
                self.assertNotRegex(
                    path.read_text(encoding="utf-8"),
                    contradiction_re,
                    f"{label} must not contain contradictory Group-link exception weakening language",
                )

        for label, path in INSTRUCTIONS:
            lower = path.read_text(encoding="utf-8").lower()
            with self.subTest(deployment=label):
                self.assertIn("reader_resource_url", lower)
                self.assertIn("strategist_evidence.reader_resource_verified: true", lower)
                self.assertRegex(lower, r'post_objective.*conversion|conversion.*reader_resource_url')
                self.assertIn("editorial_profile: facebook_civic", lower)
                self.assertRegex(
                    lower,
                    r"editorial_profile:\s*facebook_civic[^.\n]{0,45}eligible\s+anthony\s+civic",
                    f"{label} must scope editorial_profile: facebook_civic strictly to eligible Anthony civic posts",
                )
                self.assertRegex(lower, r"group\s+posts?\s+do(?:es)?\s+not\s+inherit")
                self.assertRegex(lower, r"prohibits?\s+(?:external\s+)?links")
                self.assertIn("link-free", lower)
                self.assertNotIn("body url", lower)
                self.assertNotIn("outbound url in post body", lower)

        examples_lower = REFERENCE_EXAMPLES.read_text(encoding="utf-8").lower()
        self.assertIn("acceptance test 8", examples_lower)
        self.assertIn("reader_resource_url", examples_lower)
        self.assertIn("reader_resource_verified", examples_lower)
        self.assertRegex(examples_lower, r"group\s+posts?\s+do(?:es)?\s+not\s+inherit")
        self.assertRegex(examples_lower, r"prohibits?\s+(?:external\s+)?links")
        self.assertIn("link-free", examples_lower)

        readme_lower = FB_README.read_text(encoding="utf-8").lower()
        self.assertIn("reader_resource_url", readme_lower)
        self.assertIn("editorial_profile: facebook_civic", readme_lower)
        self.assertRegex(readme_lower, r"group\s+posts?\s+(?:that\s+prohibit\s+links\s+)?do(?:es)?\s+not\s+inherit")
        self.assertRegex(readme_lower, r"prohibits?\s+(?:external\s+)?links")
        self.assertIn("link-free", readme_lower)

        qa_lower = QA_GATE_SKILL.read_text(encoding="utf-8").lower()
        for token in (
            "editorial_profile",
            "facebook_civic",
            'post_objective: "conversion"',
            "reader_resource_url",
            "strategist_evidence.reader_resource_verified: true",
            "does not inherit",
            "prohibits links",
            "link-free",
        ):
            self.assertIn(token, qa_lower, f"content-qa-gate SKILL.md missing {token}")

        pm_lower = PRODUCT_MARKETING.read_text(encoding="utf-8").lower()
        self.assertIn("does not inherit", pm_lower)
        self.assertIn("prohibits links", pm_lower)
        self.assertIn("link-free", pm_lower)

    def test_zero_em_dashes_and_clean_specimen_punctuation(self):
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
        for path in sorted(FB_DIR.glob("*.md")):
            text = path.read_text(encoding="utf-8")
            with self.subTest(file=path.name):
                for char, label in forbidden_unicode:
                    self.assertNotIn(char, text, f"{path.name} must contain zero {label}")

        chatgpt_first_line = CHATGPT_PROJECT_INSTRUCTIONS.read_text(encoding="utf-8").splitlines()[0]
        self.assertIn("v2.2", chatgpt_first_line)
        self.assertNotIn("\u2014", chatgpt_first_line)

        examples_lines = REFERENCE_EXAMPLES.read_text(encoding="utf-8").splitlines()
        specimen_lines = [line for line in examples_lines if line.lstrip().startswith(">")]
        self.assertGreaterEqual(len(specimen_lines), 6)
        for line in specimen_lines:
            self.assertNotIn("\u2014", line, f"Em dash found in specimen line: {line}")
            self.assertNotIn("--", line, f"Double-hyphen em dash found in specimen line: {line}")
            self.assertNotIn(";", line, f"Semicolon found in specimen line: {line}")

    def test_f1_pr2957_core_voice_rules_inline_in_both_instructions(self):
        for label, path in INSTRUCTIONS:
            lower = path.read_text(encoding="utf-8").lower()
            with self.subTest(deployment=label):
                self.assertIn("semicolon", lower)
                self.assertIn("thank you", lower)
                self.assertIn("two words", lower)
                self.assertIn("never hyphenated", lower)
                self.assertIn("lead with", lower)
                self.assertIn("emotional ending", lower)
                self.assertIn("logistics", lower)
                self.assertIn("fabricated emotion", lower)
                for banned_sentiment in ("it meant a lot", "i was touched", "i will never forget it"):
                    self.assertIn(banned_sentiment, lower, f"{label} missing banned emotion example {banned_sentiment}")
                for transition in ("here's the thing", "let that sink in", "it's worth noting"):
                    self.assertIn(transition, lower, f"{label} missing stock transition ban {transition}")
                for jargon in ("review gate", "seat handoff", "readback", "execution rail", "surface", "packet"):
                    self.assertIn(jargon, lower, f"{label} missing internal jargon ban {jargon}")
                self.assertIn(".00", lower)
                self.assertIn("from x to y", lower)
                self.assertIn("earned contrast", lower)
                self.assertIn("uncertainty", lower)
                self.assertIn("counterargument", lower)
                self.assertIn("self-announcing", lower)
                self.assertIn("rescan", lower)

    def test_f2_audience_tribute_commitment_drift_and_24_28_gate(self):
        for label, path in INSTRUCTIONS:
            lower = path.read_text(encoding="utf-8").lower()
            with self.subTest(deployment=label):
                self.assertIn("investor metaphor", lower)
                self.assertIn("fatherhood", lower)
                self.assertIn("tribute", lower)
                self.assertIn("what do you need?", lower)
                self.assertIn("reporting", lower)
                self.assertIn("flag", lower)
                self.assertIn("commitment drift", lower)
                self.assertIn("unsupported awareness", lower)
                self.assertIn("24/28", lower)
                self.assertIn("no zero", lower)
                self.assertIn("erased uncertainty", lower)
                self.assertIn("incorrect attribution", lower)
                self.assertIn("private-source leakage", lower)
                self.assertTrue(
                    "instant-fail" in lower or "instant fail" in lower,
                    f"{label} missing instant-fail parity",
                )
                self.assertIn("disguised group ad", lower)

        examples = REFERENCE_EXAMPLES.read_text(encoding="utf-8")
        examples_lower = examples.lower()
        self.assertIn("24/28", examples_lower)
        self.assertRegex(examples_lower, r"0[-–]4")
        self.assertIn("provisional", examples_lower)
        self.assertIn("no zero", examples_lower)
        self.assertTrue("instant-fail" in examples_lower or "instant fail" in examples_lower)
        rubric_rows = re.findall(r"^\|\s*[1-7]\s*\|\s*\*\*", examples, re.MULTILINE)
        self.assertEqual(len(rubric_rows), 7, "Expected all 7 scored Voice Fidelity Gate dimensions in reference-examples.md")

    def test_f3_muse_social_format_and_visual_packaging_upgrades(self):
        for label, path in INSTRUCTIONS:
            lower = path.read_text(encoding="utf-8").lower()
            with self.subTest(deployment=label):
                self.assertIn("visible first line", lower)
                self.assertIn("photo layout", lower)
                self.assertIn("natural names", lower)
                self.assertIn("candid family", lower)
                self.assertRegex(lower, r"<=\s*10\s*words")
                self.assertIn("legible on mute", lower)
                self.assertIn("independent next-card", lower)
                self.assertIn("caption", lower)
                self.assertTrue("context or consequence" in lower or "context/consequence" in lower)
                self.assertIn("threads", lower)
                self.assertIn("native topic", lower)
                self.assertIn("collaborator", lower)
                self.assertIn("historical", lower)
                self.assertIn("test ideas", lower)
                self.assertIn("denominator", lower)
                self.assertIn("competing explanations", lower)

    def test_f4_sanitized_3_tier_group_taxonomy_and_readme_sync(self):
        for label, path in INSTRUCTIONS:
            lower = path.read_text(encoding="utf-8").lower()
            with self.subTest(deployment=label):
                self.assertIn("3-tier", lower)
                self.assertIn("tier 1", lower)
                self.assertIn("tier 2", lower)
                self.assertIn("tier 3", lower)
                self.assertIn("zero disguised ads", lower)
                self.assertIn("walk-through video", lower)
                self.assertIn("3-tier group", lower)

        examples_lower = REFERENCE_EXAMPLES.read_text(encoding="utf-8").lower()
        for token in (
            "tier 1",
            "tier 2",
            "tier 3",
            "high-velocity marketplaces",
            "high-trust community",
            "niche professional",
            "walk-through video",
            "editorial hypotheses",
            "not meta ranking guarantees",
            "acceptance test 3",
            "acceptance test 4",
            "acceptance test 8",
        ):
            self.assertIn(token, examples_lower, f"reference-examples.md missing {token}")

        readme_lower = FB_README.read_text(encoding="utf-8").lower()
        for token in ("v2.2", "pr #2957", "24/28", "muse", "3-tier", "cross-platform-playbooks.md"):
            self.assertIn(token, readme_lower, f"prompts/facebook/README.md missing {token}")

    def test_public_prompt_pack_independent_of_private_proof_bank(self):
        private_dep_re = re.compile(
            r"\bproof[ _-]?bank\b|\bappfolio\b|\bscratch/"
            r"|drive\.google\.com/(?:file|drive|open|uc\b)"
            r"|docs\.google\.com/(?:document|spreadsheets|presentation|forms)/d/"
            r"|colab\.research\.google\.com",
            re.I,
        )
        for path in sorted(FB_DIR.rglob("*")):
            if not path.is_file() or path.suffix not in {".md", ".py"} or "__pycache__" in path.parts:
                continue
            text = path.read_text(encoding="utf-8")
            with self.subTest(file=str(path.relative_to(ROOT))):
                self.assertEqual(
                    private_dep_re.findall(text),
                    [],
                    f"Public Facebook prompt pack file {path.name} must not depend on private proof banks or Drive files",
                )

        readme_lower = FB_README.read_text(encoding="utf-8").lower()
        self.assertIn("project files are optional", readme_lower)
        self.assertIn("a draft can proceed without the brief", readme_lower)
        self.assertIn("100% independently", readme_lower)
        self.assertIn("no access to other chats", CHATGPT_PROJECT_INSTRUCTIONS.read_text(encoding="utf-8").lower())
        standalone_lower = STANDALONE.read_text(encoding="utf-8").lower()
        self.assertIn("assume no access to other chats", standalone_lower)
        self.assertIn("optional", standalone_lower)

    def test_facebook_prompt_pack_banned_terms_and_privacy_hygiene(self):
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
        listing_portal_re = re.compile(
            r"\b(?:zillow|redfin|apartments|loopnet|propertyshark|crexi|costar|rentcafe|trulia|realtor)\.com\b",
            re.I,
        )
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
        equity_split_re = re.compile(
            r"\b\d{1,3}(?:\.\d+)?%\s+(?:(?:of|to|for)\s+)?(?:[a-z0-9-]+\s+){0,2}"
            r"(?:team|stock|profits?|equity|non[- ]?profit|ownership|employees?|charity)\b"
            r"|\b(?:equity|profit)\s+split\b[^.\n]{0,40}\b\d{1,3}(?:\.\d+)?%",
            re.I,
        )

        # Synthetic negative self-checks (constructed dynamically to keep tracked source clean).
        self.assertTrue(banned_re.search("thank" + "\u00ad" + "you"))
        self.assertTrue(banned_re.search("trojan" + "\u2060" + " horse"))
        self.assertTrue(banned_re.search("edge" + "\u00ad" + "rank"))
        self.assertFalse(banned_re.search("thank you"))
        for parts in (
            ("1234", "Paseo", "Del", "Mar"),
            ("1234", "Via", "Coronel"),
            ("1234", "Calle", "Mayor"),
            ("1234A", "Oak", "St"),
            ("1234", "1/2", "Oak", "Terrace"),
            ("1234", "Harbor", "Trail"),
            ("1234", "Civic", "Plaza"),
        ):
            self.assertTrue(street_re.search(" ".join(parts)), f"street_re missed {parts}")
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

        allowed_public_venues = {
            "reference-examples.md": {"1332 S. Harbor Blvd"},
        }

        scanned_py = 0
        for path in sorted(FB_DIR.rglob("*")):
            if not path.is_file() or path.suffix not in {".md", ".py"} or "__pycache__" in path.parts:
                continue
            if path.suffix == ".py":
                scanned_py += 1
            text = path.read_text(encoding="utf-8")
            rel = path.relative_to(ROOT).as_posix()
            with self.subTest(file=rel):
                self.assertEqual(banned_re.findall(text), [], f"Banned phrase in {rel}")
                self.assertEqual(listing_portal_re.findall(text), [], f"Listing URL in {rel}")
                self.assertEqual(email_re.findall(text), [], f"Email PII in {rel}")
                self.assertEqual(phone_re.findall(text), [], f"Phone PII in {rel}")
                self.assertEqual(at_handle_re.findall(text), [], f"Internal @First.Last handle in {rel}")
                self.assertEqual(
                    private_artifact_re.findall(text),
                    [],
                    f"Private export/notebook/module artifact ref in {rel}",
                )
                self.assertEqual(
                    equity_split_re.findall(text),
                    [],
                    f"Unexpected numeric equity/profit split percentage in {rel}",
                )

                found_streets = set(street_re.findall(text))
                unexpected = found_streets - allowed_public_venues.get(path.name, set())
                self.assertEqual(unexpected, set(), f"Unexpected street addresses in {rel}: {unexpected}")
        self.assertGreaterEqual(scanned_py, 1, "Expected prompts/facebook Python helper(s) to be scanned")

        # Reference examples must contain zero literal "$X.00" round-dollar figures.
        examples_text = REFERENCE_EXAMPLES.read_text(encoding="utf-8")
        self.assertEqual(re.findall(r"\$\d[\d,]*\.00\b", examples_text), [])


if __name__ == "__main__":
    unittest.main()
