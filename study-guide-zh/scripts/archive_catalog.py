"""Build the offline source catalogue and its reference reading pages (stdlib only)."""
from __future__ import annotations

import html
import json
import os
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
INPUT = ROOT / "scripts" / "editorial"
SITE = ROOT / "site"
REFERENCES = ROOT / "originals" / "references"


def load(name):
    return json.loads((INPUT / name).read_text(encoding="utf-8"))


def esc(value):
    return html.escape(str(value), quote=True)


def relative(path, page):
    return Path(os.path.relpath(ROOT / path, page.parent)).as_posix()


def anchor(text, href, extra=""):
    return f'<a href="{esc(href)}"{extra}>{esc(text)}</a>'


def local(text, path, page, extra=""):
    return anchor(text, relative(path, page), extra)


def layout(title, body, page, script=""):
    css = relative("site/assets/library.css", page)
    catalog_css = relative("site/assets/source-catalog.css", page)
    home = local("学习地图", "site/index.html", page)
    catalog = local("来源档案馆", "site/sources.html", page)
    page.parent.mkdir(parents=True, exist_ok=True)
    page.write_text(f'''<!doctype html>
<html lang="zh-CN"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)} · Harness 工程</title>
<link rel="stylesheet" href="{esc(css)}"><link rel="stylesheet" href="{esc(catalog_css)}"></head>
<body class="source-library">
<header class="bar"><div class="shell"><nav class="nav-links" aria-label="学习导航">{home}{catalog}</nav></div></header>
<main class="shell" id="top">{body}</main>
<footer class="shell site-foot"><a href="#top">返回页首 ↑</a></footer>{script}</body></html>
''', encoding="utf-8")


def downloads(row, destination):
    links = []
    if row.get("download"):
        label = "PDF 原件" if row["download"].endswith(".pdf") else "网页快照 · .gz"
        links.append(local(label, row["download"], destination, " download"))
    if row.get("initialDownload"):
        links.append(local("初始网页响应 · .gz", row["initialDownload"], destination, " download"))
    return links


def access_details(row):
    attempts = ", ".join(f'{i}. {x["result"]}' for i, x in enumerate(row["access"], 1))
    resolved = row.get("resolved")
    lines = f'<p>采集日期 {esc(row["date"])}　·　{esc(attempts)}</p>'
    if resolved:
        lines += f'<p>{anchor("采集时到达的发布页", resolved)}</p>'
    return f'<details class="source-log"><summary>访问记录</summary>{lines}</details>'


def links_for(row, destination, include_archive):
    urls = []
    if row.get("reading"):
        urls.append(local("中文详读", row["reading"], destination))
    if include_archive and row.get("archive"):
        path, sep, fragment = row["archive"].partition("#")
        href = relative(path, destination) + (sep + fragment if sep else "")
        urls.append(anchor("本地原文" if row["state"] == "note" else "本地来源", href))
    urls.append(anchor("发布者原址", row["url"]))
    urls.extend(downloads(row, destination))
    if row.get("successor"):
        successor = row["successor"]
        urls += [anchor("后继版本", successor["url"]), local("后继版本快照 · .gz", successor["download"], destination, " download")]
    return '<div class="source-links">' + "".join(urls) + "</div>"


def type_key(row):
    if row["state"] in ("note", "alias"):
        return "reading"
    if row["state"] == "blocked":
        return "unavailable"
    return {"论文摘要":"paper", "项目简介":"project"}.get(row["kind"], "reference")


def render_row(row, dest):
    category = type_key(row)
    note = row.get("edition") or row.get("scope", "")
    label = row["kind"] + (" · 段落推荐" if row.get("section_link") else " · 关联来源" if row.get("parent") else "")
    return f'''<article class="source-row" id="source-{row["id"]}" data-kind="{category}">
<div class="source-caption">{esc(row["group"])}　／　{esc(label)}</div>
<h3>{esc(row["title"])}</h3><p>{esc(row["summary"])}</p>
{('<p class="edition">' + esc(note) + '</p>') if note else ""}
{links_for(row, dest, True)}{access_details(row)}</article>'''


def write_reference_pages(rows, modules):
    for module in modules:
        key = module["key"]
        page = REFERENCES / (key + ".html")
        selected = [r for r in rows if r["module"] == key and r.get("archive", "").startswith("originals/references/")]
        if not selected:
            continue
        body = [f'<header class="hero"><p class="breadcrumb">来源原文 · 关卡 {esc(key[:2])}</p><h1>{esc(module["title"])}</h1>'
                '<p>论文保留发布者摘要，项目保留说明页或 README 开头的节选。每项可回到中文索引，也可下载采集时的网页快照。</p></header>']
        for row in selected:
            quote = row.get("excerpt", "")
            paras = "".join(f'<p>{esc(line)}</p>' for line in quote.splitlines() if line.strip())
            contents = f'<blockquote class="source-quote" dir="auto">{paras}</blockquote>' if paras else "<p>可下载发布页快照查看原件。</p>"
            back = anchor("回到该条索引", relative("site/sources.html", page) + f'#source-{row["id"]}')
            body.append(f'''<article class="source-row" id="source-{row["id"]}">
<div class="source-caption">{esc(row["kind"])}　／　采集于 {esc(row["date"])}</div>
<h2>{esc(row["title"])}</h2><p>{esc(row["summary"])}</p>{contents}
{links_for(row,page,False)}{back}</article>''')
        layout(module["title"] + " · 来源原文", "\n".join(body), page)


def build_catalog():
    rows, modules = load("resources.json"), load("modules.json")
    write_reference_pages(rows, modules)
    dest = SITE / "sources.html"
    counts = Counter(r["state"] for r in rows)
    related = sum(bool(r.get("parent")) for r in rows)
    directories = sum(bool(r.get("section_link")) for r in rows)
    primaries = len(rows) - related - directories
    raw_count = len({r["download"] for r in rows if r.get("download")})
    missing = [r for r in rows if r["state"] == "blocked"]
    limited = [r for r in rows if r["state"] == "note" and r["kind"] in {"防守概述", "评估概述"}]
    migrated = [r for r in rows if r["kind"] == "原页已迁移"]
    def source_links(items):
        return "、".join(anchor(r["title"], f'#source-{r["id"]}') for r in items)
    types = {"reading":"文章与读本", "paper":"论文摘要", "project":"项目简介", "reference":"其他资料", "unavailable":"三次访问失败"}
    options = lambda items: "".join(f'<option value="{esc(k)}">{esc(v)}</option>' for k,v in items)
    body = [f'''<header class="hero"><p class="breadcrumb">Harness 工程 · 资料检索</p><h1>来源档案馆</h1>
<p class="intro">{primaries} 个主条目、{related} 个条目内关联来源，另有 {directories} 个正文推荐的技能目录。按关卡查找文章、论文与项目，核对本地原件及版本。</p></header>
<section class="source-filters" aria-label="筛选来源"><label>搜索来源<input id="filter-text" type="search" placeholder="标题、关键词或发布者域名"></label>
<label>学习关卡<select id="filter-module"><option value="">全部关卡</option>{options((m["key"], m["key"][:2] + " " + m["title"]) for m in modules)}</select></label>
<label>资料类型<select id="filter-kind"><option value="">全部类型</option>{options(types.items())}</select></label>
<label class="source-check"><input id="filter-downloads" type="checkbox"> 有原件下载</label>
<p id="filter-count" role="status">共 {len(rows)} 个来源</p></section>
<details class="source-log source-intro" id="coverage"><summary>收录核对与原文可用范围</summary>
<p>按英文清单逐项核对，共 {counts["note"]} 个文章来源可以从本页打开中文详读，另有 {counts["alias"]} 个同源入口。
{counts["reference"]} 项按论文、仓库、规范或其他参考资料索引。下载链接对应 {raw_count} 份不同的主要原件，网页以 gzip 压缩，PDF 保留原格式。</p>
<p>以下 {len(missing)} 项多次访问仍未取得正文，保留原址与访问记录。{source_links(missing)}</p>
<p>以下 {len(limited)} 篇的本地来源为评估或防守节选。{source_links(limited)}</p>
<p>原文章地址已变为产品页。{source_links(migrated)}</p></details>''']
    for m in modules:
        group = [r for r in rows if r["module"] == m["key"]]
        if not group:
            continue
        group.sort(key=lambda r:(r["id"] if not r.get("parent") else r["parent"], bool(r.get("parent")),r["id"]))
        body.append(f'<section class="source-module" data-module="{esc(m["key"])}"><h2>{esc(m["key"][:2])}　{esc(m["title"])}</h2>')
        body.extend(render_row(r, dest) for r in group)
        body.append("</section>")
    script = '<script defer src="assets/source-catalog.js"></script>'
    layout("来源档案馆", "\n".join(body), dest, script)


if __name__ == "__main__":
    build_catalog()
