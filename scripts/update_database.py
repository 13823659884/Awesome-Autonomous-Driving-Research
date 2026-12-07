"""Apply explicit reviewer decisions to the public catalog as one validated batch."""
import argparse
from datetime import date
import hashlib
import json
from deduplicate import identities
from library import PAPERS, ROOT, catalog_lock, json_text, read_json, save_files, taxonomy, validate_library
from render_readme import README, sync_readme

PENDING = ROOT / "review/pending.json"


def fingerprint(paper):
    data = json.dumps(paper, sort_keys=True, ensure_ascii=False, separators=(",", ":"))
    return hashlib.sha256(data.encode("utf-8")).hexdigest()


def apply_decisions(accepted, entries, today):
    index = {p["id"]: p for p in accepted}
    seen = set()
    for entry in entries:
        status = entry["status"]
        if status in {"pending", "reject"}:
            continue
        if status not in {"approve", "update"} or not str(entry.get("reviewed_by") or "").strip():
            raise ValueError("Approved and updated records need a valid status and reviewer")
        paper = {**entry["paper"]}
        pid = paper["id"]
        if pid in seen:
            raise ValueError(f"{pid}: multiple decisions in one batch")
        seen.add(pid)
        existing = index.get(pid)
        if status == "update" and existing is None:
            raise ValueError(f"{pid}: update requires an existing record ID")
        paper["added_at"] = existing["added_at"] if existing else paper.get("added_at") or today
        if existing == paper:
            continue
        if status == "approve" and existing:
            raise ValueError(f"{pid}: already exists; use an explicit update")
        if status == "update" and entry.get("expected_sha256") != fingerprint(existing):
            raise ValueError(f"{pid}: record changed or expected_sha256 is missing")
        index[pid] = paper
    result = list(index.values())
    validate_library(result, taxonomy())
    return result


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("decisions", nargs="?", type=lambda p: ROOT / p)
    cli.add_argument("--fingerprint", metavar="PAPER_ID")
    cli.add_argument("--dry-run", action="store_true")
    args = cli.parse_args()
    if args.fingerprint:
        existing = next((p for p in read_json(PAPERS) if p["id"] == args.fingerprint), None)
        if existing is None:
            cli.error("Unknown paper ID")
        print(fingerprint(existing))
        return
    if args.decisions is None:
        cli.error("Provide a reviewed decision file")
    with catalog_lock():
        accepted = read_json(PAPERS)
        entries = read_json(args.decisions)["candidates"]
        result = apply_decisions(accepted, entries, date.today().isoformat())
        existing = {p["id"]: p for p in accepted}
        changed = [p["id"] for p in result if p["id"] in existing and p != existing[p["id"]]]
        readme = sync_readme(README.read_text(encoding="utf-8"), result, taxonomy(), refresh=changed)
        pending = read_json(PENDING)
        queue = pending["candidates"].copy()
        for entry in entries:
            status = entry["status"]
            if status not in {"approve", "update", "reject"}:
                continue
            keys = identities(entry["paper"])
            for row in list(queue):
                if not keys & identities(row["paper"]):
                    continue
                if status == "reject":
                    if not str(entry.get("reviewed_by") or "").strip():
                        cli.error("Rejected candidates need a reviewer")
                    queue[queue.index(row)] = {**row, "status": "reject", "reviewed_by": entry["reviewed_by"]}
                else:
                    queue.remove(row)
        if not args.dry_run:
            changes = {README: readme}
            if result != accepted:
                changes[PAPERS] = json_text(result)
            if queue != pending["candidates"]:
                changes[PENDING] = json_text({"candidates": queue})
            save_files(changes)
        print(f"{len(result)} accepted records" + (" (dry run)" if args.dry_run else ""))


if __name__ == "__main__":
    main()

