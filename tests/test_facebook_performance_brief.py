"""Regression checks for the Facebook evidence-to-draft adapter."""

import csv
from datetime import date, timedelta
import importlib.util
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest


SCRIPT = Path(__file__).resolve().parents[1] / "prompts/facebook/scripts/build_performance_brief.py"
SPEC = importlib.util.spec_from_file_location("facebook_performance_brief", SCRIPT)
brief = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(brief)


class EvidenceInputTests(unittest.TestCase):
    def test_raw_provider_export_requests_normalized_columns(self):
        with tempfile.TemporaryDirectory() as folder:
            source = Path(folder) / "export.csv"
            source.write_text("Post ID,Engagement\n1,13\n", encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "Missing normalized CSV columns"):
                brief.read_rows(source)

    def test_missing_primary_metric_is_reported(self):
        with tempfile.TemporaryDirectory() as folder:
            source = Path(folder) / "normalized.csv"
            source.write_text("platform,account,post_id,post_date,post_objective,platform_format,"
                              "measurement_window,source_system,source_reviewed_at,evidence_status\n")
            with self.assertRaisesRegex(ValueError, "Missing normalized CSV columns: link_clicks"):
                brief.read_rows(source, "link_clicks")

    def test_field_level_status_overrides_a_verified_row(self):
        for evidence in (
            '{"comments":"Pending"}',
            '{"comments":{"evidence_status":"INFERRED"}}',
            '{"comments":"native_platform_analytics","_provenance":{"comments":{"evidence_status":"INFERRED"}}}',
            "Native readback; comments=INFERRED; reach verified",
            "Comments/clicks/shares null, not zero.",
        ):
            with self.subTest(evidence=evidence):
                self.assertIsNone(brief.metric_evidence({"field_evidence": evidence}, "comments"))
        self.assertEqual(brief.metric_evidence({"field_evidence": "Comments=3; shares unknown"}, "comments"), {})

    def test_window_uses_observation_time_and_preserves_verified_bounded_reports(self):
        before_midnight = "2026-11-01T23:55:00-08:00"
        at_48h = "2026-11-04T07:55:00Z"
        row = {"published_at": before_midnight, "source_reviewed_at": "2026-11-09"}
        age = timedelta(hours=48)
        as_of = date(2026, 11, 29)
        self.assertFalse(brief.window_supported({**row, "captured_at": "2026-11-03T00:05:00-08:00"}, {}, age, as_of))
        self.assertFalse(brief.window_supported({**row, "source_reviewed_at": "2026-11-03T00:05:00-08:00"}, {}, age, as_of))
        self.assertFalse(brief.window_supported({**row, "captured_at": "2026-11-08"}, {}, age, as_of))
        self.assertTrue(brief.window_supported(row, {"observed_at": at_48h}, age, as_of))
        self.assertTrue(brief.window_supported({**row, "window_end_at": at_48h, "captured_at": "2026-11-08"}, {}, age, as_of))
        self.assertTrue(brief.window_supported(row, {}, age, as_of))


@unittest.skipUnless(os.environ.get("COASTLINE_AGENT_OS_ROOT"), "Set COASTLINE_AGENT_OS_ROOT for the canonical integration")
class CanonicalBriefTests(unittest.TestCase):
    # These invented IDs and measurements are confined to temporary test inputs.
    def test_rank_only_verified_distinct_posts_in_the_declared_cohort(self):
        base = {
            "post_id": "test-baseline", "post_date": "2026-11-01", "source_reviewed_at": "2026-11-03",
            "source_system": "native_platform_analytics", "platform": "Facebook",
            "account": "Anthony A. Luna", "post_objective": "Conversation", "platform_format": "IMAGE",
            "measurement_window": "48h", "evidence_status": "VERIFIED",
            "comments": "0", "reposts": "999", "hook_model": "", "field_evidence": "",
        }
        first = {**base, "post_id": "test-higher", "comments": "8", "reposts": "", "hook_model": "local-scene"}
        second = {**base, "post_id": "test-tied", "comments": "4"}
        # High values in each disjoint scope must never enter the median.
        invalid = [
            {"account": "Coastline Equity"}, {"platform": "Instagram"}, {"platform_format": "VIDEO"},
            {"post_objective": "Authority"}, {"measurement_window": "7d"}, {"evidence_status": "INFERRED"},
            {"source_system": "synthetic_native_platform_fixture"},
            {"comments": ""}, {"post_id": ""}, {"source_reviewed_at": "2026-12-02"},
            {"post_date": "2025-11-01"}, {"source_reviewed_at": "2026-11-01"},
            {"field_evidence": '{"comments":"NOT_AVAILABLE"}'}, {"post_id": "test-draft"},
            {"field_evidence": '{"comments":{"status":"Pending"}}'},
            {"field_evidence": '{"comments":"native_platform_analytics","_provenance":{"comments":{"source_reviewed_at":"2026-11-02"}}}'},
            {"field_evidence": "comments=INFERRED"},
        ]
        excluded = [{**base, "post_id": f"excluded-{n}", "comments": "999", **overrides}
                    for n, overrides in enumerate(invalid)]
        conflicting = {**first, "post_id": "conflicting"}
        with tempfile.TemporaryDirectory() as folder:
            source = Path(folder) / "normalized.csv"
            args = [sys.executable, str(SCRIPT), "--draft-id", "test-draft", "--account", base["account"],
                    "--objective", "Conversation", "--format", "IMAGE", "--window", "48h",
                    "--primary-metric", "comments", "--as-of", "2026-11-29", "--input", str(source)]
            cases = [
                ([base, first, first, second, conflicting, {**conflicting, "comments": "2"}, *excluded], 3),
                ([first], 1),
                (excluded, 0),
                ([], 0),
            ]
            for rows, count in cases:
                with self.subTest(count=count, rows=len(rows)):
                    with source.open("w", encoding="utf-8", newline="") as stream:
                        writer = csv.DictWriter(stream, fieldnames=base)
                        writer.writeheader()
                        writer.writerows(rows)
                    original = source.read_bytes()
                    proc = subprocess.run(args, capture_output=True, text=True)
                    self.assertEqual(proc.returncode, 0, proc.stderr)
                    self.assertEqual(source.read_bytes(), original)
                    self.assertIn(f"Comparable posts: {count}.", proc.stdout)
                    self.assertNotIn("999", proc.stdout)
                    self.assertIn("exact published Facebook post ID or canonical permalink", proc.stdout)
                    self.assertIn("At 48h after publication, record comments", proc.stdout)
                    if count == 3:
                        self.assertIn("Above median · `test-higher` · comments 8 (cohort median 4)", proc.stdout)
                        self.assertIn("Below median · `test-baseline` · comments 0", proc.stdout)
                        self.assertIn("Test the `local-scene` opening", proc.stdout)
                        self.assertIn("conflicting records", proc.stdout)
                    elif count == 1:
                        self.assertIn("All comparable observations are tied", proc.stdout)
                        self.assertNotIn("Above median", proc.stdout)
                    else:
                        self.assertIn("No verified comparable history", proc.stdout)
                        self.assertNotIn("cohort median", proc.stdout)
            args[args.index("comments")] = "trust_signal"
            args[args.index("Conversation")] = "Trust and safety"
            qualitative = subprocess.run(args, capture_output=True, text=True)
            self.assertNotEqual(qualitative.returncode, 0)
            self.assertIn("numeric primary metric", qualitative.stderr)


if __name__ == "__main__":
    unittest.main()
