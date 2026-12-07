"""Group source records and prepare an editable, unpublished review queue."""
import argparse
import hashlib
import sys
from urllib.error import HTTPError
from urllib.parse import urlsplit

from classify_papers import Model
from deduplicate import identities, matches
from library import DATA, PAPERS, ROOT, https_url, read_json, taxonomy, write_json


def group_records(records):
    groups = []
    for raw in records:
        if not raw.get("title") or not https_url(raw.get("paper_url")) or not https_url(raw.get("source_url")):
            continue
        keys = identities(raw)
        overlapping = [group for group in groups if keys & group["keys"]]
        if not overlapping:
            groups.append({"keys": keys, "records": [raw]})
            continue
        primary = overlapping[0]
        primary["keys"].update(keys)
        primary["records"].append(raw)
        for other in overlapping[1:]:
            primary["keys"].update(other["keys"])
            primary["records"].extend(other["records"])
            groups.remove(other)
    return groups


def candidate(group, accepted):
    variants = {}
    for original in group["records"]:
        record = {k: v for k, v in original.items() if k != "query"}
        current = variants.setdefault(record["source_url"], {**record, "queries": []})
        if original.get("query") not in current["queries"]:
            current["queries"].append(original.get("query"))
    variants = sorted(variants.values(), key=lambda row: (row["source"] == "arXiv", row["source_url"]))
    primary = variants[0]
    abstract_source = max(variants, key=lambda row: len(row.get("abstract") or ""))
    arxiv_ids = list(dict.fromkeys(r["arxiv_id"] for r in variants if r.get("arxiv_id")))
    selected = {
        **primary,
        "arxiv_id": arxiv_ids[0] if arxiv_ids else None,
        "arxiv_aliases": arxiv_ids[1:],
        "doi": next((r["doi"] for r in variants if r.get("doi")), None),
        "title_aliases": sorted({r["title"] for r in variants if r["title"] != primary["title"]}),
    }
    duplicate_matches = {}
    for variant in [selected, *variants]:
        for match in matches(variant, accepted):
            previous = duplicate_matches.get(match["id"], {})
            if match["exact"] or not previous:
                duplicate_matches[match["id"]] = match
    duplicate_matches = list(duplicate_matches.values())
    exact = [item for item in duplicate_matches if item["exact"]]
    if len(exact) == 1:
        existing = next(item for item in accepted if item["id"] == exact[0]["id"])
        ids = {key for key in group["keys"] if key[0] in {"doi", "arxiv_id"}}
        official_version = existing.get("venue") in (None, "", "arXiv") and any(
            row.get("primary") and not row.get("preprint") and row.get("venue") for row in variants
        )
        if ids <= identities(existing) and not official_version:
            return None
    digest = hashlib.sha256(repr(sorted(group["keys"])).encode("utf-8")).hexdigest()[:12]
    published = primary.get("published") or ""
    year = int(published[:4]) if published[:4].isdigit() else None
    draft = {
        "id": f"paper-{digest}", "title": selected["title"], "authors": primary.get("authors") or [],
        "year": year, "venue": primary.get("venue"), "category": None, "tags": [], "summary_zh": None,
        "arxiv_id": selected["arxiv_id"], "doi": selected["doi"],
        "arxiv_aliases": selected["arxiv_aliases"],
        "title_aliases": selected["title_aliases"], "added_at": None, "verified_at": None,
        "links": {"paper": primary["paper_url"], "code": None, "project": None},
        "sources": [{"label": f'{p["source"]} 元数据', "url": p["source_url"]} for p in variants],
        "verification_notes": [],
    }
    if not any(s["url"] == draft["links"]["paper"] for s in draft["sources"]):
        draft["sources"].append({"label": "DOI 原文", "url": draft["links"]["paper"]})
    resource_urls = sorted({url for r in variants for url in r.get("resource_candidates", [])})
    code_urls = []
    other_urls = []
    for url in resource_urls:
        parts = urlsplit(url)
        if parts.hostname == "github.com" and len(parts.path.strip("/").split("/")) == 2:
            code_urls.append(url)
        elif parts.hostname not in {"arxiv.org", "export.arxiv.org", "doi.org", "dx.doi.org"}:
            other_urls.append(url)
    return {
        "status": "pending", "reviewed_by": None, "paper": draft,
        "abstract": abstract_source.get("abstract") or None,
        "abstract_source": abstract_source["source_url"] if abstract_source.get("abstract") else None,
        "source_records": variants, "duplicate_matches": duplicate_matches,
        "resource_candidates": {"github_repositories": code_urls, "possible_project_links": other_urls},
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", default=ROOT / "review/raw.json", type=lambda p: ROOT / p)
    parser.add_argument("--out", default=ROOT / "review/candidates.json", type=lambda p: ROOT / p)
    parser.add_argument("--model-limit", type=int, default=24, help="Maximum proposed classifications, 0 for metadata only.")
    args = parser.parse_args()
    if args.model_limit < 0:
        parser.error("--model-limit needs a non-negative count")
    raw = read_json(args.input)
    accepted = read_json(PAPERS)
    categories = [c for c in taxonomy() if c["status"] == "active"]
    vocabulary = read_json(DATA / "keywords.json")["vocabulary"]
    model = Model() if args.model_limit else None
    candidates = []
    remaining = args.model_limit
    for group in group_records(raw["records"]):
        entry = candidate(group, accepted)
        if entry is None:
            continue
        entry.update({"proposal": None, "model_status": "manual"})
        if model and model.enabled and remaining and entry["abstract"]:
            remaining -= 1
            try:
                entry["proposal"] = model.propose(entry["paper"]["title"], entry["abstract"], categories, vocabulary)
                entry["model_status"] = "proposed"
            except (OSError, ValueError, KeyError, IndexError, TypeError) as error:
                detail = f"HTTP {error.code}" if isinstance(error, HTTPError) else type(error).__name__
                entry["model_status"] = f"failed: {detail}"
                print(f"Model proposal failed for {entry['paper']['id']}: {detail}", file=sys.stderr)
        candidates.append(entry)
    write_json(args.out, {"collected_at": raw["collected_at"], "source_errors": raw["errors"],
                          "candidates": candidates})
    print(f"{len(candidates)} candidate groups, {sum(bool(c['proposal']) for c in candidates)} model proposals")


if __name__ == "__main__":
    main()

