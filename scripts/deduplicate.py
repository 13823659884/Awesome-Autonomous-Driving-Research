"""Exact identities block publication. Similar titles are review hints."""
import re
import unicodedata
from difflib import SequenceMatcher

VERSION = re.compile(r"v\d+$", re.IGNORECASE)
ARXIV_PREFIX = re.compile(r"^(?:https?://(?:www\.|export\.)?arxiv\.org/(?:abs|pdf)/|arxiv:\s*)", re.IGNORECASE)


def normalized(text):
    value = unicodedata.normalize("NFKD", text.casefold())
    return " ".join(re.findall(r"[^\W_]+", "".join(
        char for char in value if not unicodedata.combining(char))))


def arxiv_id(value):
    if not value:
        return ""
    value = ARXIV_PREFIX.sub("", value.strip()).split("?")[0].split("#")[0].removesuffix(".pdf")
    return VERSION.sub("", value).lower().strip("/")


def identities(record):
    keys = set()
    for value in (record.get("title"), *(record.get("title_aliases") or [])):
        if value and normalized(value):
            keys.add(("title", normalized(value)))
    doi = (record.get("doi") or "").casefold().strip()
    doi = re.sub(r"^(?:https?://(?:dx\.)?doi\.org/|doi:\s*)", "", doi)
    if doi:
        keys.add(("doi", doi))
        if doi.startswith("10.48550/arxiv."):
            keys.add(("arxiv_id", arxiv_id(doi.removeprefix("10.48550/arxiv."))))
    for identifier in (record.get("arxiv_id"), *(record.get("arxiv_aliases") or [])):
        if value := arxiv_id(identifier):
            keys.add(("arxiv_id", value))
    return keys


def matches(candidate, records, *, possible=True):
    keys = identities(candidate)
    title = normalized(candidate.get("title") or "")
    authors = candidate.get("authors") or []
    first_author = sorted(normalized(authors[0]).split()) if authors else []
    for record in records:
        shared = keys & identities(record)
        if shared:
            priority = {"doi": 0, "arxiv_id": 1, "title": 2}
            reason = min((kind for kind, _ in shared), key=priority.__getitem__)
            yield {"id": record["id"], "reason": reason, "exact": True}
            continue
        other_authors = record.get("authors") or []
        same_author = first_author and other_authors and first_author == sorted(normalized(other_authors[0]).split())
        other_title = normalized(record.get("title") or "")
        if possible and same_author and len(title) >= 24 and SequenceMatcher(None, title, other_title).ratio() >= .88:
            yield {"id": record["id"], "reason": "similar_title_and_first_author", "exact": False}

