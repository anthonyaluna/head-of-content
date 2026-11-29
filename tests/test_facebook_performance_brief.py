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
        self.assertTrue(brief.window_supported({**row, "window_end_at": at_48h}, {}, age, as_of))
        self.assertTrue(brief.window_supported({**row, "window_end_at": at_48h, "captured_at": "2026-11-08"}, {}, age, as_of))
        # Later source_reviewed_at alone without window_end_at or capture cannot verify a 48h window.
        self.assertFalse(brief.window_supported(row, {}, age, as_of))

    def test_window_excludes_unsupported_7d_and_48h_later_review_rows(self):
        age_7d = timedelta(days=7)
        as_of = date(2026, 11, 29)
        # Lifetime exports mislabeled 7d with only a later source_reviewed_at must be excluded.
        self.assertFalse(
            brief.window_supported({"post_date": "2026-11-01", "source_reviewed_at": "2026-11-20"}, {}, age_7d, as_of)
        )
        self.assertFalse(
            brief.window_supported({"post_date": "2026-11-01", "source_reviewed_at": "2026-11-09"}, {}, age_7d, as_of)
        )
        self.assertFalse(
            brief.window_supported(
                {"post_date": "2026-11-01", "source_reviewed_at": "2026-11-08"},
                {"source_reviewed_at": "2026-11-20"},
                age_7d,
                as_of,
            )
        )
        # On-window canonical row, provider-bounded reports, and on-window cumulative snapshots remain supported.
        self.assertTrue(
            brief.window_supported({"post_date": "2026-11-01", "source_reviewed_at": "2026-11-08"}, {}, age_7d, as_of)
        )
        self.assertTrue(
            brief.window_supported(
                {"post_date": "2026-11-01", "window_end_at": "2026-11-08", "source_reviewed_at": "2026-11-20"},
                {},
                age_7d,
                as_of,
            )
        )
        self.assertTrue(
            brief.window_supported(
                {
                    "post_date": "2026-11-01",
                    "window_end_at": "2026-11-08",
                    "captured_at": "2026-11-18",
                    "source_reviewed_at": "2026-11-20",
                },
                {},
                age_7d,
                as_of,
            )
        )
        self.assertTrue(
            brief.window_supported(
                {
                    "published_at": "2026-11-01T23:55:00-08:00",
                    "captured_at": "2026-11-09T07:55:00Z",
                    "source_reviewed_at": "2026-11-20",
                },
                {},
                age_7d,
                as_of,
            )
        )
        self.assertTrue(
            brief.window_supported(
                {"post_date": "2026-11-01", "source_reviewed_at": "2026-11-20"},
                {"snapshot_at": "2026-11-08"},
                age_7d,
                as_of,
            )
        )
        # Capture before provider window ends, naive timestamps, missing review date, and non-positive age fail closed.
        self.assertFalse(
            brief.window_supported(
                {
                    "post_date": "2026-11-01",
                    "window_end_at": "2026-11-08T20:00:00Z",
                    "captured_at": "2026-11-08T08:00:00Z",
                    "source_reviewed_at": "2026-11-20",
                },
                {},
                age_7d,
                as_of,
            )
        )
        self.assertFalse(
            brief.window_supported(
                {"post_date": "2026-11-01", "captured_at": "2026-11-08T12:00:00", "source_reviewed_at": "2026-11-20"},
                {},
                age_7d,
                as_of,
            )
        )
        self.assertFalse(brief.window_supported({"post_date": "2026-11-01"}, {}, age_7d, as_of))
        self.assertFalse(
            brief.window_supported(
                {"post_date": "2026-11-01", "source_reviewed_at": "2026-11-08"}, {}, timedelta(0), as_of
            )
        )

    def test_eligible_posts_excludes_mislabeled_7d_lifetime_export_from_brief(self):
        class StubEngine:
            PERFORMANCE_METRIC_FIELDS = {"comments", "reposts", "link_clicks"}

            @staticmethod
            def _sanitize_performance_row(row):
                out = {
                    "post_id": row.get("post_id", ""),
                    "post_date": row.get("post_date", ""),
                    "platform_format": row.get("platform_format", ""),
                    "post_objective": row.get("post_objective", ""),
                    "measurement_window": row.get("measurement_window", ""),
                }
                if row.get("comments", "") != "":
                    out["comments"] = int(row["comments"])
                return out

        config = {
            "rolling_recent_window": {"days": 90},
            "measurement_cadence": {"windows": {"48h": 48, "7d": 168}},
        }
        target = {
            "post_id": "draft-7d-check",
            "platform": "Facebook",
            "account": "Anthony A. Luna",
            "post_objective": "Conversation",
            "platform_format": "IMAGE",
            "measurement_window": "7d",
            "as_of": "2026-11-29",
        }
        base = {
            "platform": "Facebook",
            "account": "Anthony A. Luna",
            "post_date": "2026-11-01",
            "post_objective": "Conversation",
            "platform_format": "IMAGE",
            "measurement_window": "7d",
            "source_system": "native_platform_analytics",
            "evidence_status": "VERIFIED",
            "field_evidence": "",
        }
        rows = [
            # Mislabeled lifetime export: later review date only, no window_end_at or capture timestamp.
            {**base, "post_id": "mislabeled-lifetime", "source_reviewed_at": "2026-11-20", "comments": "999"},
            # Valid provider-bounded 7d report retrieved later.
            {
                **base,
                "post_id": "bounded-7d",
                "window_end_at": "2026-11-08",
                "captured_at": "2026-11-18",
                "source_reviewed_at": "2026-11-20",
                "comments": "12",
            },
            # Valid cumulative 7d snapshot observed at exact 7d instant, reviewed later.
            {
                **base,
                "post_id": "snapshot-7d",
                "published_at": "2026-11-01T23:55:00-08:00",
                "captured_at": "2026-11-09T07:55:00Z",
                "source_reviewed_at": "2026-11-20",
                "comments": "8",
            },
            # Valid on-window 7d canonical row.
            {**base, "post_id": "on-window-7d", "source_reviewed_at": "2026-11-08", "comments": "4"},
        ]
        posts, account_rows, conflicts = brief.eligible_posts(rows, target, "comments", config, StubEngine)
        self.assertEqual(set(posts.keys()), {"bounded-7d", "snapshot-7d", "on-window-7d"})
        self.assertNotIn("mislabeled-lifetime", posts)
        self.assertEqual(account_rows, 4)
        self.assertEqual(conflicts, 0)

        packet = {
            "confidence_band": "low",
            "comparable_winner_evidence": '[{"post_id":"bounded-7d","objective_metrics":{"comments":{"observed":12,"cohort_median":8}}}]',
            "comparable_miss_evidence": '[{"post_id":"on-window-7d","objective_metrics":{"comments":{"observed":4,"cohort_median":8}}}]',
        }
        rendered = brief.render_brief(target, "comments", posts, packet, "the supplied normalized CSV", account_rows, conflicts)
        self.assertIn("Comparable posts: 3.", rendered)
        self.assertNotIn("999", rendered)
        self.assertNotIn("mislabeled-lifetime", rendered)

    def test_window_rejects_conflicting_sibling_observation_aliases(self):
        age_7d = timedelta(days=7)
        as_of = date(2026, 11, 29)
        # Conflicting row-level sibling aliases: valid observed_at + late captured_at must fail closed.
        self.assertFalse(
            brief.window_supported(
                {
                    "post_date": "2026-11-01",
                    "observed_at": "2026-11-08",
                    "captured_at": "2026-11-20",
                    "source_reviewed_at": "2026-11-20",
                },
                {},
                age_7d,
                as_of,
            )
        )
        # Conflicting row-level sibling aliases: valid captured_at + late snapshot_at must fail closed.
        self.assertFalse(
            brief.window_supported(
                {
                    "post_date": "2026-11-01",
                    "captured_at": "2026-11-08",
                    "snapshot_at": "2026-11-20",
                    "source_reviewed_at": "2026-11-20",
                },
                {},
                age_7d,
                as_of,
            )
        )
        # Conflicting field-level sibling aliases: valid observed_at + late snapshot_at must fail closed.
        self.assertFalse(
            brief.window_supported(
                {"post_date": "2026-11-01", "source_reviewed_at": "2026-11-20"},
                {"observed_at": "2026-11-08", "snapshot_at": "2026-11-20"},
                age_7d,
                as_of,
            )
        )
        # Whitespace-only sibling alias must enter time_bounds() and fail closed.
        self.assertFalse(
            brief.window_supported(
                {
                    "post_date": "2026-11-01",
                    "observed_at": "2026-11-08",
                    "captured_at": "   ",
                    "source_reviewed_at": "2026-11-20",
                },
                {},
                age_7d,
                as_of,
            )
        )
        # Consistent on-window sibling aliases remain accepted.
        self.assertTrue(
            brief.window_supported(
                {
                    "post_date": "2026-11-01",
                    "observed_at": "2026-11-08",
                    "captured_at": "2026-11-08",
                    "source_reviewed_at": "2026-11-20",
                },
                {},
                age_7d,
                as_of,
            )
        )

    def test_published_at_post_date_divergence_rejected_in_window_and_eligible_posts(self):
        age_7d = timedelta(days=7)
        as_of = date(2026, 11, 29)
        # 1-year-old published_at paired with recent post_date must fail window_supported().
        divergent_row = {
            "published_at": "2025-11-01T00:00:00Z",
            "post_date": "2026-11-01",
            "window_end_at": "2025-11-08T00:00:00Z",
            "source_reviewed_at": "2026-11-20",
        }
        self.assertFalse(brief.window_supported(divergent_row, {}, age_7d, as_of))
        # 2-day divergence also fails closed.
        self.assertFalse(
            brief.window_supported(
                {
                    "published_at": "2026-10-30T00:00:00Z",
                    "post_date": "2026-11-01",
                    "window_end_at": "2026-11-06T00:00:00Z",
                    "source_reviewed_at": "2026-11-20",
                },
                {},
                age_7d,
                as_of,
            )
        )
        # Valid +/- 1-day UTC/local timezone boundary remains supported.
        self.assertTrue(
            brief.window_supported(
                {
                    "published_at": "2026-11-01T23:55:00-08:00",
                    "post_date": "2026-11-01",
                    "captured_at": "2026-11-09T07:55:00Z",
                    "source_reviewed_at": "2026-11-20",
                },
                {},
                age_7d,
                as_of,
            )
        )

        # Verify eligible_posts() excludes a 1-year-old published_at disguised with a recent post_date.
        class StubEngine:
            PERFORMANCE_METRIC_FIELDS = {"comments"}

            @staticmethod
            def _sanitize_performance_row(row):
                return {
                    "post_id": row.get("post_id", ""),
                    "post_date": row.get("post_date", ""),
                    "platform_format": row.get("platform_format", ""),
                    "post_objective": row.get("post_objective", ""),
                    "measurement_window": row.get("measurement_window", ""),
                    "comments": int(row["comments"]),
                }

        config = {
            "rolling_recent_window": {"days": 90},
            "measurement_cadence": {"windows": {"7d": 168}},
        }
        target = {
            "post_id": "draft-divergence-check",
            "platform": "Facebook",
            "account": "Anthony A. Luna",
            "post_objective": "Conversation",
            "platform_format": "IMAGE",
            "measurement_window": "7d",
            "as_of": "2026-11-29",
        }
        base = {
            "platform": "Facebook",
            "account": "Anthony A. Luna",
            "post_date": "2026-11-01",
            "post_objective": "Conversation",
            "platform_format": "IMAGE",
            "measurement_window": "7d",
            "source_system": "native_platform_analytics",
            "evidence_status": "VERIFIED",
            "field_evidence": "",
        }
        rows = [
            {
                **base,
                **divergent_row,
                "post_id": "stale-published-at",
                "comments": "999",
            },
            {
                **base,
                "post_id": "valid-tz-boundary",
                "published_at": "2026-11-01T23:55:00-08:00",
                "captured_at": "2026-11-09T07:55:00Z",
                "source_reviewed_at": "2026-11-20",
                "comments": "11",
            },
        ]
        posts, account_rows, conflicts = brief.eligible_posts(rows, target, "comments", config, StubEngine)
        self.assertEqual(set(posts.keys()), {"valid-tz-boundary"})
        self.assertNotIn("stale-published-at", posts)
        self.assertEqual(account_rows, 2)
        self.assertEqual(conflicts, 0)

    def test_t5_a01_metric_evidence_rejects_null_pending_inferred_synthetic_and_prose_aliases(self):
        rejected_cases = (
            ("comments", '{"comments": null}'),
            ("comments", '{"_provenance": {"comments": null}}'),
            ("comments", '{"comments": ""}'),
            ("comments", '{"comments": "   "}'),
            ("comments", '{"comments": false}'),
            ("comments", '{"comments": true}'),
            ("comments", '{"comments": 0}'),
            ("comments", '{"comments": {}}'),
            ("comments", '{"comments": "PENDING_EVIDENCE"}'),
            ("comments", '{"comments": "HOLD_PENDING_EVIDENCE"}'),
            ("comments", '{"comments": "ESTIMATED_VALUE"}'),
            ("comments", "comments=PENDING_EVIDENCE"),
            ("comments", "comments=synthetic_fixture"),
            ("comments", '{"comments": {"source": "inferred"}}'),
            ("comments", '{"comments": {"note": "Pending verification"}}'),
            ("comments", '{"comments": {"evidence_status": "VERIFIED", "source_system": "synthetic_fixture"}}'),
            ("comments", '{"comments": {"evidence_status": null}}'),
            ("comments", '{"comments": {"status": ""}}'),
            ("link_clicks", "Comments/clicks/shares null, not zero."),
            ("link_clicks", "link-clicks: Pending"),
            ("reposts", "Comments/clicks/shares null, not zero."),
            ("reposts", "Comments=3; shares unknown"),
        )
        for metric, evidence in rejected_cases:
            with self.subTest(metric=metric, evidence=evidence):
                self.assertIsNone(brief.metric_evidence({"field_evidence": evidence}, metric))

        self.assertEqual(
            brief.metric_evidence(
                {"field_evidence": '{"comments": {"evidence_status": "VERIFIED", "source_system": "native_platform_analytics"}}'},
                "comments",
            ),
            {"evidence_status": "VERIFIED", "source_system": "native_platform_analytics"},
        )
        self.assertEqual(brief.metric_evidence({"field_evidence": None}, "comments"), {})
        self.assertIsNone(brief.metric_evidence({"field_evidence": 123}, "comments"))

    def test_t5_a02_metric_evidence_rejects_conflicting_provenance_timestamps(self):
        age_7d = timedelta(days=7)
        as_of = date(2026, 11, 29)
        for key in ("captured_at", "observed_at", "snapshot_at", "window_end_at", "source_reviewed_at"):
            for first_ts, second_ts in (("2026-11-20", "2026-11-08"), ("2026-11-08", "2026-11-20")):
                fe = (
                    f'{{"comments": {{"evidence_status": "VERIFIED", "{key}": "{first_ts}"}}, '
                    f'"_provenance": {{"comments": {{"evidence_status": "VERIFIED", "{key}": "{second_ts}"}}}}}}'
                )
                with self.subTest(key=key, first_ts=first_ts, second_ts=second_ts):
                    self.assertIsNone(brief.metric_evidence({"field_evidence": fe}, "comments"))

            # Empty/None in _provenance must not erase a conflicting late timestamp in evidence[metric].
            fe_null_override = (
                f'{{"comments": {{"evidence_status": "VERIFIED", "{key}": "2026-11-20"}}, '
                f'"_provenance": {{"comments": {{"evidence_status": "VERIFIED", "{key}": null}}}}}}'
            )
            field = brief.metric_evidence({"field_evidence": fe_null_override}, "comments")
            self.assertIsNotNone(field)
            self.assertEqual(field[key], "2026-11-20")
            self.assertFalse(
                brief.window_supported(
                    {"post_date": "2026-11-01", "source_reviewed_at": "2026-11-20"},
                    field,
                    age_7d,
                    as_of,
                )
            )

        # Identical values across evidence and _provenance remain accepted.
        fe_match = (
            '{"comments": {"evidence_status": "VERIFIED", "captured_at": "2026-11-08"}, '
            '"_provenance": {"comments": {"evidence_status": "VERIFIED", "captured_at": " 2026-11-08 "}}}'
        )
        matched = brief.metric_evidence({"field_evidence": fe_match}, "comments")
        self.assertIsNotNone(matched)
        self.assertTrue(
            brief.window_supported(
                {"post_date": "2026-11-01", "source_reviewed_at": "2026-11-20"},
                matched,
                age_7d,
                as_of,
            )
        )

    def test_t5_a03_and_h3_strict_dates_numeric_types_ids_no_dos_and_render_tags(self):
        age_7d = timedelta(days=7)
        as_of = date(2026, 11, 29)
        for bad_date in ("2026-W45-7", "20261101", "2026-11-1", "TBD", 0, None):
            with self.subTest(bad_date=bad_date):
                with self.assertRaises(ValueError):
                    brief.time_bounds(bad_date)

        # H-3: falsy non-empty JSON values on source_reviewed_at and non-YYYY-MM-DD post_date fail closed.
        self.assertFalse(
            brief.window_supported(
                {"post_date": "2026-11-01", "source_reviewed_at": "2026-11-08"},
                {"source_reviewed_at": 0},
                age_7d,
                as_of,
            )
        )
        self.assertFalse(
            brief.window_supported(
                {"post_date": "2026-11-01", "source_reviewed_at": "2026-11-08"},
                {"source_reviewed_at": False},
                age_7d,
                as_of,
            )
        )
        self.assertFalse(
            brief.window_supported(
                {"published_at": "2026-11-08T00:00:00Z", "post_date": "2026-W45-7", "source_reviewed_at": "2026-11-15"},
                {},
                age_7d,
                as_of,
            )
        )

        # Malformed JSON or non-finite constants in field_evidence fail closed without crashing.
        for bad_fe in ("{comments: pending}", '{"comments": {"count": NaN}}', "{bad"):
            with self.subTest(bad_fe=bad_fe):
                self.assertIsNone(brief.metric_evidence({"field_evidence": bad_fe}, "comments"))

        class RawPassThroughEngine:
            PERFORMANCE_METRIC_FIELDS = {"comments", "reposts"}

            @staticmethod
            def _sanitize_performance_row(row):
                return {
                    "post_id": row.get("post_id"),
                    "post_date": row.get("post_date"),
                    "platform_format": row.get("platform_format"),
                    "post_objective": row.get("post_objective"),
                    "measurement_window": row.get("measurement_window"),
                    "comments": row.get("comments"),
                    "hook_model": row.get("hook_model", ""),
                    "structure_model": row.get("structure_model", ""),
                    "cta_type": row.get("cta_type", ""),
                }

        config = {
            "rolling_recent_window": {"days": 90},
            "measurement_cadence": {"windows": {"7d": 168}},
        }
        target = {
            "post_id": "draft-1",
            "platform": "Facebook",
            "account": "Anthony A. Luna",
            "post_objective": "Conversation",
            "platform_format": "IMAGE",
            "measurement_window": "7d",
            "as_of": "2026-11-29",
        }
        base = {
            "platform": "Facebook",
            "account": "Anthony A. Luna",
            "post_date": "2026-11-01",
            "post_objective": "Conversation",
            "platform_format": "IMAGE",
            "measurement_window": "7d",
            "source_system": "native_platform_analytics",
            "source_reviewed_at": "2026-11-08",
            "evidence_status": "VERIFIED",
            "field_evidence": "",
            "comments": 4,
        }
        rows = [
            {**base, "post_id": "good-1", "comments": 10, "hook_model": "", "structure_model": "   ", "cta_type": "question"},
            {**base, "post_id": "good-none-fe", "post_date": " 2026-11-01 ", "field_evidence": None, "comments": 2},
            {**base, "post_id": "poison-nan", "comments": float("nan")},
            {**base, "post_id": "poison-inf", "comments": float("inf")},
            {**base, "post_id": "poison-bool-t", "comments": True},
            {**base, "post_id": "poison-bool-f", "comments": False},
            {**base, "post_id": "poison-none", "comments": None},
            {**base, "post_id": "poison-str", "comments": "8"},
            {**base, "post_id": "poison-neg", "comments": -1},
            {**base, "post_id": "poison-bad-date", "post_date": "TBD"},
            {**base, "post_id": "poison-week-date", "post_date": "2026-W45-7"},
            {**base, "post_id": "poison-bad-json", "field_evidence": "{comments: pending}"},
            {**base, "post_id": "   ", "comments": 99},
            {**base, "post_id": " draft-1 ", "comments": 99},
            {**base, "post_id": "hist-yes", "historical_anchor": "yes", "comments": 99},
            {**base, "post_id": "hist-bool", "historical_anchor": True, "comments": 99},
            {**base, "post_id": "p-dup", "comments": 8},
            {**base, "post_id": " p-dup ", "comments": 2},
        ]
        posts, account_rows, conflicts = brief.eligible_posts(rows, target, "comments", config, RawPassThroughEngine)
        self.assertEqual(set(posts.keys()), {"good-1", "good-none-fe"})
        self.assertEqual(account_rows, len(rows))
        self.assertEqual(conflicts, 1)

        packet = {
            "confidence_band": "low",
            "comparable_winner_evidence": '[{"post_id":"good-1","objective_metrics":{"comments":{"observed":10,"cohort_median":6}}}]',
            "comparable_miss_evidence": '[{"post_id":"good-none-fe","objective_metrics":{"comments":{"observed":2,"cohort_median":6}}}]',
        }
        rendered = brief.render_brief(target, "comments", posts, packet, "the supplied normalized CSV", account_rows, conflicts)
        self.assertNotIn("hook_model=", rendered)
        self.assertNotIn("structure_model=", rendered)
        self.assertIn("cta_type=question", rendered)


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
            {"source_reviewed_at": "2026-11-20"},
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
