from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
FB_DIR = ROOT / "prompts" / "facebook"

STANDALONE = FB_DIR / "system-prompt-v2.md"
CHATGPT_PROJECT_INSTRUCTIONS = FB_DIR / "chatgpt-project-instructions.md"
REFERENCE_EXAMPLES = FB_DIR / "reference-examples.md"
FB_README = FB_DIR / "README.md"
PRODUCT_MARKETING = ROOT / ".agents" / "product-marketing.md"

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

    def test_chatgpt_project_instructions_fit_8000_char_cap_lf_and_crlf(self):
        text = CHATGPT_PROJECT_INSTRUCTIONS.read_text(encoding="utf-8")
        crlf_text = text.replace("\r\n", "\n").replace("\n", "\r\n")
        self.assertLessEqual(len(text), 8000, f"LF length {len(text)} exceeds 8000-char cap")
        self.assertLessEqual(len(crlf_text), 8000, f"CRLF length {len(crlf_text)} exceeds 8000-char cap")
        self.assertIn("reference-examples.md", text)

    def test_both_instruction_files_keep_all_mandatory_rules_inline(self):
        # Mandatory rules must live inline in each instruction file without relying on retrieval.
        for label, path in [
            ("standalone", STANDALONE),
            ("chatgpt_project_instructions", CHATGPT_PROJECT_INSTRUCTIONS),
        ]:
            text = path.read_text(encoding="utf-8")
            lower = text.lower()
            with self.subTest(deployment=label):
                self.assertIn(REQUIRED_DISCLAIMER, text)
                self.assertNotIn("—", REQUIRED_DISCLAIMER)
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
                # v2.1 additions from Codex review:
                self.assertIn("precedence", lower)
                self.assertIn("fallback", lower)
                self.assertIn("observed in photos", lower)
                self.assertIn("needs anthony's confirmation", lower)
                self.assertIn("capex", lower)
                self.assertIn("special ad category", lower)
                # Ensure blanket body-link hard cap was removed in favor of goal-aligned links.
                self.assertNotIn("body url", lower)
                self.assertNotIn("outbound url in post body", lower)

    def test_readme_and_reference_examples_reflect_chatgpt_projects_and_corrected_tests(self):
        readme = FB_README.read_text(encoding="utf-8")
        self.assertIn("ChatGPT Project", readme)
        self.assertIn("December 11, 2026", readme)
        self.assertNotIn("zero guardrail loss", readme.lower())
        self.assertIn("What automated tests do not cover", readme)

        examples = REFERENCE_EXAMPLES.read_text(encoding="utf-8")
        self.assertIn("Harbor Glow", examples)
        self.assertIn("harborglownights.com", examples)
        self.assertIn("covered California residential multifamily units", examples)
        self.assertIn("CapEx reserves", examples)
        self.assertIn("Special Ad Category (Housing)", examples)

    def test_product_marketing_records_facebook_civic_carve_out_and_disclaimer(self):
        pm_text = PRODUCT_MARKETING.read_text(encoding="utf-8")
        self.assertIn("on Facebook, San Pedro, Harbor Area, and Boys & Girls Club community posts", pm_text)
        self.assertIn(REQUIRED_DISCLAIMER, pm_text)


if __name__ == "__main__":
    unittest.main()
