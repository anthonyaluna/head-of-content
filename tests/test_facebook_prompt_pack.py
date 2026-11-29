from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
FB_DIR = ROOT / "prompts" / "facebook"

STANDALONE = FB_DIR / "system-prompt-v2.md"
CUSTOM_GPT_INSTRUCTIONS = FB_DIR / "chatgpt-custom-gpt-instructions.md"
CUSTOM_GPT_KNOWLEDGE = FB_DIR / "chatgpt-custom-gpt-knowledge.md"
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
    def test_all_prompt_pack_files_exist(self):
        for path in [STANDALONE, CUSTOM_GPT_INSTRUCTIONS, CUSTOM_GPT_KNOWLEDGE, FB_README]:
            self.assertTrue(path.is_file(), f"Missing {path}")

    def test_custom_gpt_instructions_fit_8000_char_cap_lf_and_crlf(self):
        text = CUSTOM_GPT_INSTRUCTIONS.read_text(encoding="utf-8")
        crlf_text = text.replace("\r\n", "\n").replace("\n", "\r\n")
        self.assertLessEqual(len(text), 8000, f"LF length {len(text)} exceeds 8000-char Custom GPT cap")
        self.assertLessEqual(len(crlf_text), 8000, f"CRLF length {len(crlf_text)} exceeds 8000-char Custom GPT cap")
        self.assertIn("chatgpt-custom-gpt-knowledge.md", text)

    def test_both_deployments_preserve_all_modes_jobs_and_core_guardrails(self):
        standalone_text = STANDALONE.read_text(encoding="utf-8")
        custom_gpt_combined = (
            CUSTOM_GPT_INSTRUCTIONS.read_text(encoding="utf-8")
            + "\n"
            + CUSTOM_GPT_KNOWLEDGE.read_text(encoding="utf-8")
        )
        for label, text in [("standalone", standalone_text), ("custom_gpt_pair", custom_gpt_combined)]:
            lower = text.lower()
            with self.subTest(deployment=label):
                self.assertIn(REQUIRED_DISCLAIMER, text)
                self.assertNotIn("—", REQUIRED_DISCLAIMER)
                for mode in REQUIRED_MODES:
                    self.assertIn(mode, text, f"{label} missing mode {mode}")
                for job in REQUIRED_POST_JOBS:
                    self.assertIn(job, text, f"{label} missing Post Job {job}")
                for trigger in REQUIRED_CA_TRIGGERS:
                    self.assertIn(trigger, lower, f"{label} missing CA legal trigger {trigger}")
                for term in REQUIRED_ANTI_ICP_AND_SCAM:
                    self.assertIn(term, lower, f"{label} missing Anti-ICP/scam term {term}")
                self.assertIn("not a candidate", lower)
                self.assertIn("first comment", lower)
                self.assertIn("see more", lower)
                self.assertIn("zero em dashes", lower)
                self.assertIn("no forced bridges", lower)

    def test_product_marketing_records_facebook_civic_carve_out_and_disclaimer(self):
        pm_text = PRODUCT_MARKETING.read_text(encoding="utf-8")
        self.assertIn("on Facebook, San Pedro, Harbor Area, and Boys & Girls Club community posts", pm_text)
        self.assertIn(REQUIRED_DISCLAIMER, pm_text)


if __name__ == "__main__":
    unittest.main()
