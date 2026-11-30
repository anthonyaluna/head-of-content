"""Print a Facebook drafting brief from verified, post-level performance evidence."""

import argparse
import csv
import json
import math
import os
import re
import sys
from datetime import date, datetime, time, timedelta, timezone
from pathlib import Path


def _reject_json_constant(constant):
    raise ValueError(f"Unsupported JSON constant: {constant}")


def _parse_iso_date(value):
    """Parse a strict YYYY-MM-DD calendar date (rejecting ISO week or compact forms)."""
    if not isinstance(value, str):
        raise ValueError("Date must be a YYYY-MM-DD string")
    cleaned = value.strip()
    if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", cleaned):
        raise ValueError(f"Date must use strict YYYY-MM-DD format: {value!r}")
    return date.fromisoformat(cleaned)


def read_rows(path, metric=None):
    with path.open(encoding="utf-8-sig", newline="") as stream:
        reader = csv.DictReader(stream, strict=True)
        columns = reader.fieldnames or []
        if len(columns) != len(set(columns)):
            raise ValueError("CSV contains duplicate column names")
        required = {
            "platform", "account", "post_id", "post_date", "post_objective",
            "platform_format", "measurement_window", "source_system",
            "source_reviewed_at", "evidence_status",
        }
        if metric:
            required.add(metric)
        missing = required.difference(columns)
        if missing:
            raise ValueError("Missing normalized CSV columns: " + ", ".join(sorted(missing)))
        rows = list(reader)
        if any(None in row or None in row.values() for row in rows):
            raise ValueError("CSV row length does not match its header")
        return rows


def time_bounds(value):
    """Retain the precision supplied by the source. A date is a whole day."""
    if not isinstance(value, str):
        raise ValueError("Timestamp must be a string")
    value = value.strip()
    if re.fullmatch(r"\d{4}-\d{2}-\d{2}", value):
        day = date.fromisoformat(value)
        return datetime.combine(day, time.min, timezone.utc), datetime.combine(day, time.max, timezone.utc)
    if not re.match(r"^\d{4}-\d{2}-\d{2}[T ]", value):
        raise ValueError(f"Timestamp must begin with YYYY-MM-DD: {value!r}")
    instant = datetime.fromisoformat(value.replace("Z", "+00:00"))
    if instant.utcoffset() is None:
        raise ValueError("Observation timestamp requires a time zone")
    instant = instant.astimezone(timezone.utc)
    return instant, instant


UNVERIFIED = re.compile(
    r"(?<![A-Za-z0-9])(?:pending|unknown|inferred|estimated|unverified|unavailable|null|blank|"
    r"not[ _-](?:available|verified|observed|collected|reported|supplied)|needs[ _-]anthony[ _-]input)"
    r"(?![A-Za-z0-9])",
    re.IGNORECASE,
)

ILLUSTRATIVE_SOURCE = re.compile(
    r"(?<![A-Za-z0-9])(?:synthetic|simulated|fixture|mock|demo)(?![A-Za-z0-9])",
    re.IGNORECASE,
)

_PROSE_METRIC_ALIASES = {
    "link_clicks": r"(?:link[ _-]?)?clicks?",
    "reposts": r"(?:reposts?|shares?)",
}


def metric_evidence(row, metric):
    """Return the selected metric's provenance or None for uncertain measurements."""
    raw_evidence = row.get("field_evidence")
    if raw_evidence is None:
        field_evidence = ""
    elif isinstance(raw_evidence, str):
        field_evidence = raw_evidence.strip()
    else:
        return None
    if not field_evidence.startswith("{"):
        # Older canonical rows contain prose, including grouped statements like
        # "Comments/clicks/shares null". Exclude ambiguous mixed clauses.
        metric_pat = _PROSE_METRIC_ALIASES.get(
            metric,
            re.escape(metric).replace("_", "[ _-]"),
        )
        name = re.compile(rf"(?<![A-Za-z0-9]){metric_pat}(?![A-Za-z0-9])", re.IGNORECASE)
        if any(
            name.search(clause) and (UNVERIFIED.search(clause) or ILLUSTRATIVE_SOURCE.search(clause))
            for clause in re.split(r"[;.\n]", field_evidence)
        ):
            return None
        return {}
    try:
        evidence = json.loads(field_evidence, parse_constant=_reject_json_constant)
    except (json.JSONDecodeError, ValueError, RecursionError):
        return None
    if not isinstance(evidence, dict):
        return None
    provenance = evidence.get("_provenance", {})
    if not isinstance(provenance, dict):
        return None
    details = {}
    for container in (evidence, provenance):
        if metric not in container:
            continue
        field = container[metric]
        if isinstance(field, dict):
            if not field:
                return None
            for status_key in ("evidence_status", "status"):
                if status_key in field:
                    status_val = field[status_key]
                    if not isinstance(status_val, str) or status_val.strip().upper() != "VERIFIED":
                        return None
            stack = list(field.values())
            while stack:
                val = stack.pop()
                if isinstance(val, str):
                    if UNVERIFIED.search(val) or ILLUSTRATIVE_SOURCE.search(val):
                        return None
                elif isinstance(val, dict):
                    stack.extend(val.values())
                elif isinstance(val, list):
                    stack.extend(val)
            for key, val in field.items():
                if key in details:
                    existing = details[key]
                    existing_nonempty = existing not in (None, "")
                    new_nonempty = val not in (None, "")
                    if existing_nonempty and new_nonempty:
                        if isinstance(existing, str) and isinstance(val, str):
                            if existing.strip() != val.strip():
                                return None
                        elif existing != val:
                            return None
            for key, val in field.items():
                if key in details and details[key] not in (None, "") and val in (None, ""):
                    continue
                details[key] = val
        elif isinstance(field, str):
            if not field.strip() or UNVERIFIED.search(field) or ILLUSTRATIVE_SOURCE.search(field):
                return None
        else:
            return None
    return details


def window_supported(row, field, age, as_of):
    """Check an explicit verified window against any timestamps supplied with it."""
    try:
        if age <= timedelta(0):
            return False
        pub = row.get("published_at")
        start, end = time_bounds(pub if pub not in (None, "") else row["post_date"])
        if pub not in (None, "") and row.get("post_date") not in (None, ""):
            if abs((start.date() - _parse_iso_date(row["post_date"])).days) > 1:
                return False
        due_start, due_end = start + age, end + age
        reviews = [time_bounds(row["source_reviewed_at"])]
        if field.get("source_reviewed_at") not in (None, ""):
            reviews.append(time_bounds(field["source_reviewed_at"]))
        if any(review_start.date() > as_of or review_end < due_start for review_start, review_end in reviews):
            return False
        reviewed_end = min(review_end for _, review_end in reviews)
        # A bounded Insights report may be retrieved days after its window ends.
        # A cumulative snapshot has only its observation instant for that test.
        field_period_end = field.get("window_end_at")
        period_end = field_period_end if field_period_end not in (None, "") else row.get("window_end_at")
        window_start = None
        if period_end not in (None, ""):
            window_start, window_end = time_bounds(period_end)
            if window_end < due_start or window_start > min(due_end, reviewed_end):
                return False
        obs_keys = ("observed_at", "captured_at", "snapshot_at")
        field_captures = [field[k] for k in obs_keys if k in field and field[k] is not None and field[k] != ""]
        row_captures = [row[k] for k in obs_keys if k in row and row[k] is not None and row[k] != ""]
        captures = field_captures or row_captures
        for captured in captures:
            captured_start, captured_end = time_bounds(captured)
            if captured_end < due_start or captured_start > reviewed_end:
                return False
            if window_start is not None and captured_end < window_start:
                return False
            if period_end in (None, "") and captured_start > due_end:
                return False
        if period_end in (None, "") and not captures:
            # Without a provider window_end_at or an observation timestamp, a later
            # source_reviewed_at cannot distinguish a bounded 48h/7d reading from a lifetime export.
            if any(review_start > due_end for review_start, _ in reviews):
                return False
        return True
    except (AttributeError, KeyError, TypeError, ValueError, OverflowError):
        return False


def eligible_posts(rows, target, metric, config, engine):
    """One observation per exact post. Conflicting observations need reconciliation."""
    as_of = _parse_iso_date(target["as_of"])
    cutoff = as_of - timedelta(days=config["rolling_recent_window"]["days"])
    age = timedelta(hours=config["measurement_cadence"]["windows"][target["measurement_window"]])
    target_post_id = str(target.get("post_id") or "").strip()
    posts = {}
    conflicts = set()
    account_rows = 0
    for row in rows:
        platform = str(row.get("platform") or "").strip().casefold()
        account = str(row.get("account") or "").strip()
        if platform != "facebook" or account != target["account"]:
            continue
        account_rows += 1
        source = str(row.get("source_system") or "").strip().replace("_", " ")
        evidence_status = str(row.get("evidence_status") or "").strip().upper()
        hist_flag = row.get("historical_anchor")
        is_historical = (
            bool(row.get("historical_anchor_id"))
            or hist_flag is True
            or str(hist_flag or "").strip().lower() in {"true", "1", "yes", "y"}
        )
        if (evidence_status != "VERIFIED" or not source
                or ILLUSTRATIVE_SOURCE.search(source)
                or is_historical):
            continue
        # Use the engine's allowlist for data that may reach a Project prompt.
        safe = engine._sanitize_performance_row(row)
        if any(safe.get(key) != target[key] for key in ("platform_format", "post_objective", "measurement_window")):
            continue
        raw_post_id = safe.get("post_id")
        post_id = raw_post_id.strip() if isinstance(raw_post_id, str) else ""
        if not post_id or post_id == target_post_id:
            continue
        try:
            post_day = _parse_iso_date(safe.get("post_date"))
        except ValueError:
            continue
        if not cutoff <= post_day <= as_of:
            continue
        metric_val = safe.get(metric)
        if (
            isinstance(metric_val, bool)
            or not isinstance(metric_val, (int, float))
            or not math.isfinite(metric_val)
            or metric_val < 0
        ):
            continue
        field = metric_evidence(row, metric)
        if field is None or not window_supported(row, field, age, as_of):
            continue
        safe["post_id"] = post_id
        safe["post_date"] = post_day.isoformat()
        # Rank on the declared primary metric alone. A secondary metric cannot
        # turn a poor primary outcome into a winning example.
        for other_metric in engine.PERFORMANCE_METRIC_FIELDS - {metric}:
            safe.pop(other_metric, None)
        for key in ("record_id", "canonical_post_id", "business_job", "primary_audience", "as_of"):
            safe.pop(key, None)
        if post_id in posts and posts[post_id] != safe:
            conflicts.add(post_id)
        posts[post_id] = safe
    for post_id in conflicts:
        del posts[post_id]
    return posts, account_rows, len(conflicts)


def render_brief(target, metric, posts, packet, source, account_rows, conflicts):
    lines = [
        "# Facebook performance brief", "",
        f"Draft `{target['post_id']}` for {target['account']} · {target['platform_format']} · "
        f"{target['post_objective']} · {metric} at {target['measurement_window']}.",
        f"Evidence through {target['as_of']} from {source}. "
        f"Facebook rows for this account: {account_rows}. Comparable posts: {len(posts)}.",
    ]
    if conflicts:
        lines.append(f"{conflicts} post identities had conflicting records and were excluded.")
    winners = json.loads(packet["comparable_winner_evidence"])
    misses = json.loads(packet["comparable_miss_evidence"])
    if posts:
        lines.extend(["", f"Canonical confidence band: {packet['confidence_band']}.", ""])
        for label, examples in (("Above median", winners), ("Below median", misses)):
            for example in examples:
                evidence = example["objective_metrics"][metric]
                post_id = example["post_id"]
                row = posts[post_id]
                tags = [
                    f"{key}={val}"
                    for key in ("hook_model", "structure_model", "cta_type", "visual_job")
                    if (val := str(row.get(key) or "").strip())
                ]
                detail = " · " + ", ".join(tags) if tags else ""
                lines.append(f"- {label} · `{post_id}` · {metric} {evidence['observed']} "
                             f"(cohort median {evidence['cohort_median']}){detail}")
        if not winners and not misses:
            post_id = max(posts, key=lambda k: (posts[k]["post_date"], k))
            lines.append(f"All comparable observations are tied. Example `{post_id}` recorded "
                         f"{posts[post_id][metric]} {metric}.")
    else:
        lines.extend(["", "No verified comparable history for this account, format, objective, window and metric."])
    lines.append("")
    if winners and (hook := str(posts[winners[0]["post_id"]].get("hook_model") or "").strip()):
        lines.append(f"Draft choice: Test the `{hook}` opening seen in the higher-performing example. "
                     "Keep the format and call to action fixed. The association is a hypothesis.")
    else:
        lines.append("Draft choice: Test one opening grounded in the source material. "
                     "Keep the format and call to action fixed. The opening is an editorial hypothesis.")
    lines.extend([
        "", "## Measurement handoff", "",
        f"Bind draft `{target['post_id']}` and its final copy and asset version to the exact published Facebook "
        "post ID or canonical permalink, account and publication timestamp.",
        f"At {target['measurement_window']} after publication, record {metric}, actual capture time and "
        "the source of the reading. Keep unavailable measurements unknown.",
    ])
    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--canonical-root", default=os.environ.get("COASTLINE_AGENT_OS_ROOT"))
    parser.add_argument("--input", type=Path, help="Authorized normalized CSV (default: canonical evidence ledger)")
    parser.add_argument("--draft-id", required=True, help="Stable local ID for this draft")
    parser.add_argument("--account", required=True)
    parser.add_argument("--objective", required=True, help="Canonical post objective, e.g. Conversation")
    parser.add_argument("--format", required=True, choices=("TEXT", "IMAGE", "MULTI_IMAGE", "CAROUSEL", "REEL", "VIDEO", "STORY"))
    parser.add_argument("--window", required=True, choices=("48h", "7d"))
    parser.add_argument("--primary-metric", required=True, help="One canonical metric for the chosen objective")
    parser.add_argument("--as-of", type=_parse_iso_date, default=date.today(), metavar="YYYY-MM-DD")
    args = parser.parse_args()
    if not args.canonical_root:
        parser.error("Set --canonical-root or COASTLINE_AGENT_OS_ROOT to the reviewed canonical checkout")
    root = Path(args.canonical_root).expanduser().resolve()
    src = root / "src"
    engine_file = src / "coastline_agentic_os/content_authority/content_revenue_loop.py"
    if not engine_file.is_file():
        parser.error("Canonical performance-context engine missing in the selected checkout")
    sys.path.insert(0, str(src))
    try:
        import yaml
        from coastline_agentic_os.content_authority import content_revenue_loop as engine

        if Path(engine.__file__).resolve() != engine_file:
            parser.error("Loaded performance-context engine differs from the selected checkout")
        config = yaml.safe_load((root / "config/content_performance_ingestion.yaml").read_text(encoding="utf-8"))
        if args.account not in config["platforms"]["facebook"]["accounts"]:
            parser.error("Choose a Facebook account named in the canonical ingestion config")
        if (args.primary_metric == "trust_signal"
                or args.primary_metric not in config["objective_metrics"].get(args.objective, [])):
            parser.error("Choose a numeric primary metric from the canonical objective_metrics for this objective")
        target = {
            "post_id": args.draft_id, "platform": "Facebook", "account": args.account,
            "post_objective": args.objective, "platform_format": args.format,
            "measurement_window": args.window, "as_of": args.as_of.isoformat(),
        }
        if target != engine._sanitize_performance_row(target):
            parser.error("Draft ID or target contains an unsupported value")
        evidence_path = args.input.expanduser() if args.input else root / config["canonical_ledger"]
        rows = read_rows(evidence_path, args.primary_metric)
        posts, account_rows, conflicts = eligible_posts(rows, target, args.primary_metric, config, engine)
        packet = engine.build_performance_context_packet(list(posts.values()), target)
        source = "the supplied normalized CSV" if args.input else "the canonical performance ledger"
        print(render_brief(target, args.primary_metric, posts, packet, source, account_rows, conflicts))
    except ImportError as error:
        parser.error(f"Install the selected checkout's Python dependencies: {error}")
    except (OSError, ValueError, csv.Error) as error:
        parser.error(str(error))


if __name__ == "__main__":
    main()
