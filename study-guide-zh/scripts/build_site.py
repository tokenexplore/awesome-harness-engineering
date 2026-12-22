#!/usr/bin/env python3
# /// script
# dependencies = ["markdown-it-py>=3,<5", "beautifulsoup4>=4.12,<5"]
# ///
"""Build the offline HTML library from the article dossiers and the source archive."""
from __future__ import annotations

import html
import json
import os
import re
from pathlib import Path
from urllib.parse import urlsplit

from bs4 import BeautifulSoup
from markdown_it import MarkdownIt

from reading_notes import NOTE_FILES, SUPPLEMENTS, NOTES, note_page, picture_manifest

ROOT = Path(__file__).resolve().parents[1]
SITE = ROOT / "site"
ARCHIVES = ROOT / "originals"
EDITORIAL = ROOT / "scripts" / "editorial"
RENDER = MarkdownIt("commonmark", {"html": True}).enable("table")
TITLE = re.compile(r"^# (.+)$", re.M)
H2 = re.compile(r"<(h[23])([^>]*)>(.*?)</\1>", re.S)


def esc(value: str) -> str:
    return html.escape(value, quote=True)


def rel(destination: Path, page: Path) -> str:
    return Path(os.path.relpath(destination, page.parent)).as_posix()


def link(label: str, destination: str, css: str = "") -> str:
    style = f' class="{esc(css)}"' if css else ""
    return f'<a href="{esc(destination)}"{style}>{esc(label)}</a>'


def save(page: Path, content: str) -> None:
    page.parent.mkdir(parents=True, exist_ok=True)
    page.write_text(content, encoding="utf-8")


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


def toc(body: str, label: str) -> tuple[str, str]:
    contents = []
    def anchor(match):
        level, attributes, heading = match.groups()
        existing = re.search(r'id="([^"]+)"', attributes)
        slug = existing[1] if existing else f"section-{len(contents) + 1}"
        contents.append(f'<li>{link(text_of(heading), "#" + slug)}</li>')
        new_attributes = attributes if existing else attributes + f' id="{slug}"'
        return f'<{level}{new_attributes}>{heading}</{level}>'
    view = H2.sub(anchor, body)
    if not contents:
        return view, ""
    menu = (f'<details class="toc" open><summary>{esc(label)}</summary>'
            f'<nav aria-label="{esc(label)}"><ul>{"".join(contents)}</ul></nav></details>')
    return view, menu


def markdown(text: str) -> str:
    view = RENDER.render(text)
    return view.replace("<table>", '<div class="table-wrap"><table>').replace("</table>", "</table></div>")


def rewrite_links(content: str, from_note: Path, destination: Path, routes: dict[Path, Path]) -> str:
    doc = BeautifulSoup(content, "html.parser")
    for element in doc.select("a[href]"):
        href = urlsplit(element["href"])
        if href.scheme or href.netloc or not href.path:
            continue
        disk = (from_note.parent / href.path).resolve()
        target = routes.get(disk, disk)
        if target.is_file() or disk in routes:
            suffix = "#" + href.fragment if href.fragment else ""
            element["href"] = rel(target, destination) + suffix
    return str(doc)


def figure(details: dict, page_path: Path) -> str:
    src = details["url"]
    if details.get("file"):
        src = rel(ARCHIVES / "media" / details["file"], page_path)
    label = details["alt"]
    return (f'<figure><img loading="lazy" src="{esc(src)}" alt="{esc(label)}">'
            f'<figcaption><span>{esc(label)}</span>{link("查看发布者原图", details["url"])}</figcaption></figure>')


def article_body(record: dict, destination: Path) -> str:
    supplement = record.get("body_html")
    if supplement:
        body = supplement
        soup = BeautifulSoup(body, "html.parser")
        figures_by_url = {item["url"]: item for item in record["figures"]}
        for image in soup.select("img[src]"):
            picture = figures_by_url.get(image["src"])
            if picture and picture.get("file"):
                image["src"] = rel(ARCHIVES / "media" / picture["file"], destination)
            drawing = image.find_parent("figure")
            if picture and drawing and not drawing.select_one("figcaption a"):
                caption = drawing.find("figcaption")
                if caption is None:
                    caption = soup.new_tag("figcaption")
                    drawing.append(caption)
                origin = soup.new_tag("a", href=picture["url"])
                origin.string = "查看发布者原图"
                caption.append(origin)
        return str(soup)
    thesis, findings = record["opening"]
    parts = [f'<div class="lead"><h2>核心观点</h2><p>{esc(thesis)}</p></div>']
    assert record["sections"], record["id"]
    for section in record["sections"]:
        parts.append(f'<section class="section"><h2>{esc(section["title"])}</h2>{markdown(section["body"])}</section>')
    lesson = record.get("lesson")
    if lesson:
        for sec in lesson.get("sections", []):
            parts.append(f'<section class="section"><h2>{esc(sec["title"])}</h2>{markdown(sec["body"])}</section>')
        parts.append(f'<section class="case-study"><p class="kind">案例推演与应用</p>'
                     f'<h2>{esc(lesson["title"])}</h2>{markdown(lesson["case"])}{markdown(lesson["tech"])}</section>')
    if record.get("evidence"):
        entries = "".join(f'<tr><th scope="row">{esc(term)}</th><td>{esc(description)}</td></tr>'
                          for term, description in record["evidence"])
        parts.append('<section><h2>原文中的关键细节</h2><div class="table-wrap"><table>'
                     '<thead><tr><th>概念或观察</th><th>如何理解与使用</th></tr></thead>'
                     f'<tbody>{entries}</tbody></table></div></section>')
    if record["figures"]:
        parts.append('<section><h2>原文图表</h2>')
        parts.extend(figure(value, destination) for value in record["figures"])
        parts.append("</section>")
    if record.get("report_page"):
        parts.append('<section><h2>原文图表</h2><p>'
                     + link("打开本地 PDF 趋势导览", rel(ARCHIVES/record["id"]/"download.pdf",destination) + "#page=4")
                     + "</p></section>")
    parts.append(f'<section class="section"><h2>结论与取舍</h2><p>{esc(findings)}</p></section>')
    parts.append(f'<section class="exercise"><h2>动手练习</h2>{markdown(record["exercise"])}</section>')
    if lesson:
        parts.append(f'<section class="review"><h2>读后自测</h2><p>{esc(lesson["question"])}</p>'
                     f'<details><summary>展开参考判断</summary>{markdown(lesson["answer"])}</details></section>')
    return "\n".join(parts)


def make_article(record: dict, location: Path, archive: Path, module_title: str, pictures) -> tuple[str, dict]:
    title = record["zh_title"]
    view, outline = toc(article_body(record, location), "本篇目录")
    original = link("阅读本地原文", rel(archive, location), "btn") + link("打开发布者原文", record["source_url"])
    if record.get("read_url") != record["source_url"]:
        original += link("当前发布页", record["read_url"])
    source_title = record["indexed_title"] if record["title"] == "GitHub Learn" else record["title"]
    body = hero(title, module_title, source_title=source_title, meta=metadata(record), references=original)
    if record.get("edition_note"):
        body += f'<p class="status">版本说明　{esc(record["edition_note"])}</p>'
    body += f'<div class="reading-grid">{outline}<article class="prose">{view}</article></div>'
    nav = (("本模块", "index.html"), ("速记卡片", "../../cards.html"))
    if record["id"] in NOTE_FILES:
        rendered = note_page(NOTE_FILES[record["id"]], record["module"], module_title,
                             source_url=record["source_url"], archive_url=rel(archive, location),
                             figures=record["figures"], pictures=pictures, edition=record.get("edition_note"))
        view = BeautifulSoup(rendered, "html.parser").body.get_text(" ", strip=True)
    else:
        rendered = page(title, location, body, nav)
    source_view = archive.read_text(encoding="utf-8")
    archive_soup = BeautifulSoup(source_view, "html.parser")
    source_body = archive_soup.select_one(".source-body")
    searchable = " ".join((title, source_title, module_title, text_of(view), source_body.get_text(" ", strip=True))).lower()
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
    routes = {(ROOT/"README.md").resolve(): SITE/"index.html", (ROOT/"source-status.md").resolve(): SITE/"sources.html"}
    for module in modules:
        title = module["key"]
        routes[(ROOT/title/"README.md").resolve()] = SITE/title/"index.html"
    for name,record in dossiers.items():
        routes[(ROOT/record["note"]).resolve()] = SITE/record["module"]/(name+".html")

    pictures = picture_manifest()
    workbook = {}
    for path in sorted(EDITORIAL.glob("workbook*.json")):
        workbook.update(json.loads(path.read_text()))
    evidence_file = EDITORIAL / "evidence.json"
    evidence = json.loads(evidence_file.read_text()) if evidence_file.is_file() else {}
    all_results = []
    archive_records = []
    for name, record in dossiers.items():
        original = ARCHIVES / name / "source.html"
        info = json.loads((original.parent/"metadata.json").read_text())
        assert info["source_url"] == record["source_url"], name
        record = {**info, **record}
        read_note = ROOT / record["note"]
        target = routes[read_note.resolve()]
        label = next(m["title"] for m in modules if m["key"] == record["module"])
        if name in workbook:
            record.update(lesson=workbook[name], edited="2026-12-22", evidence=evidence.get(name, []))
        doc, item = make_article(record, target, original, label, pictures)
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
        archive_link = "../sources.html#source-" + source_id if source_id else ""
        module_title = next(m["title"] for m in modules if m["key"] == key)
        if not source_id:
            save(ARCHIVES / slug / "observation.html", (NOTES / f"{slug}.html").read_text())
        doc = note_page(slug, key, module_title, source_url=publisher, archive_url=archive_link,
                        figures=[], pictures=pictures)
        save(location, doc)
        archived = "../originals/" + slug + "/observation.html" if not source_id else "sources.html#source-" + source_id
        all_results.append(dict(id=slug, title=title, originalTitle=title, module=module_title,
                                archive=archived, page=location.relative_to(SITE).as_posix(),
                                text=BeautifulSoup(doc, "html.parser").body.get_text(" ", strip=True).lower()))

    lesson_cards = []
    for number, module in enumerate(modules, 1):
        key, title = module["key"], module["title"]
        source = ROOT/key/"README.md"
        text = source.read_text().split("\n", 1)[1]
        target = SITE/key/"index.html"
        view = rewrite_links(markdown(text), source, target, routes)
        extra = [(slug, entry) for slug, entry in SUPPLEMENTS.items() if entry[0] == key]
        if extra:
            view += "<h2>配套详读</h2><ul>" + "".join(
                f'<li>{link(entry[1],slug+".html")}</li>' for slug, entry in extra) + "</ul>"
        toc_view, menu = toc(view, "模块目录")
        body = hero(title, f"模块 {number:02}", intro=module["objective"])
        body += f'<div class="reading-grid">{menu}<article class="prose catalog">{toc_view}</article></div>'
        save(target, page(title, target, body, (("速记卡片", "../../cards.html"), ("来源状态", "../sources.html"))))
        lesson_cards.append(f'<article class="stage"><span class="stage-no">模块 {number:02}</span>'
                           f'<h3>{link(title,key+"/index.html")}</h3><p>{esc(module["objective"])}</p>'
                           f'<label class="done"><input type="checkbox" data-checkpoint="{key}"> 已完成练习</label></article>')
    original_index = ROOT/"README.md"
    body = hero("Harness Engineering 中文学习路线", "从基础循环到生产与研究",
                intro="先学模块 01–06。用一次坏链检查任务贯穿练习，从工具调用做起，逐步加入权限、验收、追踪和恢复。",
                references=link("打开 13 张速记卡片", "../cards.html", "btn") + link("查看来源状态","sources.html"))
    body += '''<section class="search" aria-labelledby="search-title">
<h2 id="search-title">搜索详读与原文</h2>
<input id="library-query" type="search" aria-label="搜索关键词" placeholder="例如 上下文压缩、pass@k、worktree">
<p id="library-result-count" role="status">可搜索中文详读、英文标题和本地归档原文。</p>
<ul class="results" id="library-results"></ul>
</section>'''
    body += '<section><h2>学习关卡</h2>'
    for label, positions in (
        ("01–06 搭建能行动、能验证的代理", slice(0, 6)),
        ("07–10 排查问题、恢复工作并进入生产", slice(6, 10)),
        ("11 追踪研究并迭代 Harness", slice(10, 11)),
    ):
        body += f'<h3>{label}</h3><div class="stage-grid">{"".join(lesson_cards[positions])}</div>'
    body += "</section>"
    start_index = original_index.read_text()
    for start,stop in (("## 发展脉络","## 阅读范围"),):
        detail = start_index.split(start,1)[1].split(stop,1)[0]
        body += '<article class="prose timeline">' + rewrite_links(markdown(start+detail), original_index, SITE/"index.html", routes) + "</article>"
    assets = SITE/"index.html"
    save(assets, page("Harness Engineering 中文学习路线", assets, body, (("速记卡片", "../cards.html"),("来源状态", "sources.html")), search=True))
    save(SITE/"search-index.js", "window.harnessLibrary = " + json.dumps(all_results,ensure_ascii=False,separators=(",",":")) + ";\n")
    save(SITE/"search-index.json", json.dumps([{k:v for k,v in item.items() if k!="text"} for item in all_results],ensure_ascii=False,indent=2)+"\n")
    save(SITE/"source-status.json", json.dumps({**policy, "archives": archive_records},ensure_ascii=False,indent=2)+"\n")
    status_source = ROOT/"source-status.md"
    location = SITE/"sources.html"
    status_text = status_source.read_text().split("\n",1)[1]
    status = hero("来源与访问状态", "本地原文归档", intro=policy["summary"])
    status += '<article class="prose">' + rewrite_links(markdown(status_text),status_source,location,routes) + "</article>"
    excerpts = [item for item in archive_records if item["variant"] == "公开概述与防护段落"]
    if excerpts:
        status += '<section class="prose"><h2>保留概述与防护段落的报道</h2><ul>'
        for item in excerpts:
            status += f'<li>{link(item["title"],item["archive"])} · {link("中文详读",item["page"])}</li>'
        status += "</ul></section>"
    save(location,page("来源与访问状态",location,status))
    print(f"{len(dossiers)} Chinese reading pages, {len(modules)} modules, {len(all_results)} searchable records.")


if __name__ == "__main__":
    main()
