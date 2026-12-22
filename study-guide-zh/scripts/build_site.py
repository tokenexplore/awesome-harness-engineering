#!/usr/bin/env python3
# /// script
# dependencies = ["markdown-it-py>=3,<5", "beautifulsoup4>=4.12,<5"]
# ///
"""Build the offline HTML library from the article dossiers and the source archive."""
from __future__ import annotations

import html
import json
import os
import tempfile
from pathlib import Path
from urllib.parse import urlsplit

from bs4 import BeautifulSoup
from markdown_it import MarkdownIt

import chapters
import quest
from archive_catalog import build_catalog
from reading_notes import NOTE_FILES, SUPPLEMENTS, NOTES, note_page, picture_manifest

ROOT = Path(__file__).resolve().parents[1]
SITE = ROOT / "site"
ARCHIVES = ROOT / "originals"
EDITORIAL = ROOT / "scripts" / "editorial"
RENDER = MarkdownIt("commonmark", {"html": True}).enable("table")


def esc(value: str) -> str:
    return html.escape(value, quote=True)


def rel(destination: Path, page: Path) -> str:
    return Path(os.path.relpath(destination, page.parent)).as_posix()


def link(label: str, destination: str, css: str = "") -> str:
    style = f' class="{esc(css)}"' if css else ""
    return f'<a href="{esc(destination)}"{style}>{esc(label)}</a>'


def save(page: Path, content: str) -> None:
    page.parent.mkdir(parents=True, exist_ok=True)
    if page.is_file() and page.read_text(encoding="utf-8") == content:
        return
    # A stopped build should leave either the previous page or a complete new page.
    with tempfile.NamedTemporaryFile(mode="w", encoding="utf-8", dir=page.parent,
                                     prefix="."+page.name, delete=False) as tmp:
        tmp.write(content)
    os.chmod(tmp.name, 0o644)
    os.replace(tmp.name, page)


def text_of(content: str) -> str:
    return BeautifulSoup(content, "html.parser").get_text(" ", strip=True)


def page(title: str, location: Path, body: str, links=(), search=False, extra_head="") -> str:
    nav = "".join(link(name, url) for name, url in links)
    css = rel(SITE / "assets/library.css", location)
    script = rel(SITE / "assets/navigation.js", location)
    home = rel(SITE / "index.html", location)
    local_index = '<script defer src="search-index.js"></script>' if search else ""
    return f'''<!doctype html>
<html lang="zh-CN">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width,initial-scale=1">
  <title>{esc(title)} · Harness Engineering</title>
  <link rel="stylesheet" href="{esc(css)}">
{local_index}{extra_head}
  <script defer src="{esc(script)}"></script>
</head>
<body>
<header class="bar"><div class="shell">
  <a class="brand" href="{esc(home)}"><span class="brand-mark" aria-hidden="true">H</span>Harness Engineering 学习路线</a>
  <nav class="nav-links" aria-label="学习导航">{nav}</nav>
</div></header>
<main class="shell" id="top">
{body}
</main>
<footer class="shell site-foot">{link("返回页首", "#top")}</footer>
</body>
</html>
'''


def hero(title: str, eyebrow: str, *, source_title="", meta="", references="", intro="") -> str:
    source = f'<p lang="en" class="original-title">{esc(source_title)}</p>' if source_title else ""
    lead = f'<p class="intro">{esc(intro)}</p>' if intro else ""
    refs = f'<div class="link-row">{references}</div>' if references else ""
    return (f'<header class="hero"><p class="breadcrumb">{esc(eyebrow)}</p>'
            f'<h1>{esc(title)}</h1>{source}{lead}{meta}{refs}</header>')


def metadata(record: dict) -> str:
    values = [("作者", record.get("author")), ("发布", record.get("published")),
              ("原文归档", record["archive_date"]), ("中文整理", record["edited"])]
    cells = "".join(f'<div><dt>{name}</dt><dd>{esc(value)}</dd></div>' for name, value in values if value)
    return f'<dl class="meta">{cells}</dl>'


def markdown(text: str) -> str:
    view = RENDER.render(text)
    return view.replace("<table>", '<div class="table-wrap"><table>').replace("</table>", "</table></div>")


def rewrite_links(content: str, from_note: Path, destination: Path) -> str:
    doc = BeautifulSoup(content, "html.parser")
    for element in doc.select("a[href]"):
        href = urlsplit(element["href"])
        if href.scheme or href.netloc or not href.path:
            continue
        target = (from_note.parent / href.path).resolve()
        suffix = ("?" + href.query if href.query else "") + ("#" + href.fragment if href.fragment else "")
        element["href"] = rel(target, destination) + suffix
    return str(doc)


def figure(details: dict, page_path: Path, archive: Path) -> str:
    src = details["url"]
    if details.get("file"):
        src = rel(ARCHIVES / "media" / details["file"], page_path)
    label = details["alt"]
    image = f'<img loading="lazy" src="{esc(src)}" alt="{esc(label)}">'
    references = link("查看发布者原图", details["url"])
    if "page" in details:
        image = f'<a href="{esc(src)}">{image}</a>'
        pdf_page = rel(archive / "download.pdf", page_path) + f'#page={details["page"]}'
        references = link("阅读本地 PDF 原页", pdf_page) + link("发布者原页", details["url"])
    return f'<figure>{image}<figcaption><span>{esc(label)}</span>{references}</figcaption></figure>'


def note_block(block: dict, record: dict, destination: Path, chapter_title: str) -> str:
    kind = block["kind"]
    if kind == "figures":
        return "".join(figure(item, destination, ARCHIVES / record["id"]) for item in record["figures"]
                       if "page" not in block or block["page"] == item.get("page"))
    if kind == "evidence":
        rows = "".join(f'<tr><th scope="row">{esc(term)}</th><td>{esc(detail)}</td></tr>'
                       for term, detail in block["rows"])
        return ('<div class="table-wrap"><table><thead><tr><th>原文细节</th><th>含义与适用条件</th></tr>'
                f'</thead><tbody>{rows}</tbody></table></div>')
    title = block.get("title")
    heading = f'<h3>{esc(title)}</h3>' if title and title != chapter_title else ""
    return f'<div class="passage">{heading}{markdown(block["body"])}</div>'


def article_body(record: dict, destination: Path) -> str:
    thesis, conclusion = record["opening"]
    sections = record["chapters"]
    worked = record["review"].get("example")
    if worked:
        sections = [*sections, {"title": worked["title"], "blocks": [{"kind": "text", "body": worked["body"]}]}]
    outline = "".join(f'<li>{link(section["title"], f"#section-{i}")}</li>'
                      for i, section in enumerate(sections, 1))
    parts = [f'<div class="note-lead"><p>{esc(thesis)}</p></div>',
             '<details class="note-contents" open><summary>本篇目录</summary>'
             f'<nav aria-label="本篇目录"><ol>{outline}</ol></nav></details>']
    for i, section in enumerate(sections, 1):
        blocks = "".join(note_block(block, record, destination, section["title"]) for block in section["blocks"])
        parts.append(f'<section class="note-part" aria-labelledby="section-{i}">'
                     f'<h2 id="section-{i}"><span aria-hidden="true">{i:02}</span>{esc(section["title"])}</h2>'
                     f'<div class="note-panel">{blocks}</div></section>')
    parts.append(f'<aside class="note-conclusion"><h2>结论与适用边界</h2><p>{esc(conclusion)}</p></aside>')
    if record.get("reference_rows"):
        reference = note_block({"kind": "evidence", "rows": record["reference_rows"]}, record, destination, "")
        parts.append(f'<details class="note-reference" open><summary>原文细节速查</summary>{reference}</details>')
    review = record["review"]
    parts.append('<section class="note-practice"><h2>练习与自测</h2>'
                 f'{markdown(record["exercise"])}<p><strong>{esc(review["question"])}</strong></p>'
                 f'<details><summary>参考判断</summary>{markdown(review["answer"])}</details></section>')
    return "\n".join(parts)


def make_article(record: dict, location: Path, archive: Path, module_title: str, pictures, trail: str) -> tuple[str, dict]:
    title = record["zh_title"]
    source_title = record["indexed_title"] if record["title"] == "GitHub Learn" else record["title"]
    if record["id"] in NOTE_FILES:
        rendered = note_page(NOTE_FILES[record["id"]], record["module"], module_title,
                             source_url=record["source_url"], archive_url=rel(archive, location),
                             source_title=source_title, download_url=rel(archive.parent / record["download"], location) if record.get("download") else "",
                             figures=record["figures"], pictures=pictures, edition=record.get("edition_note"), trail=trail)
        search_text = BeautifulSoup(rendered, "html.parser").body.get_text(" ", strip=True)
    else:
        view = article_body(record, location)
        original = link("阅读本地原文", rel(archive, location), "btn") + link("打开发布者原文", record["source_url"])
        if record.get("read_url") and record["read_url"] != record["source_url"]:
            original += link("当前发布页", record["read_url"])
        if record.get("download"):
            original += link("下载归档原件", rel(archive.parent / record["download"], location))
        body = hero(title, module_title, source_title=source_title, meta=metadata(record), references=original)
        if record.get("variant") in ("公开概述与防护段落", "评估方法与数据出处节选"):
            body += f'<p class="status">本地阅读范围 · {esc(record["variant"])}</p>'
        if record.get("edition_note"):
            body += f'<p class="status">版本说明　{esc(record["edition_note"])}</p>'
        body += f'<article class="prose editorial-note">{view}{trail}</article>'
        nav = (("本模块", "index.html"), ("速记卡片", "../../cards.html"))
        rendered = page(title, location, body, nav, extra_head='<link rel="stylesheet" href="../assets/notes.css">')
        search_text = text_of(view)
    source_view = archive.read_text(encoding="utf-8")
    archive_soup = BeautifulSoup(source_view, "html.parser")
    source_body = archive_soup.select_one(".source-body")
    searchable = " ".join((title, source_title, module_title, search_text, source_body.get_text(" ", strip=True))).lower()
    item = dict(id=record["id"], title=title, originalTitle=source_title, module=module_title,
                page=location.relative_to(SITE).as_posix(), archive="../"+archive.relative_to(ROOT).as_posix(), text=searchable)
    return rendered, item


def main() -> None:
    modules = json.loads((EDITORIAL / "modules.json").read_text())
    policy = json.loads((EDITORIAL / "status.json").read_text())
    dossiers = {}
    for row in modules:
        path = EDITORIAL / f'{row["key"]}.json'
        for dossier in json.loads(path.read_text()):
            assert dossier["id"] not in dossiers, dossier["id"]
            dossiers[dossier["id"]] = dossier
    pictures = picture_manifest()
    resources = json.loads((EDITORIAL / "resources.json").read_text())
    all_results = []
    archive_records = []
    titles = {row["id"]: row["zh_title"] for row in dossiers.values()}
    titles.update({slug: entry[1] for slug, entry in SUPPLEMENTS.items()})
    sequences = {}
    for module in modules:
        key = module["key"]
        slugs = [row["id"] for row in dossiers.values() if row["module"] == key]
        slugs += [slug for slug, entry in SUPPLEMENTS.items() if entry[0] == key]
        sequences[key] = chapters.reading_order(module, quest.QUESTS[key]["reads"],
                                               {slug: titles[slug] for slug in slugs})
    for name, record in dossiers.items():
        original = ARCHIVES / name / "source.html"
        info = json.loads((original.parent/"metadata.json").read_text())
        assert info["source_url"] == record["source_url"], name
        record = {**info, **record}
        target = SITE / record["module"] / (name + ".html")
        label = next(m["title"] for m in modules if m["key"] == record["module"])
        nav = chapters.trail(record, sequences[record["module"]], label)
        doc, item = make_article(record, target, original, label, pictures, nav)
        save(target, doc)
        all_results.append(item)
        archive_records.append({
            "id": name,
            "title": info["indexed_title"],
            "source_url": info["source_url"],
            "read_url": info["read_url"],
            "archive_date": info["archive_date"],
            "variant": info["variant"],
            "page": item["page"],
            "archive": item["archive"],
        })

    for slug, (key, title, publisher, source_id) in SUPPLEMENTS.items():
        location = SITE / key / f"{slug}.html"
        source = next((row for row in resources if str(row["id"]) == source_id), {})
        archive_link = rel(ROOT/source["archive"], location) if source.get("archive") else ""
        download_link = rel(ROOT/source["download"], location) if source.get("download") else ""
        module_title = next(m["title"] for m in modules if m["key"] == key)
        if not source_id:
            save(ARCHIVES / slug / "observation.html", (NOTES / f"{slug}.html").read_text())
        nav = chapters.trail({"id": slug, "module": key}, sequences[key], module_title)
        doc = note_page(slug, key, module_title, source_url=publisher, archive_url=archive_link,
                        source_title=source.get("title", title), download_url=download_link, figures=[], pictures=pictures, trail=nav)
        save(location, doc)
        archived = "../" + source["archive"] if source.get("archive") else "../originals/" + slug + "/observation.html"
        all_results.append(dict(id=slug, title=title, originalTitle=title, module=module_title,
                                archive=archived, page=location.relative_to(SITE).as_posix(),
                                text=BeautifulSoup(doc, "html.parser").body.get_text(" ", strip=True).lower()))

    for number, module in enumerate(modules, 1):
        key, title = module["key"], module["title"]
        location = SITE / key / "index.html"
        extra = [(slug, entry) for slug, entry in SUPPLEMENTS.items() if entry[0] == key]
        body = hero(title, f"第 {number:02} 关", intro=module["objective"])
        body += quest.module_intro(module)
        order = sequences[key]
        body += f'<details class="toc-order"><summary>本关完整精读顺序 · {len(order)} 篇</summary><ol>' + "".join(
            f'<li>{link(name, "../"+path)}</li>' for name, path in order) + "</ol></details>"
        if extra:
            body += "<section><h2>配套详读</h2><ul>" + "".join(
                f'<li>{link(entry[1], slug+".html")}</li>' for slug, entry in extra) + "</ul></section>"
        body += chapters.catalogue(module, resources, titles)
        nav = (("闯关地图", f"../index.html#level-{number:02}"),
               ("本关速记", "../../cards.html#"+key[3:]), ("来源目录", "../sources.html"))
        save(location, page(title, location, body, nav, extra_head=quest.head(prefix="../")))
    original_index = ROOT/"README.md"
    start_index = original_index.read_text()
    body = quest.home(modules)
    exercise = start_index.split("## 一条练习穿过整套路线", 1)[1].split("## 模块目录", 1)[0]
    body += '<details class="route-plan"><summary>学习规划与 11 关总目录</summary>'
    body += markdown(exercise)
    body += '<ol>' + "".join(f'<li>{link(m["title"], m["key"]+"/index.html")} · {esc(m["check"])}</li>'
                             for m in modules) + '</ol></details>'
    body += '''<section class="search" aria-labelledby="search-title">
<h2 id="search-title">搜索中文详读与原文</h2>
<input id="library-query" type="search" aria-label="搜索关键词" placeholder="试试：上下文压缩、pass@k、worktree">
<p id="library-result-count" role="status">可按中文内容、原文标题和归档正文搜索。论文与项目可查<a href="sources.html">完整来源目录</a>。</p>
<ul class="results" id="library-results"></ul></section>'''
    timeline = "## 发展脉络" + start_index.split("## 发展脉络",1)[1].split("## 阅读范围",1)[0]
    body += '<article class="prose timeline">' + rewrite_links(markdown(timeline), original_index, SITE/"index.html") + "</article>"
    assets = SITE/"index.html"
    save(assets, page("Harness Engineering 闯关地图", assets, body, (("搜索", "#search-title"),("速记卡片", "../cards.html"),("来源目录", "sources.html")), search=True, extra_head=quest.head()))
    save(SITE/"search-index.js", "window.harnessLibrary = " + json.dumps(all_results,ensure_ascii=False,separators=(",",":")) + ";\n")
    save(SITE/"search-index.json", json.dumps([{k:v for k,v in item.items() if k!="text"} for item in all_results],ensure_ascii=False,indent=2)+"\n")
    save(SITE/"source-status.json", json.dumps({**policy, "archives": archive_records},ensure_ascii=False,indent=2)+"\n")
    build_catalog()
    print(f"{len(dossiers)} Chinese reading pages, {len(modules)} modules, {len(all_results)} searchable records.")


if __name__ == "__main__":
    main()
