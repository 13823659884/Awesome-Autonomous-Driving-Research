"""Synchronize the README navigation, recent additions and paper tables."""
import argparse
from collections import Counter, defaultdict
import html
import re
from urllib.parse import quote, urlsplit

from library import DATA, PAPERS, ROOT, SLUG, catalog_lock, read_json, taxonomy, validate_library, write_text

README = ROOT / "README.md"
SHIELDS = "https://img.shields.io"
TABLE = "| Title | Pub. & Date | Code / Project | TL;DR |\n| :--- | :--- | :--- | :--- |\n"
CARD = re.compile(r"^\| [^\n]*<!-- paper:([a-z0-9-]+) -->[^\n]*\|\n", re.M)
PAPER_MARKER = re.compile(r"<!-- paper:([a-z0-9-]+) -->")
TOPIC_START = re.compile(r"^<!-- (topic-[a-z0-9-]+):start -->$", re.M)
RECENT_LIMIT = 5


def field(value):
    return re.sub(r"([\\`*\[\]_~|])", r"\\\1", html.escape(" ".join(value.split()), quote=False))


def link(label, url):
    return f"[{label}]({quote(url, safe=':/%?=&#@+;,~!$*')})"


def badge(label, image, destination):
    return link(f"![{label}]({image})", destination)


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


def labeled_section(name, body):
    return f"<!-- {name}:start -->\n{body}<!-- {name}:end -->\n\n"


def sync_sections(text, sections):
    """Update named sections and insert new ones in the configured order."""
    names = list(sections)
    for index, (name, body) in enumerate(sections.items()):
        if f"<!-- {name}:start -->" in text:
            text = place(text, name, body)
            continue
        following = [text.find(f"<!-- {other}:start -->") for other in names[index + 1:]]
        position = min((offset for offset in following if offset >= 0), default=len(text))
        text = text[:position] + labeled_section(name, body) + text[position:]
    return text


def remove_section(text, name):
    start, end = block(text, name)
    first = start - len(f"<!-- {name}:start -->\n")
    last = end + len(f"<!-- {name}:end -->")
    return text[:first] + text[last:].removeprefix("\n").removeprefix("\n")


def topics_for(category, layout):
    default = {"id": "selected-research", "name": "Selected Research"}
    topics = layout["categories"].get(category["id"], {}).get("topics", [default])
    if not topics or any(not SLUG.fullmatch(topic["id"]) for topic in topics):
        raise ValueError(f'{category["id"]}: invalid README topic IDs')
    if len({topic["id"] for topic in topics}) != len(topics):
        raise ValueError(f'{category["id"]}: repeated README topic IDs')
    selectors = [bool(topic.get("ids") or topic.get("tags") or topic.get("title")) for topic in topics]
    if selectors != [True] * (len(topics) - 1) + [False]:
        raise ValueError(f'{category["id"]}: provide selectors and a final fallback topic')
    return topics


def group_topics(papers, topics):
    explicit = {identifier: topic["id"] for topic in topics for identifier in topic.get("ids", [])}
    rules = [(topic["id"], {tag.casefold() for tag in topic.get("tags", [])},
              re.compile(topic["title"], re.I) if topic.get("title") else None) for topic in topics[:-1]]
    grouped = defaultdict(list)
    for paper in sorted(papers, key=lambda p: (-p["year"], p["title"].casefold(), p["id"])):
        key = explicit.get(paper["id"])
        if not key:
            tags = {tag.casefold() for tag in paper["tags"]}
            key = next((slug for slug, expected, title in rules
                        if tags & expected or (title and title.search(paper["title"]))), topics[-1]["id"])
        grouped[key].append(paper)
    return grouped


def paper_link(paper):
    url = paper["links"]["paper"]
    doi = paper.get("doi") or ""
    registered = "https://doi.org/" + doi
    if (urlsplit(url).hostname in {"arxiv.org", "www.arxiv.org"}
            and (paper.get("venue") or "").casefold() not in {"", "arxiv"}
            and doi and not doi.lower().startswith("10.48550/")
            and any(source["url"].casefold() == registered.casefold() for source in paper["sources"])):
        return registered
    return url


def paper_title(paper, layout):
    title = layout["display_titles"].get(paper["id"], paper["title"])
    method = layout["methods"].get(paper["id"])
    if method:
        existing = re.search(r"\b" + re.escape(method) + r"\b", title, re.I)
        if existing:
            return field(title[:existing.start()]) + (
                " " if existing.start() and title[existing.start()-1].isspace() else ""
            ) + f"**{field(existing[0])}**" + (
                " " if title[existing.end():].startswith(" ") else ""
            ) + field(title[existing.end():])
        return f"{field(title)} (**{field(method)}**)"
    prefix = title.partition(":")[0]
    if ":" in title and len(prefix) <= 24 and re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9+._–-]*", prefix):
        if sum(c.isupper() for c in prefix) >= 2:
            return f"**{field(prefix)}**: {field(title.split(':', 1)[1])}"
    return field(title)


def paper_description(paper):
    sentence = re.split(r"(?<=[。！？!?])\s*", paper["summary_zh"].strip(), maxsplit=1)[0]
    return field(sentence)


def paper_markdown(paper, layout):
    if english := layout["english_titles"].get(paper["id"]):
        title = link(field(english), paper_link(paper)) + "<br>" + field(paper["title"])
    else:
        title = link(paper_title(paper, layout), paper_link(paper))
    venue = paper.get("venue") or ""
    venue = layout["venue_names"].get(venue, venue)
    year = str(paper["year"])
    publication = field(venue) if re.search(rf"\b{year}\b", venue) else field(f"{venue} {year}")
    resources = []
    urls = set()
    for key, label, color in (("code", "GitHub stars", ""), ("project", "Website", "28759b"),
                              ("dataset", "Data", "4b7663")):
        url = paper["links"].get(key)
        if not url or url.rstrip("/") in urls:
            continue
        urls.add(url.rstrip("/"))
        if key == "code":
            owner, repository, *_ = urlsplit(url).path.strip("/").split("/")
            image = f"{SHIELDS}/github/stars/{quote(owner)}/{quote(repository.removesuffix('.git'))}?style=flat-square&logo=github&label=Stars"
        else:
            image = f"{SHIELDS}/badge/{label}-{color}?style=flat-square"
        resources.append(badge(label, image, url))
    label = " ".join(resources) or "—"
    return f'| {title} <!-- paper:{paper["id"]} --> | {publication} | {label} | {paper_description(paper)} |\n'


def stored_rows(catalog):
    rows = {}
    for marker in TOPIC_START.finditer(catalog):
        name = marker[1]
        start, stop = block(catalog, name)
        _, separator, body = catalog[start:stop].partition(TABLE)
        matches = list(CARD.finditer(body))
        if not separator or body != "".join(match[0] for match in matches):
            raise ValueError(f"{name}: keep manual prose outside the managed table")
        for match in matches:
            if match[1] in rows:
                raise ValueError(f"README contains a repeated table row for {match[1]}")
            rows[match[1]] = match[0]
    if Counter(PAPER_MARKER.findall(catalog)) != Counter(rows.keys()):
        raise ValueError("A README paper row is outside a managed table or its marker is damaged")
    return rows


def render_catalog(catalog, papers, active, layout, refresh):
    rows = stored_rows(catalog)
    if missing := rows.keys() - {paper["id"] for paper in papers}:
        raise ValueError(f"Remove the README rows for deleted records: {', '.join(sorted(missing))}")
    by_category = defaultdict(list)
    for paper in papers:
        by_category[paper["category"]].append(paper)
    sections = {}
    toc = []
    for category in active:
        slug = category["id"]
        category_name = f"category-{slug}"
        layout_category = layout["categories"].get(slug, {})
        label = " ".join(filter(None, [layout_category.get("emoji"), field(category["name"])]))
        topics = topics_for(category, layout)
        grouped = group_topics(by_category[slug], topics)

        if f"<!-- {category_name}:start -->" in catalog:
            start, end = block(catalog, category_name)
            body = catalog[start:end]
        else:
            body = ""

        tables = {}
        links = []
        for topic in topics:
            key = topic["id"]
            if not grouped[key]:
                continue
            name = f"topic-{slug}-{key}"
            caption = field(topic["name"])
            papers_in_topic = grouped[key]
            content = "".join(rows[p["id"]] if p["id"] in rows and p["id"] not in refresh
                              else paper_markdown(p, layout) for p in papers_in_topic)
            tables[name] = f'\n<a name="{name}"></a>\n\n### {caption}\n\n{TABLE}{content}'
            links.append(link(caption, "#" + name))

        for name in TOPIC_START.findall(body):
            if name not in tables:
                body = remove_section(body, name)
        if not tables and not body.strip():
            continue
        count = len(by_category[slug])
        description = field(category.get("description", ""))
        legacy = '<a name="category-knowledge-driven"></a>\n' if slug == "driving-paradigms" else ""
        heading = f'\n<a name="{category_name}"></a>\n{legacy}\n## {label} · {count}\n\n{description}\n\n'
        if f"<!-- intro-{slug}:start -->" in body:
            body = place(body, f"intro-{slug}", heading)
        else:
            body = "\n" + labeled_section(f"intro-{slug}", heading) + body
        sections[category_name] = sync_sections(body, tables)
        if count:
            toc.append(f"- {link(label, '#' + category_name)} ({count})\n")
            toc.extend(f"  - {entry}\n" for entry in links)
    result = sync_sections(catalog, sections)
    if stored_rows(result).keys() != {paper["id"] for paper in papers}:
        raise ValueError("README tables must contain every catalog record exactly once")
    return result, "".join(toc)


def latest_additions(papers, active, layout):
    if not papers:
        return "Recent additions will appear here.\n"
    latest = max(p["added_at"] for p in papers)
    batch = [paper for paper in reversed(papers) if paper["added_at"] == latest]
    by_id = {category["id"]: category for category in active}
    selected = []
    seen = set()
    for paper in batch:
        if paper["category"] not in seen:
            seen.add(paper["category"])
            selected.append(paper)
    if len(selected) < RECENT_LIMIT:
        featured = {paper["id"] for paper in selected}
        selected.extend(paper for paper in batch if paper["id"] not in featured)
    lines = [f"**{latest}** · {len(batch)} {'entry' if len(batch) == 1 else 'entries'} added.\n\n"]
    for paper in selected[:RECENT_LIMIT]:
        category = paper["category"]
        direction = link(field(by_id[category]["name"]), f"#category-{category}")
        title = layout["display_titles"].get(paper["id"], paper["title"])
        lines.append(f'- {link(field(title), paper_link(paper))} · {direction}\n')
    return "".join(lines)


def sync_readme(text, papers, categories, *, refresh=()):
    validate_library(papers, categories)
    active = [c for c in categories if c["status"] == "active"]
    refresh = set(refresh)
    if unknown := refresh - {p["id"] for p in papers}:
        raise ValueError(f"Unknown paper IDs: {', '.join(sorted(unknown))}")
    layout = read_json(DATA / "readme_layout.json")
    start, end = block(text, "catalog")
    catalog, toc = render_catalog(text[start:end], papers, active, layout, refresh)

    updated = max((max(p["verified_at"], p["added_at"]) for p in papers), default="unknown")
    repository = read_json(DATA / "catalog.json")["repository"]
    github = f"https://github.com/{repository}"
    actions = f"{github}/actions/workflows/collect-papers.yml"
    date_badge = updated.replace("-", "--")
    stats = " ".join([
        badge("GitHub stars", f"{SHIELDS}/github/stars/{repository}?style=flat-square&logo=github", f"{github}/stargazers"),
        badge(f"Papers and resources: {len(papers)}", f"{SHIELDS}/badge/Records-{len(papers)}-blue?style=flat-square", "data/papers.json"),
        f"![Last updated: {updated}]({SHIELDS}/badge/Updated-{date_badge}-informational?style=flat-square)",
        badge("GitHub Actions status", f"{actions}/badge.svg", actions),
    ]) + "\n"
    for name, body in (("stats", stats), ("latest", latest_additions(papers, active, layout)), ("toc", toc), ("catalog", catalog)):
        text = place(text, name, body)
    return text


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
