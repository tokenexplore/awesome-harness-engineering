#!/usr/bin/env python3
"""Build the local study site from article notes and verified original archives."""
from __future__ import annotations

import html
import json
import re
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ARCHIVES = ROOT / "originals"
OUT = ROOT / "site"
MODULES = re.compile(r"^\d{2}-")
SOURCE = re.compile(r"^- 原文 \[([^\]]+)\]\((https?://[^)]+)\)", re.M)


def esc(value: str) -> str:
    return html.escape(value, quote=True)


def page(title: str, body: str) -> str:
    return f'''<!doctype html><html lang="zh-CN"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="color-scheme" content="dark"><title>{esc(title)}</title><style>
:root{{--bg:#0f1115;--card:#171a21;--line:#2a2f3a;--text:#e6e8ec;--muted:#9aa3b2;--accent:#d97757;--blue:#8ab4f8}}*{{box-sizing:border-box}}body{{margin:0;background:var(--bg);color:var(--text);font:16px/1.7 -apple-system,BlinkMacSystemFont,"Segoe UI",sans-serif}}main{{max-width:1100px;margin:auto;padding:32px 22px 80px}}a{{color:var(--blue)}}header,article{{background:var(--card);border:1px solid var(--line);border-radius:14px;padding:24px;margin:18px 0}}h1{{line-height:1.2}}.muted{{color:var(--muted)}}.grid{{display:grid;grid-template-columns:repeat(auto-fit,minmax(270px,1fr));gap:12px}}.item{{border:1px solid var(--line);border-radius:10px;padding:16px}}input{{width:100%;padding:13px;border-radius:8px;border:1px solid var(--line);background:#111;color:var(--text)}}pre{{overflow:auto;padding:16px;background:#101217;border-radius:8px}}img{{max-width:100%;height:auto}}@media(max-width:600px){{main{{padding:16px 12px 48px}}header,article{{padding:16px}}}}
</style></head><body><main>{body}</main></body></html>'''


def main() -> None:
    OUT.mkdir(exist_ok=True)
    records = []
    for module in sorted(p for p in ROOT.iterdir() if p.is_dir() and MODULES.match(p.name)):
        for note in sorted(module.glob("*.md")):
            text = note.read_text(encoding="utf-8")
            match = SOURCE.search(text)
            if not match:
                continue
            title, url = match.groups()
            archive = ARCHIVES / note.stem
            metadata_path, original = archive / "metadata.json", archive / "source.html"
            meta = json.loads(metadata_path.read_text(encoding="utf-8")) if metadata_path.exists() else {}
            archived = original.exists() and meta.get("status") == "archived" and meta.get("source_url") == url
            rec = {"id": note.stem, "title": meta.get("title", title), "source_url": url,
                   "note": note.relative_to(ROOT).as_posix(), "module": module.name,
                   "status": "archived" if archived else meta.get("status", "pending"),
                   "archive_date": meta.get("archive_date"), "author": meta.get("author"),
                   "published": meta.get("published"), "text": ""}
            if archived:
                raw = original.read_text(encoding="utf-8", errors="replace")
                rec["text"] = re.sub(r"<[^>]+>", " ", raw)
                body = (f'<a href="index.html">← 路线图 / 搜索</a><header><h1>{esc(rec["title"])}</h1>'
                        f'<p class="muted">{esc(rec.get("author") or "作者未注明")} · {esc(rec.get("published") or "日期未注明")} · 归档 {esc(rec.get("archive_date") or "日期未注明")}</p>'
                        f'<p><a href="{esc(url)}">查看原始来源</a> · <a href="../{esc(rec["note"])}">整理笔记</a></p></header>'
                        f'<article><iframe title="原文 HTML" src="../originals/{esc(note.stem)}/source.html" style="width:100%;height:75vh;border:0;background:white"></iframe></article>')
                (OUT / f"{note.stem}.html").write_text(page(rec["title"], body), encoding="utf-8")
            records.append(rec)
    (OUT / "search-index.json").write_text(json.dumps(records, ensure_ascii=False), encoding="utf-8")
    (OUT / "source-status.json").write_text(json.dumps({"generated": date.today().isoformat(), "articles": [{k:v for k,v in r.items() if k != "text"} for r in records]}, ensure_ascii=False, indent=2), encoding="utf-8")
    cards = "".join(f'<section class="item" data-text="{esc((r["title"]+" "+r["module"]+" "+r["text"]).lower())}"><b>{esc(r["module"])}</b><h3>{esc(r["title"])}</h3><p class="muted">{esc(r["status"])}</p>{"<a href="+esc(r["id"])+".html>阅读原文 →</a>" if r["status"] == "archived" else "<span class=muted>原文尚未归档</span>"}</section>' for r in records)
    body = ('<header><h1>Harness 学习路线</h1><p>按模块推进。搜索覆盖已归档原文及文章元信息；结果可直接进入原文阅读页。</p><p><a href="claude-code-loops.html">打开原始 HTML 样例</a> · <a href="sample-article.html">查看虚构内容的格式演示</a></p>'
            '<input id="q" type="search" placeholder="搜索标题、模块或原文内容"></header><div class="grid">'+cards+'</div>'
            '<script>const q=document.querySelector("#q"),items=[...document.querySelectorAll(".item")];q.oninput=()=>{const s=q.value.toLowerCase();items.forEach(x=>x.hidden=!x.dataset.text.includes(s))}</script>')
    (OUT / "index.html").write_text(page("Harness 学习路线与原文库", body), encoding="utf-8")
    print(f"扫描 {len(records)} 篇；已归档 {sum(r['status']=='archived' for r in records)} 篇；待取得/核验 {sum(r['status']!='archived' for r in records)} 篇。")


if __name__ == "__main__":
    main()
