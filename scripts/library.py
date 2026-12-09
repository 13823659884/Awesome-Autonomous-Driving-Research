"""Shared record validation and JSON persistence."""
from datetime import date
import json
import os
from pathlib import Path
import re
import tempfile
from contextlib import contextmanager
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"
PAPERS = DATA / "papers.json"
CATEGORIES = DATA / "categories.json"
SLUG = re.compile(r"[a-z0-9][a-z0-9-]*")
ARXIV_ID = re.compile(r"(?:\d{4}\.\d{4,5}|[a-zA-Z.-]+/\d{7})")
DOI = re.compile(r"10\.\d{4,9}/\S+", re.IGNORECASE)


def read_json(path):
    return json.loads(Path(path).read_text(encoding="utf-8-sig"))


def json_text(value):
    return json.dumps(value, ensure_ascii=False, indent=2) + "\n"


def write_json(path, value):
    write_text(path, json_text(value))


def write_text(path, value):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.NamedTemporaryFile(mode="w", encoding="utf-8", newline="\n",
                                     dir=path.parent, delete=False) as handle:
        temporary = Path(handle.name)
        try:
            handle.write(value)
        except BaseException:
            handle.close()
            temporary.unlink(missing_ok=True)
            raise
    try:
        os.replace(temporary, path)
    finally:
        temporary.unlink(missing_ok=True)


@contextmanager
def catalog_lock():
    lock = PAPERS.with_suffix(".json.lock")
    try:
        fd = os.open(lock, os.O_CREAT | os.O_EXCL | os.O_WRONLY)
    except FileExistsError as error:
        raise ValueError(f"Another catalog update holds {lock.name}") from error
    os.close(fd)
    try:
        yield
    finally:
        lock.unlink(missing_ok=True)


def save_files(changes):
    """Validate before writing, preserve original bytes if a file write fails."""
    backups = {}
    try:
        for path, new_value in changes.items():
            previous = path.read_text(encoding="utf-8")
            if new_value != previous:
                write_text(path, new_value)
                backups[path] = previous
    except BaseException:
        for path, previous in reversed(backups.items()):
            write_text(path, previous)
        raise


def https_url(value):
    if not isinstance(value, str) or not value or any(ch.isspace() or ord(ch) < 32 for ch in value) or "\\" in value:
        return False
    try:
        parts = urlsplit(value)
        return parts.scheme == "https" and bool(parts.hostname) and not (parts.username or parts.password)
    except ValueError:
        return False


def list_of_text(value):
    return isinstance(value, list) and bool(value) and all(
        isinstance(item, str) and item.strip() for item in value)


def valid_date(value):
    try:
        return date.fromisoformat(value).isoformat() == value
    except (TypeError, ValueError):
        return False


def taxonomy():
    items = read_json(CATEGORIES)
    ids = set()
    for item in items:
        if not SLUG.fullmatch(item["id"]) or item["id"] in ids:
            raise ValueError(f"Invalid or repeated category: {item['id']}")
        ids.add(item["id"])
    return items


def validate_paper(paper, active_categories):
    problems = []
    for field in ("id", "title", "category", "summary_zh"):
        if not isinstance(paper.get(field), str) or not paper[field].strip():
            problems.append(f"{field}: required text")
    if not SLUG.fullmatch(str(paper.get("id", ""))):
        problems.append("id: use a lowercase URL slug")
    if paper.get("category") not in active_categories:
        problems.append("category: choose an active category")
    for field in ("authors", "tags"):
        if not list_of_text(paper.get(field)):
            problems.append(f"{field}: provide a non-empty list of strings")
    if type(paper.get("year")) is not int or not 1900 <= paper["year"] <= date.today().year + 1:
        problems.append("year: provide a valid publication or preprint year")
    if paper.get("venue") is not None and not isinstance(paper["venue"], str):
        problems.append("venue: use a string or null")
    for field in ("added_at", "verified_at"):
        if not valid_date(paper.get(field)):
            problems.append(f"{field}: use YYYY-MM-DD")
    if paper.get("doi") and not DOI.fullmatch(str(paper["doi"])):
        problems.append("doi: use a bare DOI")
    if paper.get("arxiv_id") and not ARXIV_ID.fullmatch(str(paper["arxiv_id"])):
        problems.append("arxiv_id: use a versionless arXiv identifier")
    if paper.get("arxiv_aliases") and (not list_of_text(paper["arxiv_aliases"]) or any(
        not ARXIV_ID.fullmatch(value) for value in paper["arxiv_aliases"]
    )):
        problems.append("arxiv_aliases: use versionless arXiv identifiers")
    links = paper.get("links", {})
    if not isinstance(links, dict) or not https_url(links.get("paper")) or any(
        links.get(key) is not None and not https_url(links[key]) for key in ("code", "project", "dataset")
    ):
        problems.append("links: use valid HTTPS URLs and provide the source paper")
    elif links.get("code"):
        repo = urlsplit(links["code"])
        if repo.hostname != "github.com" or len(repo.path.strip("/").split("/")) < 2:
            problems.append("links.code: use an official GitHub repository URL")
    sources = paper.get("sources")
    if not isinstance(sources, list) or not sources or any(
        not isinstance(source, dict) or not isinstance(source.get("label"), str)
        or not source["label"].strip() or not https_url(source.get("url")) for source in sources
    ):
        problems.append("sources: provide labeled HTTPS evidence for the record")
    elif isinstance(links, dict):
        urls = {source["url"] for source in sources}
        if any(links.get(key) and links[key] not in urls for key in ("paper", "code", "project", "dataset")):
            problems.append("sources: include every displayed resource URL")
    for field in ("verification_notes", "title_aliases"):
        if paper.get(field) and not list_of_text(paper[field]):
            problems.append(f"{field}: use a list of strings")
    return problems


def validate_library(papers, categories):
    from deduplicate import matches
    if not isinstance(papers, list):
        raise ValueError("papers.json must contain an array")
    active = {item["id"] for item in categories if item["status"] == "active"}
    previous = []
    ids = set()
    errors = []
    for paper in papers:
        if not isinstance(paper, dict):
            errors.append("Each paper must be a JSON object")
            continue
        pid = paper.get("id", "<missing id>")
        problems = validate_paper(paper, active)
        if problems:
            errors.extend(f"{pid}: {problem}" for problem in problems)
            continue
        if pid in ids:
            errors.append(f"{pid}: repeated record ID")
        for match in matches(paper, previous, possible=False):
            errors.append(f"{pid}: duplicate of {match['id']} ({match['reason']})")
        ids.add(pid)
        previous.append(paper)
    if errors:
        raise ValueError("\n".join(errors))

