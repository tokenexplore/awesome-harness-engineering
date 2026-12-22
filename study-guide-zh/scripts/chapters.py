"""Render the local reading order and the complete subject catalogue of a level."""
import html
import re
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SITE = ROOT / "site"


def esc(value):
    return html.escape(str(value), quote=True)


def local(path):
    return "../../" + path


def catalogue(key, source, records, titles):
    groups = defaultdict(list)
    old_anchors = dict((name.strip(), anchor) for anchor, name in re.findall(
        r'<a id="([^"]+)"></a>\s*### (.+)', source))
    for row in records:
        if row["module"] == key:
            groups[row["group"]].append(row)
    ordered = list(dict.fromkeys([name for name in old_anchors if name in groups] + list(groups)))
    fragments = {name: old_anchors.get(name, f"topic-{n}") for n, name in enumerate(ordered, 1)}
    links = "".join(f'<a href="#{esc(fragments[name])}">{esc(name)} <small>{len(groups[name])}</small></a>'
                    for name in ordered)
    chunks = [f'<header class="catalog-title"><h2>按问题查资料</h2>'
              f'<p>本关收录 {sum(map(len, groups.values()))} 个来源。按主题找到中文详读、论文摘要与项目简介。</p>'
              f'<nav class="topics" aria-label="本关主题">{links}</nav></header>']
    for name in ordered:
        chunks.append(f'<section class="topic" id="{esc(fragments[name])}"><h3>{esc(name)}</h3><ul>')
        for row in groups[name]:
            dest = local(row["reading"]) if row.get("reading") else f'../sources.html#source-{row["id"]}'
            title = row["title"] if row["state"] == "alias" else titles.get(Path(row.get("reading") or "").stem, row["title"])
            kind = row["kind"] + (" · 三次未取得" if row["state"] == "blocked" else "")
            chunks.append(f'<li><div><span class="resource-kind">{esc(kind)}</span>'
                          f'<a href="{esc(dest)}">{esc(title)}</a></div><p>{esc(row["summary"])}</p>'
                          f'<small><a href="../sources.html#source-{row["id"]}">来源记录</a></small></li>')
        chunks.append("</ul></section>")
    return "".join(chunks)


def reading_order(module, source, recommended, titles):
    # Start with the guided exercise, then follow the editor's topic order.
    # Titles also includes the local supplementary notes absent from the old index.
    slugs = [slug for slug, _, _ in recommended]
    slugs.extend(Path(path).stem for path in re.findall(r'\]\(([^():/]+\.md)\)', source))
    slugs.extend(titles)
    return [(titles[slug], f"{module}/{slug}.html") for slug in dict.fromkeys(slugs) if slug in titles]


def trail(record, sequence, label):
    slug = record["id"]
    key = record["module"]
    step = key[:2]
    ids = [Path(path).stem for title, path in sequence]
    parts = [f'<a href="index.html">第 {step} 关 · {esc(label)}</a>']
    if slug in ids:
        i = ids.index(slug)
        if i + 1 < len(sequence):
            title, path = sequence[i + 1]
            parts.append(f'<a href="../{esc(path)}">接着读 · {esc(title)} →</a>')
    parts.append(f'<a href="../index.html#challenge-{step}">进入本关挑战 →</a>')
    return '<nav class="reading-trail" aria-label="关卡阅读导航">' + "".join(parts) + "</nav>"
