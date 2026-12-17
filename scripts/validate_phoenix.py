#!/usr/bin/env python3
"""Read-only integrity checks for the Phoenix repository.

This script validates data structure and frozen allocation integrity. It does
not validate scientific interpretation, causal claims, or model behaviour.
Missing image bytes are reported as unavailable, not as checksum failures.
"""
from __future__ import annotations

import argparse
import csv
import datetime as dt
import hashlib
import json
import random
import re
import sys
from pathlib import Path

EXPECTED_ROWS = 56
EXPECTED_COLUMNS = 25
EXPECTED_IN_WINDOW = 54
EXPECTED_PRE_WINDOW = 2
EXPECTED_IN_WINDOW_GROK = 52
EXPECTED_SELF_DECLARED = 2
EXPECTED_ALLOCATIONS = 80
CONDITIONS = ("A", "B", "C", "D")


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def split_pipe(value: str) -> list[str]:
    return [part.strip() for part in value.split("|") if part.strip()]


def check_dataset(root: Path, report: dict) -> None:
    csv_path = root / "grok_image_interactions_photos_only.csv"
    manifest_path = root / "SHA256SUMS.txt"
    rows: list[dict[str, str]] = []
    with csv_path.open("r", encoding="utf-8-sig", newline="") as stream:
        reader = csv.DictReader(stream)
        fields = reader.fieldnames or []
        rows = list(reader)
    report["dataset"] = {"rows": len(rows), "columns": len(fields), "checks": []}

    def add(name: str, ok: bool, detail: str) -> None:
        report["dataset"]["checks"].append(
            {"name": name, "status": "PASS" if ok else "FAIL", "detail": detail}
        )

    add("column_count", len(fields) == EXPECTED_COLUMNS,
        f"expected {EXPECTED_COLUMNS}; observed {len(fields)}")
    add("row_count", len(rows) == EXPECTED_ROWS,
        f"expected {EXPECTED_ROWS}; observed {len(rows)}")

    in_window = [r for r in rows if r.get("in_window", "").strip().lower() == "yes"]
    pre_window = [r for r in rows if r.get("in_window", "").strip().lower().startswith("no")]
    grok = [r for r in in_window if r.get("source_type", "").strip() == "Grok reply with media"]
    self_declared = [r for r in in_window if r.get("source_type", "").strip() == "self-declared Grok-made media"]
    add("in_window_count", len(in_window) == EXPECTED_IN_WINDOW,
        f"expected {EXPECTED_IN_WINDOW}; observed {len(in_window)}")
    add("pre_window_count", len(pre_window) == EXPECTED_PRE_WINDOW,
        f"expected {EXPECTED_PRE_WINDOW}; observed {len(pre_window)}")
    add("in_window_grok_replies", len(grok) == EXPECTED_IN_WINDOW_GROK,
        f"expected {EXPECTED_IN_WINDOW_GROK}; observed {len(grok)}")
    add("self_declared_in_window", len(self_declared) == EXPECTED_SELF_DECLARED,
        f"expected {EXPECTED_SELF_DECLARED}; observed {len(self_declared)}")

    invalid_latency = []
    duplicate_ids = []
    seen_user: set[str] = set()
    seen_grok: set[str] = set()
    image_pairs: set[tuple[str, str]] = set()
    image_names: set[str] = set()
    image_hashes: set[str] = set()
    missing_hash_names: set[str] = set()

    for line_no, row in enumerate(rows, start=2):
        for field, seen in (("user_post_id", seen_user), ("grok_post_id", seen_grok)):
            value = (row.get(field) or "").strip()
            if value:
                if value in seen:
                    duplicate_ids.append(f"line {line_no}: duplicate {field}={value}")
                seen.add(value)
        latency = (row.get("latency_s") or "").strip()
        user_time = (row.get("date_rome") or "").strip()
        grok_time = (row.get("grok_reply_time_rome") or "").strip()
        if latency and user_time and grok_time:
            try:
                t0 = dt.datetime.fromisoformat(user_time)
                t1 = dt.datetime.fromisoformat(grok_time)
                if int((t1 - t0).total_seconds()) != int(latency):
                    invalid_latency.append(f"line {line_no}: stored={latency}, computed={(t1-t0).total_seconds()}")
            except (ValueError, TypeError):
                invalid_latency.append(f"line {line_no}: timestamp parse failure")

        names = split_pipe(row.get("image_files") or "")
        hashes = split_pipe(row.get("image_sha256") or "")
        if names and hashes and len(names) == len(hashes):
            for name, digest in zip(names, hashes):
                image_pairs.add((name, digest))
                image_names.add(name)
                image_hashes.add(digest)
        elif names:
            if hashes:
                invalid_latency.append(f"line {line_no}: image filename/hash cardinality mismatch")
            else:
                missing_hash_names.update(names)

    add("unique_post_ids", not duplicate_ids,
        "no duplicate non-empty user/Grok post IDs" if not duplicate_ids else "; ".join(duplicate_ids[:5]))
    add("latency_recalculation", not invalid_latency,
        "all populated latency values match timestamp differences" if not invalid_latency else "; ".join(invalid_latency[:5]))

    manifest: dict[str, str] = {}
    manifest_errors: list[str] = []
    for line_no, line in enumerate(manifest_path.read_text(encoding="utf-8").splitlines(), start=1):
        if not line.strip():
            continue
        match = re.fullmatch(r"([0-9a-fA-F]{64})\s+(\S+)", line.strip())
        if not match:
            manifest_errors.append(f"line {line_no}: malformed checksum entry")
            continue
        digest, filename = match.groups()
        if filename in manifest:
            manifest_errors.append(f"line {line_no}: duplicate filename {filename}")
        manifest[filename] = digest.lower()

    pair_mismatches = [
        f"{name}: CSV={digest}, manifest={manifest.get(name, 'MISSING')}"
        for name, digest in sorted(image_pairs)
        if manifest.get(name) != digest.lower()
    ]
    add("image_manifest_pair_consistency", not manifest_errors and not pair_mismatches,
        "all CSV filename/hash pairs match the checksum manifest" if not manifest_errors and not pair_mismatches
        else "; ".join((manifest_errors + pair_mismatches)[:5]))

    missing_files = sorted(name for name in manifest if not (root / name).is_file())
    report["dataset"]["media_note"] = {
        "manifest_entries": len(manifest),
        "csv_hashed_image_names": len(image_names),
        "csv_hashed_image_digests": len(image_hashes),
        "csv_image_names_without_hash": sorted(missing_hash_names),
        "media_files_missing_from_checkout": missing_files,
        "interpretation": "Missing media bytes are unavailable for byte-level verification; absence is not a checksum mismatch."
    }


def check_experiment_iii(root: Path, report: dict) -> None:
    folder = root / "experiment_III"
    env = json.loads((folder / "environment.json").read_text(encoding="utf-8"))
    random_path = folder / "randomization.csv"
    with random_path.open("r", encoding="utf-8-sig", newline="") as stream:
        allocations = list(csv.DictReader(stream))

    checks = []
    def add(name: str, ok: bool, detail: str) -> None:
        checks.append({"name": name, "status": "PASS" if ok else "FAIL", "detail": detail})

    manifest_errors = []
    manifest = folder / "SHA256SUMS.txt"
    for line_no, line in enumerate(manifest.read_text(encoding="utf-8").splitlines(), start=1):
        if not line.strip():
            continue
        match = re.fullmatch(r"([0-9a-fA-F]{64})\s+(\S+)", line.strip())
        if not match:
            manifest_errors.append(f"line {line_no}: malformed entry")
            continue
        expected, relpath = match.groups()
        target = folder / relpath
        if not target.is_file():
            manifest_errors.append(f"{relpath}: missing")
        elif sha256(target) != expected.lower():
            manifest_errors.append(f"{relpath}: SHA-256 mismatch")
    add("freeze_manifest", not manifest_errors,
        "all listed Experiment III freeze files match SHA256SUMS.txt" if not manifest_errors else "; ".join(manifest_errors))

    protocol_snapshot = folder / "preregistered_protocol_frozen_2026-11-30.md"
    manifest_paths = {
        line.split()[-1] for line in manifest.read_text(encoding="utf-8").splitlines() if line.split()
    }
    historical_protocol_hash = str(env.get("protocol_sha256", "")).lower()
    redaction_path = folder / "privacy_redaction.json"
    if redaction_path.is_file():
        # Keep the original freeze metadata immutable. The current public copy
        # has a separate digest, explicitly linked to its historical source.
        redaction = json.loads(redaction_path.read_text(encoding="utf-8"))
        prompts = json.loads((folder / "prompts.json").read_text(encoding="utf-8"))
        redacted_hash = str(redaction.get("redacted_protocol_sha256", "")).lower()
        root_protocol = root / "phoenix_experiment_III_preregistered_protocol_2026.md"
        snapshot_ok = (
            bool(re.fullmatch(r"[0-9a-f]{64}", historical_protocol_hash))
            and bool(re.fullmatch(r"[0-9a-f]{64}", redacted_hash))
            and redacted_hash != historical_protocol_hash
            and redaction.get("original_protocol_sha256") == historical_protocol_hash
            and prompts.get("protocol_sha256") == historical_protocol_hash
            and bool(re.fullmatch(r"[0-9a-f]{40}", str(env.get("protocol_commit", ""))))
            and redaction.get("original_protocol_commit") == env.get("protocol_commit")
            and prompts.get("protocol_commit") == env.get("protocol_commit")
            and redaction.get("redacted_protocol_paths") == [
                "phoenix_experiment_III_preregistered_protocol_2026.md",
                "experiment_III/preregistered_protocol_frozen_2026-11-30.md",
            ]
            and {protocol_snapshot.name, redaction_path.name, "environment.json", "prompts.json"} <= manifest_paths
            and protocol_snapshot.is_file()
            and root_protocol.is_file()
            and sha256(protocol_snapshot) == sha256(root_protocol) == redacted_hash
        )
        snapshot_detail = (
            "both public protocol copies match the redacted digest; original commit and digest agree with historical metadata"
            if snapshot_ok else
            "redacted protocol, provenance, manifest coverage, historical metadata, or current digest mismatch"
        )
        manifest_note = (
            "The freeze manifest covers the privacy-redacted snapshot and provenance record. "
            "The original digest is preserved in environment.json and prompts.json; "
            "the original bytes are not verified by this working-tree check."
        )
    else:
        snapshot_ok = (
            protocol_snapshot.is_file()
            and bool(re.fullmatch(r"[0-9a-f]{64}", historical_protocol_hash))
            and sha256(protocol_snapshot) == historical_protocol_hash
            and protocol_snapshot.name in manifest_paths
        )
        snapshot_detail = (
            "frozen protocol copy is in the manifest and matches environment.protocol_sha256"
            if snapshot_ok else "protocol snapshot missing, unmanifested, or differs from environment.protocol_sha256"
        )
        manifest_note = "The manifest includes an exact protocol snapshot; authoritative hash equality is checked separately against environment.json."
    add("authoritative_protocol_snapshot", snapshot_ok, snapshot_detail)

    add("allocation_count", len(allocations) == EXPECTED_ALLOCATIONS,
        f"expected {EXPECTED_ALLOCATIONS}; observed {len(allocations)}")
    ids = [r.get("participant_id", "") for r in allocations]
    add("participant_ids_unique", len(ids) == len(set(ids)) and len(ids) == EXPECTED_ALLOCATIONS,
        "80 unique participant IDs" if len(ids) == EXPECTED_ALLOCATIONS == len(set(ids)) else "duplicate or missing participant IDs")

    block_ok = True
    block_errors = []
    for block in range(1, 21):
        group = [r for r in allocations if r.get("block") == str(block)]
        observed = [r.get("condition") for r in group]
        if len(group) != 4 or sorted(observed) != sorted(CONDITIONS):
            block_ok = False
            block_errors.append(f"block {block}: {observed}")
    add("four_conditions_per_block", block_ok,
        "each of 20 blocks contains A, B, C and D once" if block_ok else "; ".join(block_errors))

    try:
        rng = random.Random(int(env["randomization_seed_hex"], 16))
        regenerated = []
        for block in range(1, 21):
            conditions = list(CONDITIONS)
            rng.shuffle(conditions)
            regenerated.extend(conditions)
        observed = [r.get("condition") for r in sorted(allocations, key=lambda x: int(x["execution_position"]))]
        add("seed_reproduction", observed == regenerated,
            "allocation exactly reproduced from recorded seed" if observed == regenerated else "regenerated allocation differs")
    except Exception as exc:
        add("seed_reproduction", False, f"could not regenerate allocation: {exc}")

    add("no_experiment_iii_observations", env.get("data_collected") is False and env.get("agents_created") == 0,
        f"environment records data_collected={env.get('data_collected')}, agents_created={env.get('agents_created')}")

    report["experiment_III"] = {
        "checks": checks,
        "manifest_note": manifest_note
    }


def run_self_tests() -> list[dict]:
    tests = []
    def record(name: str, ok: bool) -> None:
        tests.append({"name": name, "status": "PASS" if ok else "FAIL"})
    record("sha256_known_vector", hashlib.sha256(b"abc").hexdigest() == "ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad")
    record("pipe_split", split_pipe("a.jpg | b.jpg") == ["a.jpg", "b.jpg"])
    record("condition_set", sorted(CONDITIONS) == ["A", "B", "C", "D"])
    record("seed_rng_deterministic", [random.Random(7).random() for _ in range(2)] == [random.Random(7).random() for _ in range(2)])
    return tests


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repo-root", type=Path, default=Path(__file__).resolve().parents[1])
    parser.add_argument("--self-test", action="store_true", help="run dependency-free synthetic unit checks")
    args = parser.parse_args()

    if args.self_test:
        tests = run_self_tests()
        print(json.dumps({"self_tests": tests}, indent=2))
        return 0 if all(t["status"] == "PASS" for t in tests) else 1

    report: dict = {"scope": "read-only integrity checks; not scientific inference"}
    try:
        check_dataset(args.repo_root, report)
        check_experiment_iii(args.repo_root, report)
    except Exception as exc:
        report["fatal_error"] = f"{type(exc).__name__}: {exc}"
        print(json.dumps(report, indent=2))
        return 2

    checks = report.get("dataset", {}).get("checks", []) + report.get("experiment_III", {}).get("checks", [])
    report["summary"] = {
        "passed": sum(c["status"] == "PASS" for c in checks),
        "failed": sum(c["status"] == "FAIL" for c in checks),
        "exit_code": 0 if all(c["status"] == "PASS" for c in checks) else 1
    }
    print(json.dumps(report, indent=2, ensure_ascii=False))
    return report["summary"]["exit_code"]


if __name__ == "__main__":
    sys.exit(main())
