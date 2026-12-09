"""Additional public bibliographic and proceedings sources."""
from collections import defaultdict
from datetime import datetime, timezone
from html.parser import HTMLParser
import json
import os
import re
from urllib.error import HTTPError
from urllib.parse import quote, urljoin, urlsplit

from deduplicate import arxiv_id, normalized
from fetch_papers import clean, fetch_arxiv, fetch_crossref, http_read, resources
from library import ARXIV_ID, DOI, https_url

CVF = "https://openaccess.thecvf.com"
PMLR = "https://proceedings.mlr.press"
NEURIPS = "https://proceedings.neurips.cc"
OPENALEX = "https://api.openalex.org/works"
SEMANTIC = "https://api.semanticscholar.org/graph/v1/paper/search"
OPENREVIEW = "https://api2.openreview.net/notes/search"
ARXIV_URL = re.compile(r"https?://(?:www\.|export\.)?arxiv\.org/(?:abs|pdf)/\S+", re.I)
PROCEEDINGS_HOSTS = {"openaccess.thecvf.com", "proceedings.mlr.press", "proceedings.neurips.cc"}
DRIVING = re.compile(r"autonom(?:ous|y)|(?:self|end-to-end)[- ]driv|driv(?:ing|er)|traffic|vehicl", re.I)
PROCEEDINGS_DRIVING = re.compile(r"\b(?:driv(?:ing|er)|road scenes?|vehicl\w*|traffic)\b", re.I)
METHOD = re.compile(r"world model|vision.language|language model|vl[am]|occupan|knowledge|"
                    r"reason|diffusion|planning|decision|simulation|generative|prediction|"
                    r"predictive|end.to.end|simulator|lidar|retrieval|embodied|physical ai|"
                    r"physics.informed|dynamics|friction|state estimation|adaptation|benchmark|dataset", re.I)


def arxiv_from(*values):
    for value in values:
        if not isinstance(value, str) or not value:
            continue
        if ARXIV_URL.fullmatch(value):
            value = arxiv_id(value)
        if ARXIV_ID.fullmatch(value):
            return value
    return None


def bare_doi(value):
    value = re.sub(r"^(?:https?://(?:dx\.)?doi\.org/|doi:\s*)", "", clean(value), flags=re.I)
    return value if DOI.fullmatch(value) else None


def inverted_abstract(index):
    if not index:
        return ""
    return " ".join(token for _, token in sorted((position, token)
                    for token, positions in index.items() for position in positions))


def raw_record(source, source_url, paper_url, title, authors, published, abstract="", *,
               venue=None, doi=None, arxiv=None, keywords=(), hints=(), primary=False, preprint=False):
    abstract = clean(abstract)
    names = []
    for author in authors if isinstance(authors, (list, tuple)) else []:
        if isinstance(author, dict):
            author = author.get("name") or author.get("fullname") or author.get("display_name")
        if name := clean(author):
            names.append(name)
    return {
        "source": source, "source_url": source_url, "paper_url": paper_url,
        "title": clean(title), "authors": names,
        "published": str(published or ""), "abstract": abstract, "venue": clean(venue) or None,
        "doi": bare_doi(doi), "arxiv_id": arxiv_from(arxiv),
        "source_keywords": [clean(word) for word in keywords if clean(word)] if isinstance(keywords, (list, tuple)) else [],
        "resource_candidates": sorted(set(resources(abstract)) | {url for url in hints if https_url(url)}),
        "primary": primary, "preprint": preprint,
    }


def parse_openalex(payload):
    for item in payload.get("results", []):
        doi = bare_doi(item.get("doi"))
        location = item.get("primary_location") or {}
        source = location.get("source") or {}
        related = [item.get("id")] + [
            (loc or {}).get("landing_page_url") for loc in item.get("locations", [])
        ]
        pid = arxiv_from(*related)
        url = location.get("landing_page_url") or (f"https://doi.org/{doi}" if doi else item["id"])
        yield raw_record("OpenAlex", item["id"], url, item.get("title"),
                         [(authorship.get("author") or {}).get("display_name") for authorship in item.get("authorships", [])],
                         item.get("publication_date") or item.get("publication_year"),
                         inverted_abstract(item.get("abstract_inverted_index")),
                         venue=source.get("display_name"), doi=doi, arxiv=pid,
                         keywords=[word["display_name"] for word in item.get("keywords", []) if word.get("display_name")],
                         preprint=item.get("type") == "preprint")


def fetch_openalex(query, start, end, limit):
    key = os.environ.get("OPENALEX_API_KEY", "").strip()
    headers = {"Authorization": f"Bearer {key}"} if key else None
    payload = json.loads(http_read(OPENALEX, params={
        "search": query, "per_page": limit,
        "filter": f"from_publication_date:{start},to_publication_date:{end}",
        "select": "id,doi,title,publication_date,primary_location,locations,type,authorships,abstract_inverted_index,keywords",
    }, headers=headers, interval=.5))
    return list(parse_openalex(payload))


def parse_semantic(payload):
    for item in payload.get("data", []):
        ids = item.get("externalIds") or {}
        doi = bare_doi(ids.get("DOI"))
        pid = arxiv_from(ids.get("ArXiv"))
        url = f"https://doi.org/{doi}" if doi else f"https://arxiv.org/abs/{pid}" if pid else item.get("url")
        yield raw_record("Semantic Scholar", item.get("url"), url, item.get("title"),
                         [author.get("name") for author in item.get("authors", [])],
                         item.get("publicationDate") or item.get("year"), item.get("abstract"),
                         venue=item.get("venue") or (item.get("publicationVenue") or {}).get("name"),
                         doi=doi, arxiv=pid, keywords=item.get("fieldsOfStudy") or [])


def fetch_semantic(query, start, end, limit):
    key = os.environ.get("SEMANTIC_SCHOLAR_API_KEY", "").strip()
    headers = {"x-api-key": key} if key else None
    payload = json.loads(http_read(SEMANTIC, params={
        "query": query, "limit": limit, "publicationDateOrYear": f"{start}:{end}",
        "fields": "title,authors,year,abstract,venue,url,externalIds,publicationDate,publicationVenue,fieldsOfStudy",
    }, interval=1.2, headers=headers))
    return list(parse_semantic(payload))


def parse_openreview(payload, start, end):
    for note in payload.get("notes", []):
        forum = note.get("forum") or note.get("id")
        if not forum or note.get("id") != forum or note.get("ddate"):
            continue
        def value(key, default=None):
            return (note.get("content", {}).get(key) or {}).get("value", default)
        if not value("title") or not value("abstract"):
            continue
        timestamp = note.get("pdate") or note.get("odate") or note.get("cdate") or note.get("tcdate")
        if not timestamp:
            continue
        published = datetime.fromtimestamp(timestamp / 1000, timezone.utc).date()
        if not start <= published <= end:
            continue
        url = "https://openreview.net/forum?id=" + quote(forum, safe="")
        venue = value("venue")
        venueid = str(value("venueid") or "")
        # Submission, withdrawn and rejected notes do not substantiate a conference venue.
        if "/submission" in venueid.lower() or any(
            word in clean(venue).casefold() for word in ("submitted", "withdrawn", "rejected", "desk reject")
        ):
            venue = None
        abstract = value("abstract")
        yield raw_record("OpenReview", url, url, value("title"), value("authors", []),
                         published, abstract, venue=venue, doi=value("doi"),
                         arxiv=arxiv_from(value("arxiv") or "", *resources(abstract)),
                         keywords=value("keywords", []), preprint=not bool(venue))


def fetch_openreview(query, start, end, limit):
    payload = json.loads(http_read(OPENREVIEW, params={
        "term": query, "source": "forum", "content": "abstract",
        "sort": "cdate:desc", "limit": min(100, limit * 6),
    }, interval=.8, headers={"User-Agent": None, "Accept": "application/json"}))
    return list(parse_openreview(payload, start, end))[:limit]


class PaperHTML(HTMLParser):
    """Read metadata, named bibliography fields and links in official proceedings."""

    def __init__(self, payload):
        super().__init__(convert_charrefs=True)
        self.meta = defaultdict(list)
        self.fields = defaultdict(list)
        self.links = []
        self.active = []
        self.index_title = ""
        self.feed(payload.decode("utf-8", errors="replace"))

    def handle_starttag(self, tag, attrs):
        values = dict(attrs)
        if tag == "meta":
            key = (values.get("name") or values.get("property") or "").casefold()
            if values.get("content"):
                self.meta[key].append(clean(values["content"]))
        for row in self.active:
            if row[0] == tag:
                row[2] += 1
        field = values.get("id", "").casefold()
        if tag == "p" and "title" in values.get("class", "").split():
            field = "index-title"
        if tag == "blockquote" and "abstract" in values.get("class", "").split():
            field = "abstract"
        if field in {"abstract", "papertitle", "authors", "header", "index-title"}:
            self.active.append([tag, field, 1, []])
        if tag == "a" and values.get("href"):
            self.active.append([tag, values["href"], 1, []])

    def handle_data(self, data):
        for row in self.active:
            row[3].append(data)

    def handle_endtag(self, tag):
        for row in list(self.active):
            if row[0] != tag:
                continue
            row[2] -= 1
            if not row[2]:
                self.active.remove(row)
                text = clean(" ".join(row[3]))
                if tag == "a":
                    if text.casefold() == "abs" and self.index_title:
                        text, self.index_title = self.index_title, ""
                    self.links.append((row[1], text))
                elif row[1] == "index-title":
                    self.index_title = text
                else:
                    self.fields[row[1]].append(text)

    def first(self, *keys):
        return next((value for key in keys for value in self.meta[key] if value), "")


def official_index(kind, year):
    if kind in {"CVPR", "ICCV", "WACV", "ECCV"}:
        return f"{CVF}/{kind}{year}?day=all"
    if kind == "NeurIPS":
        return f"{NEURIPS}/paper_files/paper/{year}"
    if kind.startswith("PMLR/") and kind.removeprefix("PMLR/").isdigit():
        return f"{PMLR}/v{kind.removeprefix('PMLR/')}/"
    raise ValueError("Unknown proceedings index")


def from_catalog(payload, url, name, year):
    doc = PaperHTML(payload)
    rows = {}
    host = urlsplit(url).hostname
    for href, title in doc.links:
        link = urljoin(url, href)
        split = urlsplit(link)
        if split.hostname != host or not https_url(link) or not PROCEEDINGS_DRIVING.search(title) or not METHOD.search(title):
            continue
        if host == "openaccess.thecvf.com" and not re.fullmatch(
            rf"/content/{name}{year}/html/[^/]+_paper\.html", split.path
        ):
            continue
        if host == "proceedings.neurips.cc" and not (
            f"/{year}/hash/" in split.path and "-Abstract" in split.path and
            any(track in split.path for track in ("-Conference", "-Datasets_and_Benchmarks_Track"))
        ):
            continue
        if host == "proceedings.mlr.press" and not re.fullmatch(r"/v\d+/[^/]+\.html", split.path):
            continue
        rows.setdefault(link, title)
    return sorted(rows.items())


def paper_record(url, title, venue, year):
    doc = PaperHTML(http_read(url, interval=.4))
    official_title = doc.first("citation_title", "dc.title") or next(iter(doc.fields["papertitle"]), "")
    if official_title and normalized(official_title) != normalized(title):
        return None
    authors = doc.meta["citation_author"] or doc.meta["dc.creator"]
    if not authors and (names := next(iter(doc.fields["authors"]), "")):
        authors = [clean(name) for name in names.split(",") if name.strip()]
    abstract = doc.first("citation_abstract", "dc.description")
    if not abstract:
        abstract = re.sub(r"^Abstract\s*:?", "", next(iter(doc.fields["abstract"]), ""), flags=re.I).strip()
    pid = arxiv_from(*(urljoin(url, href) for href, label in doc.links if label.casefold() == "arxiv"))
    doi = doc.first("citation_doi", "dc.identifier")
    source_name = "CVF" if urlsplit(url).hostname == "openaccess.thecvf.com" else "Proceedings"
    if venue.startswith("PMLR/"):
        published = doc.first("citation_publication_date", "citation_date", "dc.date")
        if not re.match(r"^\d{4}", published):
            return None
        year = published[:4]
        venue = doc.first("citation_conference_title", "citation_journal_title", "citation_book_title")
    hints = [urljoin(url, href) for href, label in doc.links
             if label.casefold().strip(" []") in {"code", "project", "github", "project page", "software"}]
    return raw_record(source_name, url, url, official_title or title, authors, year, abstract,
                      venue=venue, doi=doi, arxiv=pid, hints=hints, primary=bool(authors and abstract and (official_title or pid)))


def fetch_proceedings(venue, start, end, limit):
    # Proceedings often expose a conference year only. Check at most the adjacent
    # release during a year boundary; the DB records which papers were already found.
    if venue in {"ECCV", "ICCV"} and (end.year % 2 == (1 if venue == "ECCV" else 0)):
        years = [end.year - 1]
    else:
        years = list(range(end.year, max(start.year, end.year - 1) - 1, -1))
    if venue == "NeurIPS" and end.year - 1 not in years:
        years.append(end.year - 1)
    for year in years:
        url = official_index(venue, year)
        try:
            catalog = http_read(url, interval=.6)
        except HTTPError as exc:
            if exc.code != 404 or venue.startswith("PMLR/"):
                raise
            continue
        if venue == "NeurIPS":
            for href, _ in PaperHTML(catalog).links:
                if re.fullmatch(rf"/paper_files/paper/{year}/vol\d+-main-conference", href):
                    url = urljoin(url, href)
                    catalog = http_read(url, interval=.6)
                    break
        ranked = from_catalog(catalog, url, venue, year)
        # Round-robin by UTC day so repeated short runs can cover a full venue.
        if ranked:
            offset = (end.toordinal() * limit // 2) % len(ranked)
            ranked = ranked[offset:] + ranked[:offset]
        records = []
        for address, title in ranked[:limit]:
            try:
                if record := paper_record(address, title, venue, year):
                    records.append(record)
            except (OSError, ValueError):
                print(f"{venue}: one paper page request failed")
        return records
    raise ValueError(f"{venue}: no proceedings index available for this window")


def fetch_from(source, query, start, end, limit):
    if source in {"cvf", "proceedings"}:
        return fetch_proceedings(query, start, end, limit)
    return ADAPTERS[source](query, start, end, limit)


ADAPTERS = {
    "arxiv": fetch_arxiv,
    "crossref": fetch_crossref,
    "openalex": fetch_openalex,
    "semantic-scholar": fetch_semantic,
    "openreview": fetch_openreview,
    "cvf": fetch_proceedings,
    "proceedings": fetch_proceedings,
}

