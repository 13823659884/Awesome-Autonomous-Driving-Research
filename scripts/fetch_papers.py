"""Fetch unreviewed metadata using official arXiv and Crossref interfaces."""
import argparse
from datetime import datetime, timedelta, timezone
from email.utils import parsedate_to_datetime
from html import unescape
import json
import os
import re
import sys
from time import monotonic, sleep
from urllib.error import HTTPError, URLError
from urllib.parse import urlencode
from urllib.request import Request, urlopen
from xml.etree import ElementTree

from deduplicate import arxiv_id
from library import DATA, ROOT, https_url, read_json, write_json

ARXIV = "https://export.arxiv.org/api/query"
CROSSREF = "https://api.crossref.org/works"
NS = {"atom": "http://www.w3.org/2005/Atom", "arxiv": "http://arxiv.org/schemas/atom"}
last_request = {}
RETRYABLE = {408, 429, 500, 502, 503, 504}


def clean(text):
    return " ".join(text.split()) if isinstance(text, str) else ""


def http_read(url, *, params=None, interval=0, headers=None, body=None):
    address = f"{url}?{urlencode(params)}" if params else url
    request_headers = {"User-Agent": "DriveIndex/1.0", **(headers or {})}
    request = Request(address, headers={k: v for k, v in request_headers.items() if v}, data=body)
    for attempt in range(3):
        sleep(max(0, last_request.get(url, 0) + interval - monotonic()))
        last_request[url] = monotonic()
        try:
            with urlopen(request, timeout=24) as response:
                return response.read()
        except HTTPError as error:
            if error.code not in RETRYABLE or attempt == 2:
                raise
            retry = error.headers.get("Retry-After", "")
            wait = 2 ** attempt
            if retry.isdigit():
                wait = int(retry)
            elif retry:
                try:
                    wait = (parsedate_to_datetime(retry) - datetime.now(timezone.utc)).total_seconds()
                except (TypeError, ValueError):
                    pass
            if wait > 30:
                raise
            sleep(max(0, wait))
        except (URLError, TimeoutError):
            if attempt == 2:
                raise
            sleep(2 ** attempt)


def resources(*texts):
    links = set()
    for text in texts:
        for url in re.findall(r'https://[^\s<>"{}]+', text or ""):
            url = url.rstrip(".,;)]")
            if https_url(url):
                links.add(url)
    return sorted(links)


def parse_arxiv(payload):
    feed = ElementTree.fromstring(payload)
    records = []
    for entry in feed.findall("atom:entry", NS):
        def field(key):
            return clean(entry.findtext(key, namespaces=NS))

        raw_id = field("atom:id")
        if raw_id.endswith("/api/errors"):
            raise ValueError(field("atom:summary") or "arXiv API returned an error entry")
        pid = arxiv_id(raw_id)
        abstract = field("atom:summary")
        comment = field("arxiv:comment")
        paper_url = f"https://arxiv.org/abs/{pid}"
        records.append({
            "source": "arXiv", "source_url": paper_url, "paper_url": paper_url,
            "title": field("atom:title"), "abstract": abstract,
            "authors": [clean(node.text) for node in entry.findall("atom:author/atom:name", NS)],
            "published": field("atom:published")[:10], "venue": "arXiv",
            "venue_hint": field("arxiv:journal_ref") or None, "doi": field("arxiv:doi") or None,
            "arxiv_id": pid, "comments": comment,
            "resource_candidates": resources(abstract, comment),
        })
    return records


def parse_crossref(payload):
    records = []
    for item in json.loads(payload)["message"]["items"]:
        title = next(iter(item.get("title") or []), "")
        doi = item.get("DOI")
        if not title or not doi:
            continue
        parts = item.get("published", {}).get("date-parts", [[]])[0]
        published = "-".join(f"{value:02d}" if i else str(value) for i, value in enumerate(parts))
        abstract = clean(unescape(re.sub(r"<[^>]*>", " ", item.get("abstract") or "")))
        arxiv_links = [link.get("URL", "") for link in item.get("link", [])]
        for relation in item.get("relation", {}).get("has-preprint", []):
            relation_id = relation.get("id", "")
            if relation_id.casefold().startswith("10.48550/arxiv."):
                arxiv_links.append("https://arxiv.org/abs/" + relation_id.split(".", 2)[-1])
            else:
                arxiv_links.append(relation_id)
        pid = next((arxiv_id(url) for url in arxiv_links if re.match(r"https?://(?:www\.)?arxiv\.org/(?:abs|pdf)/", url)), None)
        paper_url = f"https://doi.org/{doi}"
        records.append({
            "source": "Crossref", "source_url": f"{CROSSREF}/{doi}", "paper_url": paper_url,
            "title": clean(title), "abstract": abstract, "doi": doi, "arxiv_id": pid,
            "authors": [clean(f"{author.get('given', '')} {author.get('family') or author.get('name', '')}")
                        for author in item.get("author", [])],
            "published": published, "venue": next(iter(item.get("container-title") or []), None),
            "venue_hint": None, "comments": "", "resource_candidates": resources(abstract),
        })
    return records


def fetch_arxiv(query, start, end, limit):
    window = f'submittedDate:[{start:%Y%m%d}0000 TO {end:%Y%m%d}2359]'
    return parse_arxiv(http_read(ARXIV, params={
        "search_query": f"({query}) AND {window}", "start": 0, "max_results": limit,
        "sortBy": "submittedDate", "sortOrder": "descending",
    }, interval=3.2))


def fetch_crossref(query, start, end, limit):
    params = {
        "query.bibliographic": query, "rows": limit,
        "filter": f"from-pub-date:{start.isoformat()},until-pub-date:{end.isoformat()}",
    }
    if mailto := os.environ.get("CROSSREF_MAILTO"):
        params["mailto"] = mailto
    return parse_crossref(http_read(CROSSREF, params=params, interval=1.2))


SOURCES = {"arxiv": fetch_arxiv, "crossref": fetch_crossref}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--days", type=int, default=30)
    parser.add_argument("--limit", type=int, default=12, help="Results per query and source (1–100).")
    parser.add_argument("--source", action="append", choices=SOURCES, help="Repeat to choose multiple sources.")
    parser.add_argument("--out", type=lambda p: ROOT / p, default=ROOT / "review/raw.json")
    args = parser.parse_args()
    if not 1 <= args.days <= 3650 or not 1 <= args.limit <= 100:
        parser.error("Choose days in 1–3650 and limit in 1–100")
    end = datetime.now(timezone.utc).date()
    start = end - timedelta(days=args.days - 1)
    records, errors, succeeded = [], [], 0
    queries = read_json(DATA / "keywords.json")["queries"]
    for source in dict.fromkeys(args.source or SOURCES):
        for query in queries[source]:
            try:
                batch = SOURCES[source](query, start, end, args.limit)
                records.extend({**entry, "query": query} for entry in batch)
                succeeded += 1
                print(f"{source}: {len(batch)} records")
            except (OSError, HTTPError, ValueError, ElementTree.ParseError, KeyError) as error:
                detail = f"HTTP {error.code}" if isinstance(error, HTTPError) else type(error).__name__
                errors.append({"source": source, "query": query, "error": detail})
                print(f"{source}: {detail}", file=sys.stderr)
    if not succeeded:
        parser.exit(1, "All metadata requests failed. No output written.\n")
    write_json(args.out, {"collected_at": end.isoformat(), "from": start.isoformat(),
                          "errors": errors, "records": records})
    print(f"{len(records)} raw matches, {len(errors)} failed queries")


if __name__ == "__main__":
    main()

