"""Check the offline learning path, archive links, and coverage of the repository."""
from html.parser import HTMLParser
from html import escape
import json
from pathlib import Path
import re
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
SITE = ROOT / "site"


class Page(HTMLParser):
    def __init__(self, path):
        super().__init__()
        self.links = []
        self.ids = set()
        self.h1_count = 0
        self.feed(path.read_text(encoding="utf-8"))
        self.close()

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if attrs.get("id"):
            self.ids.add(attrs["id"])
        if tag == "h1":
            self.h1_count += 1
        if tag in ("a", "link", "script", "img"):
            url = attrs.get("href") or attrs.get("src")
            if url:
                self.links.append(url)


def main():
    pages = {path: Page(path) for path in ROOT.rglob("*.html")}
    errors = []
    for path, doc in pages.items():
        for href in doc.links:
            url = urlsplit(href)
            if url.scheme or url.netloc:
                continue
            dest = (path.parent / unquote(url.path)).resolve() if url.path else path
            if not dest.is_file():
                errors.append(f"{path.relative_to(ROOT)} links to missing file {href}")
            elif dest in pages and url.fragment and unquote(url.fragment) not in pages[dest].ids:
                errors.append(f"{path.relative_to(ROOT)} links to missing anchor {href}")

    resources = json.loads((ROOT / "scripts/editorial/resources.json").read_text())
    readings = json.loads((SITE / "search-index.json").read_text())
    readme = (ROOT.parent / "README.md").read_text()
    resources_section = readme.split("## Foundations", 1)[1].split("## Contributing", 1)[0]
    urls = set(re.findall(r"^- \[[^\n]+?\]\((https?://[^\s)]+)\)", resources_section, re.M))
    primary = {row["url"] for row in resources if not row.get("parent") and not row.get("section_link")}
    for url in sorted(primary ^ urls):
        errors.append(f"Primary catalogue and README disagree on {url}")
    all_urls = set()
    for line in resources_section.splitlines():
        if line.startswith("- ["):
            entry = re.sub(r"!\[[^\]]*\]\([^)]*\)", "", line)
            all_urls.update(url.rstrip(".,:;") for url in re.findall(r'https?://[^\s<>\])"]+', entry))
    for url in sorted(all_urls ^ {row["url"] for row in resources if not row.get("section_link")}):
        errors.append(f"Resource and related links disagree on {url}")
    # The introduction and section paragraphs also recommend external resource directories.
    prose = readme.split("</div>", 1)[1].split("## Contributing", 1)[0]
    prose_urls = {url for line in prose.splitlines() if not line.startswith("- [")
                  for url in re.findall(r"\[[^\]]+\]\((https?://[^\s)]+)\)", line)}
    for url in sorted((prose_urls - all_urls) ^ {row["url"] for row in resources if row.get("section_link")}):
        errors.append(f"Resource links in README paragraphs disagree on {url}")
    search_paths = {"site/" + row["page"] for row in readings}
    source_page = pages[SITE / "sources.html"]
    for row in resources:
        if f'source-{row["id"]}' not in source_page.ids:
            errors.append(f'Source {row["id"]} missing from the HTML catalogue')
        if row["state"] == "blocked" and len(row["access"]) < 3:
            errors.append(f'Source {row["id"]} lacks three recorded attempts')
        if row.get("reading") and row["reading"] not in search_paths:
            errors.append(f'Source {row["id"]} missing from the reading index')
        if row["state"] == "note":
            doc = pages.get(ROOT / row["reading"])
            if doc is None or row["url"] not in doc.links:
                errors.append(f'Source {row["id"]} lacks a reading page with a publisher link')
            elif not any((ROOT / row["reading"]).parent.joinpath(unquote(urlsplit(url).path)).resolve()
                         == ROOT / row["archive"] for url in doc.links):
                errors.append(f'Source {row["id"]} lacks a link from its note to its local source')
            archive = pages.get(ROOT / row["archive"])
            if archive is None or row["url"] not in archive.links:
                errors.append(f'Source {row["id"]} lacks a traceable local archive')

    for row in readings:
        path = SITE / row["page"]
        if path not in pages or pages[path].h1_count != 1:
            errors.append(f'{row["page"]} lacks a reading page with a single title')
        if "../" + row["page"] not in pages[path.parent / "index.html"].links:
            errors.append(f'{row["page"]} absent from the module reading order')
    for module in (ROOT / "scripts/editorial").glob("[0-9]*.json"):
        for note in json.loads(module.read_text()):
            if "chapters" not in note:
                continue
            path = SITE / note["module"] / (note["id"] + ".html")
            doc = pages.get(path)
            if doc is None:
                errors.append(f'Missing detailed note {note["id"]}')
                continue
            rendered = path.read_text()
            titles = [chapter["title"] for chapter in note["chapters"]]
            if note["review"].get("example"):
                titles.append(note["review"]["example"]["title"])
            for number, title in enumerate(titles, 1):
                anchor = f"section-{number}"
                if anchor not in doc.ids or "#" + anchor not in doc.links or escape(title) not in rendered:
                    errors.append(f'{note["id"]} missing chapter {title}')
    if errors:
        raise SystemExit("\n".join(errors))
    print(f"{len(pages)} HTML pages, {len(readings)} readings, {len(primary)} primary resources, "
          f"{len(resources)} source records. All checks passed.")


if __name__ == "__main__":
    main()
