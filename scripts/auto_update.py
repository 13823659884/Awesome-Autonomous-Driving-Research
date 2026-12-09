"""Collect, screen and incrementally update the GitHub paper catalog."""
import argparse
import json
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timedelta, timezone
import re
from urllib.error import HTTPError, URLError
from urllib.parse import quote
from xml.etree import ElementTree

from classify_papers import Model
from catalog_topic import PHYSICAL_DOMAIN, contextual_tags
from deduplicate import identities, normalized
from fetch_papers import CROSSREF, http_read, parse_crossref
from library import (DATA, DOI, PAPERS, ROOT, catalog_lock, json_text, read_json,
                     save_files, taxonomy, validate_paper, write_json)
from parse_papers import candidate, group_records
from render_readme import README, sync_readme
from rule_screen import RETRACTED, RuleScreen
from source_adapters import ADAPTERS, PaperHTML, arxiv_from, fetch_from, raw_record, METHOD, PROCEEDINGS_DRIVING

PENDING = ROOT / "review/pending.json"
PROVIDER_ORDER = {name: i for i, name in enumerate(ADAPTERS)}
SOURCE_ERRORS = (OSError, HTTPError, URLError, ValueError, ElementTree.ParseError, KeyError,
                 TypeError, AttributeError, IndexError, OverflowError)


def error_name(error):
    return f"HTTP {error.code}" if isinstance(error, HTTPError) else type(error).__name__


def collect_provider(source, queries, start, end, limit):
    records, runs = [], []
    for query in queries:
        try:
            rows = fetch_from(source, query, start, end, limit)
            records.extend({**row, "query": query} for row in rows)
            runs.append({"query": query, "status": "ok", "found": len(rows)})
            print(f"{source}: {len(rows)} matches", flush=True)
        except SOURCE_ERRORS as error:
            runs.append({"query": query, "status": "failed", "error": error_name(error)})
            print(f"{source}: {error_name(error)}", flush=True)
            if isinstance(error, HTTPError) and error.code in {401, 403, 429} and source in {
                "openalex", "semantic-scholar"
            }:
                for skipped in queries[len(runs):]:
                    runs.append({"query": skipped, "status": "skipped", "error": error_name(error)})
                break
    return source, records, runs


def collect(config, selected, start, end, limit):
    records, providers = [], {}
    subjects = dict.fromkeys(selected or ADAPTERS)
    with ThreadPoolExecutor(max_workers=min(7, len(subjects))) as pool:
        jobs = [pool.submit(collect_provider, source, config["queries"].get(source, []), start, end, limit)
                for source in subjects]
        for future in jobs:
            source, batch, runs = future.result()
            records.extend(batch)
            providers[source] = runs
    return {"collected_at": end.isoformat(), "from": start.isoformat(), "providers": providers, "records": records}


def get_arxiv(paper):
    pid = arxiv_from(paper.get("arxiv_id"))
    if not pid:
        return None, "primary_source_unverified"
    url = f"https://arxiv.org/abs/{pid}"
    try:
        doc = PaperHTML(http_read(url, interval=.4))
    except SOURCE_ERRORS as error:
        return None, f"arxiv_link_{error_name(error)}"
    title = doc.first("citation_title")
    names = doc.meta["citation_author"]
    if not title or normalized(title) not in {
        normalized(paper["title"]), *(normalized(alias) for alias in paper.get("title_aliases", []))
    }:
        return None, "arxiv_metadata_mismatch"
    abstract = doc.first("citation_abstract") or next(iter(doc.fields["abstract"]), "")
    abstract = re.sub(r"^Abstract\s*:\s*", "", abstract).strip()
    if not abstract:
        abstract = next((row["abstract"] for row in paper.get("_records", [])
                         if row["source"] == "arXiv" and row.get("abstract")), "")
    published = doc.first("citation_date", "citation_publication_date", "dc.date").replace("/", "-")
    return raw_record("arXiv", url, url, title, names, published, abstract, venue="arXiv",
                      arxiv=pid, primary=True, preprint=True), None


def primary_for(draft, source_records):
    formal = sorted(
        (row for row in source_records if row.get("primary") and row.get("venue") and not row.get("preprint")),
        key=lambda row: (row["source"] != "CVF", row["source_url"]),
    )
    if formal:
        return formal[0], None
    for row in source_records:
        doi = row.get("doi") or ""
        if row["source"] != "Crossref" or not DOI.fullmatch(doi) or doi.lower().startswith("10.48550/"):
            continue
        try:
            work = json.loads(http_read(f"{CROSSREF}/{quote(doi, safe='/')}", interval=.5))["message"]
            trusted = parse_crossref(json.dumps({"message": {"items": [work]}}))[0]
        except SOURCE_ERRORS:
            continue
        valid_titles = {normalized(draft["title"]), *(normalized(t) for t in draft.get("title_aliases", []))}
        if (trusted["doi"].casefold() == doi.casefold() and normalized(trusted["title"]) in valid_titles
                and trusted.get("venue") and trusted.get("abstract")
                and work.get("type") in {"journal-article", "proceedings-article"}
                and not work.get("update-to")):
            return {**trusted, "primary": True, "preprint": False}, None
    return get_arxiv({**draft, "_records": source_records})


def provisional(group, accepted):
    row = candidate(group, accepted)
    if row:
        row["source_records"].sort(key=lambda record: (
            PROVIDER_ORDER.get(record["source"].casefold(), 99), record["source_url"]
        ))
    return row


def potential(item):
    if item["duplicate_matches"]:
        return True
    abstract = item["abstract"] or ""
    title = item["paper"]["title"]
    if PHYSICAL_DOMAIN.search(title):
        return True
    return bool((PROCEEDINGS_DRIVING.search(abstract) or PROCEEDINGS_DRIVING.search(title)) and
                (METHOD.search(abstract) or METHOD.search(title)))


def stable_pending(item, reason, assessment, proposal, today):
    paper = item["paper"].copy()
    draft = paper.copy()
    draft.update({"category": assessment.get("category"), "tags": assessment.get("tags") or [],
                  "summary_zh": assessment.get("summary_zh")})
    if proposal and proposal["relevance"] == "relevant":
        draft.update({key: proposal[key] for key in ("category", "tags", "summary_zh")})
    return {
        "status": "pending", "reviewed_by": None, "reason": reason, "first_seen": today,
        "paper": draft, "abstract_source": item.get("abstract_source"), "abstract_available": bool(item["abstract"]),
        "resource_candidates": item["resource_candidates"], "duplicate_matches": item["duplicate_matches"],
    }


def finalize(item, primary, assessment, proposal, today):
    draft = item["paper"].copy()
    # Bibliographic fields are supplied solely by the verified primary source.
    added_doi = primary.get("doi")
    if not added_doi and primary.get("arxiv_id"):
        added_doi = next((row.get("doi") for row in item["source_records"] if
                         row.get("arxiv_id") == primary["arxiv_id"] and
                         (row.get("doi") or "").lower().startswith("10.48550/arxiv.")), None)
    year_string = str(primary.get("published", ""))[:4]
    notes = ["自动收录：已核实公开原文及摘要。"]
    if primary["preprint"]:
        notes.append("按 arXiv 预印本收录，正式发表信息可另行补核。")
    hints = item["resource_candidates"]
    if any(hints.values()):
        notes.append("来源提供了配套链接线索，代码与项目入口待核验。")
    notes.append("中文简介经摘要规则生成。" if not proposal else "中文简介经模型辅助生成，依据论文摘要。")
    sources = list(draft["sources"])
    if not any(s["url"] == primary["paper_url"] for s in sources):
        sources.insert(0, {"label": f'{primary["source"]} 原始论文', "url": primary["paper_url"]})
    aliases = sorted({title for title in [draft["title"], *draft.get("title_aliases", [])]
                      if normalized(title) != normalized(primary["title"])})
    a_id = primary.get("arxiv_id")
    ids = sorted({value for value in [draft.get("arxiv_id"), *draft.get("arxiv_aliases", [])] if value and value != a_id})
    if not a_id and ids:
        a_id = ids.pop(0)
    slug = f'arxiv-{a_id.replace(".", "-").replace("/", "-")}' if a_id else draft["id"]
    draft.update({
        "id": slug, "title": primary["title"], "authors": primary["authors"],
        "year": int(year_string) if year_string.isdigit() else None, "venue": primary["venue"],
        "category": (proposal or assessment)["category"],
        "tags": contextual_tags(primary["title"], primary.get("abstract") or "", (proposal or assessment)["tags"]),
        "summary_zh": (proposal or assessment)["summary_zh"], "summary_origin": "model" if proposal else "rules",
        "summary_source": primary["paper_url"], "arxiv_id": a_id, "arxiv_aliases": ids,
        "title_aliases": aliases, "doi": added_doi, "added_at": today, "verified_at": today,
        "links": {"paper": primary["paper_url"], "code": None, "project": None},
        "sources": sources, "verification_notes": notes,
    })
    if any(hints.values()):
        draft["resource_hints"] = hints
    return draft


def review_matches(rows, item):
    keys = identities(item["paper"])
    return [r for r in rows if keys & identities(r["paper"])]


def plan_update(papers, pending, raw, categories, vocabulary, today, *, model_limit, max_add):
    active = [c for c in categories if c["status"] == "active"]
    active_ids = {c["id"] for c in active}
    screen = RuleScreen()
    model, model_errors = None, []
    if model_limit:
        try:
            model = Model()
        except ValueError:
            model_errors.append("配置不完整，按规则运行")
    reports = Counter()
    added, queue = [], pending.copy()
    groups = group_records(raw["records"])
    groups.sort(key=lambda g: max(str(r.get("published") or "") for r in g["records"]), reverse=True)
    for group in groups:
        item = provisional(group, papers + added)
        if not item:
            reports["known_duplicate"] += 1
            continue
        if not potential(item):
            reports["outside_scope"] += 1
            continue
        matching = review_matches(queue, item)
        if any(r.get("status") != "pending" or r.get("reviewed_by") for r in matching):
            reports["reviewer_decision_preserved"] += 1
            continue
        reason, primary, proposal = None, None, None
        assessment = screen.assess(item["abstract"], active_ids)
        if item["duplicate_matches"]:
            reason = "possible_duplicate_or_related_version"
        elif any(RETRACTED.search(f'{r["title"]} {r.get("comments", "")} {r.get("abstract", "")[:400]}')
                 for r in item["source_records"]):
            reason = "withdrawn_or_retracted"
        elif assessment["status"] != "relevant":
            reason = assessment["status"]
        elif len(added) >= max_add:
            reason = "publication_limit_reached"
        if not reason:
            primary, reason = primary_for(item["paper"], item["source_records"])
            if primary:
                assessment = screen.assess(primary.get("abstract"), active_ids)
                if assessment["status"] != "relevant":
                    reason = assessment["status"]
        # Let the model help both eligible papers and uncertain topical candidates.
        model_input = primary.get("abstract") if not reason and primary else item["abstract"]
        if model and model.enabled and model_limit and model_input and reason not in {
            "possible_duplicate_or_related_version", "withdrawn_or_retracted", "publication_limit_reached",
        }:
            model_limit -= 1
            try:
                keywords = sorted({word for record in item["source_records"]
                                   for word in record.get("source_keywords") or [] if isinstance(word, str)})
                proposal = model.propose(item["paper"]["title"], model_input, active, vocabulary, keywords=keywords)
                reports["model_proposals"] += 1
                if not reason and (proposal["relevance"] != "relevant" or proposal["category"] != assessment["category"]):
                    reason = "model_and_rules_disagree"
            except (OSError, ValueError, KeyError, IndexError, TypeError) as e:
                reports["model_failed"] += 1
                model_errors.append(error_name(e))
                reason = reason or "model_request_failed"
        if not reason:
            published = finalize(item, primary, assessment, proposal, today)
            problems = validate_paper(published, active_ids)
            if any(normalized(author) in {"anonymous", "unknown", "et al"} for author in published["authors"]):
                problems.append("unconfirmed author names")
            if published["id"] in {old["id"] for old in papers + added}:
                problems.append("identifier already used")
            if problems:
                reason = "missing_or_conflicting_metadata"
            else:
                added.append(published)
                for old in matching:
                    queue.remove(old)
                continue
        reports[reason] += 1
        if matching:
            continue
        queue.append(stable_pending(item, reason, assessment, proposal, today))
        reports["new_pending"] += 1
    accepted_keys = set().union(*(identities(p) for p in papers + added))
    queue = [row for row in queue if row.get("status") != "pending" or row.get("reviewed_by") or
             not (identities(row["paper"]) & accepted_keys) or
             row.get("reason") == "possible_duplicate_or_related_version"]
    return added, queue, dict(reports), model_errors


def print_report(report):
    print(f'{report["raw_records"]} raw metadata rows, {len(report["added"])} additions, '
          f'{report["pending_total"]} in review')
    for key, value in sorted(report["outcomes"].items()):
        print(f"{key}: {value}")
    for item in report["added"]:
        print(f'+ {item["id"]}: {item["title"]}')


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--days", type=int, default=21)
    cli.add_argument("--limit", type=int, default=8)
    cli.add_argument("--max-add", type=int, default=8, help="Use 0 to queue all candidates.")
    cli.add_argument("--model-limit", type=int, default=8)
    cli.add_argument("--source", action="append", choices=ADAPTERS)
    cli.add_argument("--input", type=lambda p: ROOT / p, help="Replay an existing collection.")
    cli.add_argument("--snapshot", type=lambda p: ROOT / p, help="Save a private local copy of full metadata.")
    cli.add_argument("--report", type=lambda p: ROOT / p, default=ROOT / ".runs/latest.json")
    cli.add_argument("--dry-run", action="store_true")
    args = cli.parse_args()
    if not (1 <= args.days <= 3650 and 1 <= args.limit <= 50 and 0 <= args.max_add <= 50
            and 0 <= args.model_limit <= 50):
        cli.error("Invalid days, limit or publication/model rate")
    today = datetime.now(timezone.utc).date()
    config = read_json(DATA / "keywords.json")
    raw = read_json(args.input) if args.input else collect(
        config, args.source, today - timedelta(days=args.days - 1), today, args.limit)
    if args.snapshot:
        write_json(args.snapshot, raw)
    provider_stats = raw["providers"]
    if not any(run["status"] == "ok" for runs in provider_stats.values() for run in runs):
        write_json(args.report, {"status": "all_sources_failed", "providers": provider_stats, "date": str(today)})
        cli.exit(1, "All metadata requests failed. Catalog and review queue were preserved.\n")
    with catalog_lock():
        categories = taxonomy()
        before = read_json(PAPERS)
        pending = read_json(PENDING)["candidates"]
        added, queue, outcomes, model_errors = plan_update(
            before, pending, raw, categories, config["vocabulary"], today.isoformat(),
            max_add=args.max_add, model_limit=args.model_limit,
        )
        readme = sync_readme(README.read_text(encoding="utf-8"), before + added, categories)
        report = {"status":"dry_run" if args.dry_run else "completed", "date": today.isoformat(),
                  "window_start": raw["from"], "providers": provider_stats, "raw_records": len(raw["records"]),
                  "outcomes": outcomes, "model_errors": model_errors, "pending_total": len(queue),
                  "added": [{"id": p["id"], "title": p["title"], "category": p["category"],
                             "source": p["links"]["paper"], "summary_origin": p["summary_origin"]} for p in added]}
        if not args.dry_run:
            changes = {README: readme}
            if added:
                changes[PAPERS] = json_text(before + added)
            if queue != pending:
                changes[PENDING] = json_text({"candidates": queue})
            save_files(changes)
    write_json(args.report, report)
    print_report(report)


if __name__ == "__main__":
    main()

