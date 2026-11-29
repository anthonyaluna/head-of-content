"""Print a Facebook drafting brief from verified, post-level performance evidence."""

import argparse
import csv
import json
import os
import re
import sys
from datetime import date, datetime, time, timedelta, timezone
from pathlib import Path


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
    value = value.strip()
    if len(value) == 10:
        day = date.fromisoformat(value)
        return datetime.combine(day, time.min, timezone.utc), datetime.combine(day, time.max, timezone.utc)
    instant = datetime.fromisoformat(value.replace("Z", "+00:00"))
    if instant.utcoffset() is None:
        raise ValueError("Observation timestamp requires a time zone")
    instant = instant.astimezone(timezone.utc)
    return instant, instant


UNVERIFIED = re.compile(
    r"\b(?:pending|unknown|inferred|estimated|unverified|unavailable|null|blank|"
    r"not[ _-](?:available|verified|observed|collected|reported|supplied)|needs[ _-]anthony[ _-]input)\b",
    re.IGNORECASE,
)

ILLUSTRATIVE_SOURCE = re.compile(r"\b(?:synthetic|simulated|fixture|mock|demo)\b", re.IGNORECASE)


def metric_evidence(row, metric):
    """Return the selected metric's provenance or None for uncertain measurements."""
    field_evidence = row.get("field_evidence", "").strip()
    if not field_evidence.startswith("{"):
        # Older canonical rows contain prose, including grouped statements like
        # "Comments/clicks/shares null". Exclude ambiguous mixed clauses.
        name = re.compile(rf"\b{re.escape(metric).replace('_', '[ _]')}\b", re.IGNORECASE)
        if any(name.search(clause) and UNVERIFIED.search(clause)
               for clause in re.split(r"[;.\n]", field_evidence)):
            return None
        return {}
    evidence = json.loads(field_evidence)
    provenance = evidence.get("_provenance", {})
    if not isinstance(provenance, dict):
        return None
    details = {}
    for field in (evidence.get(metric), provenance.get(metric)):
        if isinstance(field, dict):
            statuses = (field[key] for key in ("evidence_status", "status") if key in field)
            if any(str(status).strip().upper() != "VERIFIED" for status in statuses):
                return None
            details.update(field)
        elif field is not None and UNVERIFIED.search(str(field)):
            return None
    return details


def window_supported(row, field, age, as_of):
    """Check an explicit verified window against any timestamps supplied with it."""
    try:
        start, end = time_bounds(row.get("published_at") or row["post_date"])
        due_start, due_end = start + age, end + age
        reviews = [time_bounds(row["source_reviewed_at"])]
        if field.get("source_reviewed_at"):
            reviews.append(time_bounds(field["source_reviewed_at"]))
        if any(start.date() > as_of or end < due_start for start, end in reviews):
            return False
        reviewed_end = min(end for _, end in reviews)
        # A bounded Insights report may be retrieved days after its window ends.
        # A cumulative snapshot has only its observation instant for that test.
        period_end = field.get("window_end_at") or row.get("window_end_at")
        if period_end:
            window_start, window_end = time_bounds(period_end)
            if window_end < due_start or window_start > min(due_end, reviewed_end):
                return False
        captured = (field.get("observed_at") or field.get("captured_at")
                    or row.get("observed_at") or row.get("captured_at") or row.get("snapshot_at"))
        if captured:
            captured_start, captured_end = time_bounds(captured)
            if captured_end < due_start or captured_start > reviewed_end:
                return False
            if not period_end and captured_start > due_end:
                return False
        return True
    except (AttributeError, TypeError, ValueError, OverflowError):
        return False


def eligible_posts(rows, target, metric, config, engine):
    """One observation per exact post. Conflicting observations need reconciliation."""
    as_of = date.fromisoformat(target["as_of"])
    cutoff = as_of - timedelta(days=config["rolling_recent_window"]["days"])
    age = timedelta(hours=config["measurement_cadence"]["windows"][target["measurement_window"]])
    posts = {}
    conflicts = set()
    account_rows = 0
    for row in rows:
        if (row["platform"].strip().casefold() != "facebook"
                or row["account"].strip() != target["account"]):
            continue
        account_rows += 1
        source = row["source_system"].strip().replace("_", " ")
        if (row["evidence_status"].strip().upper() != "VERIFIED" or not source
                or ILLUSTRATIVE_SOURCE.search(source)
                or row.get("historical_anchor_id")
                or row.get("historical_anchor", "").strip().lower() in {"true", "1"}):
            continue
        # Use the engine's allowlist for data that may reach a Project prompt.
        safe = engine._sanitize_performance_row(row)
        if any(safe.get(key) != target[key] for key in ("platform_format", "post_objective", "measurement_window")):
            continue
        post_id = safe.get("post_id")
        if (not post_id or post_id == target["post_id"] or not safe.get("post_date")
                or not cutoff <= date.fromisoformat(safe["post_date"]) <= as_of
                or safe.get(metric, -1) < 0):
            continue
        field = metric_evidence(row, metric)
        if field is None or not window_supported(row, field, age, as_of):
            continue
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
                    f"{key}={row[key]}" for key in ("hook_model", "structure_model", "cta_type", "visual_job")
                    if key in row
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
    if winners and (hook := posts[winners[0]["post_id"]].get("hook_model")):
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
    parser.add_argument("--as-of", type=date.fromisoformat, default=date.today(), metavar="YYYY-MM-DD")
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
