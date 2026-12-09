"""Insert missing records into bounded Markdown sections without rewriting existing entries."""
import argparse
from collections import Counter
import html
import re
from urllib.parse import quote

from library import DATA, PAPERS, ROOT, catalog_lock, read_json, taxonomy, validate_library, write_text

README = ROOT / "README.md"
CARD_START = re.compile(r"^- [^\n]*<!-- paper:([a-z0-9-]+) -->\n", re.M)
CARD = re.compile(CARD_START.pattern + r".*?^  <!-- /paper:\1 -->\n", re.M | re.S)
YEAR = re.compile(r"^<!-- year:(\d{4}) -->\n", re.M)


def field(value):
    return re.sub(r"([\\`*\[\]_~])", r"\\\1", html.escape(" ".join(value.split()), quote=False))


def link(text, url):
    return f"[{text}]({quote(url, safe=':/%?=&#@+;,~!$*')})"


def block(text, name):
    front, back = f"<!-- {name}:start -->\n", f"<!-- {name}:end -->"
    if text.count(front) != 1 or text.count(back) != 1:
        raise ValueError(f"README needs exactly one {name} marker pair")
    start = text.index(front) + len(front)
    end = text.index(back)
    if start > end:
        raise ValueError(f"README marker order is wrong for {name}")
    return start, end


def place(text, name, body):
    start, end = block(text, name)
    return text[:start] + body + text[end:]


def paper_markdown(paper):
    links = [link(label, paper["links"][key]) for key, label in
             (("paper", "Paper"), ("code", "Code"), ("project", "Project"), ("dataset", "Data")) if paper["links"].get(key)]
    venue = field(paper.get("venue") or "Venue unconfirmed")
    return (
        f'- **{field(paper["title"])}** · *{venue}, {paper["year"]}* · {" · ".join(links)}'
        f' <!-- paper:{paper["id"]} -->\n'
        f'  <!-- /paper:{paper["id"]} -->\n'
    )


def insert(body, paper):
    years = list(YEAR.finditer(body))
    for i, marker in enumerate(years):
        year = int(marker[1])
        if year == paper["year"]:
            end = years[i + 1].start() if i + 1 < len(years) else len(body)
            prefix = body[:end].rstrip("\n") + "\n"
            return prefix + paper_markdown(paper) + body[len(prefix):]
        if year < paper["year"]:
            break
    else:
        marker = None
    position = marker.start() if marker else len(body)
    header = (f'<!-- year:{paper["year"]} -->\n\n'
              f'<a name="{paper["category"]}-{paper["year"]}"></a>\n\n### {paper["year"]}\n\n')
    return body[:position] + ("\n" if position else "") + header + paper_markdown(paper) + body[position:]


def sync_readme(text, papers, categories, *, refresh=()):
    validate_library(papers, categories)
    active = [c for c in categories if c["status"] == "active"]
    by_id = {p["id"]: p for p in papers}
    refresh = set(refresh)
    if unknown := refresh - by_id.keys():
        raise ValueError(f"Unknown paper IDs: {', '.join(sorted(unknown))}")
    start, end = block(text, "catalog")
    catalog = text[start:end]
    existing = {}
    for category in active:
        name = f'category-{category["id"]}'
        info = f'category-info-{category["id"]}'
        legacy = '<a name="category-knowledge-driven"></a>\n' if category["id"] == "driving-paradigms" else ""
        intro = (f'\n<a name="{name}"></a>\n{legacy}\n## {field(category["name"])}\n\n'
                 f'{field(category.get("description", ""))}\n\n')
        if f"<!-- {name}:start -->" not in catalog:
            catalog += (
                f'\n<!-- {info}:start -->\n{intro}<!-- {info}:end -->\n\n'
                f'<!-- {name}:start -->\n<!-- {name}:end -->\n\n'
            )
        elif f"<!-- {info}:start -->" in catalog:
            catalog = place(catalog, info, intro)
        pos, stop = block(catalog, name)
        body = catalog[pos:stop]
        for match in CARD.finditer(body):
            pid = match[1]
            if pid in existing:
                raise ValueError(f"README contains duplicate paper: {pid}")
            previous_years = list(YEAR.finditer(body, 0, match.start()))
            existing[pid] = (category["id"], int(previous_years[-1][1]) if previous_years else None)
    markers = [match[1] for match in CARD_START.finditer(catalog)]
    if Counter(markers) != Counter(existing.keys()):
        raise ValueError("A paper marker pair is damaged or is outside an active category")
    if existing.keys() - by_id.keys():
        raise ValueError("A README paper is absent from the database. Remove its Markdown and record together.")
    for pid, location in existing.items():
        paper = by_id[pid]
        if pid not in refresh and location != (paper["category"], paper["year"]):
            raise ValueError(f"{pid}: use --refresh to change its README category or year")
    ordered = sorted(papers, key=lambda p: (-p["year"], p["title"].casefold(), p["id"]))
    for paper in ordered:
        pid = paper["id"]
        if pid in existing and pid not in refresh:
            continue
        dest = f'category-{paper["category"]}'
        if pid in existing:
            previous = f"category-{existing[pid][0]}"
            pos, stop = block(catalog, previous)
            old = catalog[pos:stop]
            match = next(m for m in CARD.finditer(old) if m[1] == pid)
            replacement = paper_markdown(paper) if existing[pid] == (paper["category"], paper["year"]) else ""
            catalog = place(catalog, previous, old[:match.start()] + replacement + old[match.end():])
            if replacement:
                continue
        pos, stop = block(catalog, dest)
        catalog = place(catalog, dest, insert(catalog[pos:stop], paper))

    counts = Counter(p["category"] for p in papers)
    updated = max((max(p["verified_at"], p["added_at"]) for p in papers), default="unknown")
    repository = read_json(DATA / "catalog.json")["repository"]
    github = f"https://github.com/{repository}"
    shields = "https://img.shields.io"
    actions = f"{github}/actions/workflows/collect-papers.yml"
    date_badge = updated.replace("-", "--")
    stats = (
        f"[![GitHub stars]({shields}/github/stars/{repository}?style=flat)]({github}/stargazers) "
        f"[![Papers and resources: {len(papers)}]({shields}/badge/Records-{len(papers)}-blue)](data/papers.json) "
        f"![Last updated: {updated}]({shields}/badge/Updated-{date_badge}-informational) "
        f"[![GitHub Actions status]({actions}/badge.svg)]({actions})\n"
    )
    toc = "".join(f'- [{field(cat["name"])}](#category-{cat["id"]}) ({counts[cat["id"]]})\n' for cat in active)
    return place(place(place(text, "catalog", catalog), "stats", stats), "toc", toc)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Fail if any records or managed sections are missing.")
    parser.add_argument("--refresh", action="append", default=[], metavar="PAPER_ID")
    args = parser.parse_args()
    with catalog_lock():
        before = README.read_text(encoding="utf-8")
        papers = read_json(PAPERS)
        after = sync_readme(before, papers, taxonomy(), refresh=args.refresh)
        if args.check and before != after:
            parser.exit(1, "README and database need synchronization.\n")
        if before != after:
            write_text(README, after)
    print(f"README checked: {len(papers)} papers")


if __name__ == "__main__":
    main()

