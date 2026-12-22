"""Keep the supplied HTML notes intact while connecting them to their local sources."""
from pathlib import Path
from html import escape
from urllib.parse import urlsplit
import json

from bs4 import BeautifulSoup

ROOT = Path(__file__).resolve().parents[1]
NOTES = ROOT.parent / "notes-zh"
SITE = ROOT / "site"
# Canonical article IDs are stable even when the publisher moves or localizes the page.
NOTE_FILES = {
    "harness-engineering": "openai-codex-harness-engineering",
    "building-effective-agents": "building-effective-agents",
    "what-is-an-ai-agent": "what-are-ai-agents-ibm",
    "the-anatomy-of-an-agent-harness": "anatomy-of-an-agent-harness",
    "harness-engineering-for-coding-agent-users": "harness-engineering-coding-agent-users",
    "a-practical-guide-to-building-ai-agents": "practical-guide-to-building-agents",
    "unrolling-the-codex-agent-loop": "unrolling-the-codex-agent-loop",
    "run-long-horizon-tasks-with-codex": "run-long-horizon-tasks-with-codex",
    "harness-design-for-long-running-application-development": "harness-design-long-running-apps",
    "unlocking-the-codex-harness-how-we-built-the-app-server": "unlocking-the-codex-harness",
    "hooks-codex": "codex-hooks", "extended-thinking-claude-api-docs": "claude-extended-thinking",
    "getting-started-with-loops": "claude-code-loops",
    "how-middleware-lets-you-customize-your-agent-harness": "how-middleware-lets-you-customize-your-agent-harness",
    "the-art-of-loop-engineering": "the-art-of-loop-engineering",
    "the-coding-harness-behind-github-copilot-in-vs-code": "agent-harnesses-github-copilot-vscode",
    "context-engineering-for-reliable-ai-agents-lessons-from-building-azure-sre-agent": "context-engineering-azure-sre-agent",
    "writing-effective-tools-for-agents": "writing-effective-tools-for-agents",
    "beyond-permission-prompts": "beyond-permission-prompts",
    "demystifying-evals-for-ai-agents": "demystifying-evals-for-ai-agents",
    "introducing-dynamic-workflows-in-claude-code": "introducing-dynamic-workflows-in-claude-code",
}
SUPPLEMENTS = {
    "react-synergizing-reasoning-acting": ("01-foundations", "ReAct 论文详读", "https://arxiv.org/abs/2210.03629", "117"),
    "life-harness": ("02-loop-and-planning", "Life-Harness 项目详读", "https://github.com/Tianshi-Xu/Life-Harness", "126"),
    "codex-app-server-local-notes-v0.178.0": ("09-reference-implementations", "Codex 0.178.0 本机实测", "", ""),
}
STYLE = """
.guide-rail,.guide-sources{max-width:1080px;margin:0 auto 26px;padding:12px 16px;background:#1a202a;
border:1px solid #43505b;border-radius:10px;color:#dee8e4;font:14px/1.7 system-ui,sans-serif}
.guide-rail,.guide-rail nav,.guide-sources nav{display:flex;flex-wrap:wrap;align-items:center;gap:6px 16px}
.guide-rail{justify-content:space-between}.guide-rail a,.guide-sources a{color:#bfe8df;text-underline-offset:.22em}
.guide-sources{margin-top:36px}.guide-sources h2{font-size:19px;margin:0 0 6px;color:#fff}
.guide-sources p{margin:8px 0}.guide-rail :focus-visible,.guide-sources :focus-visible{outline:3px solid #f0c492}
.guide-diagrams{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,290px),1fr));gap:14px}
.guide-diagrams figure{margin:0}.guide-diagrams img{display:block;max-width:100%;height:auto;background:white}
.guide-diagrams figcaption{font-size:13px;margin-top:6px}
@media(max-width:700px){body{padding:16px 12px 40px!important}.grid,.cols-2,.cols-3{grid-template-columns:minmax(0,1fr)!important}pre,.tbl-scroll{max-width:100%;overflow:auto}img{max-width:100%}}
"""


def media_key(url):
    parsed = urlsplit(url)
    return (parsed.netloc, parsed.path)


def picture_manifest():
    index = {}
    for meta in (ROOT / "originals").glob("*/metadata.json"):
        for figure in json.loads(meta.read_text()).get("figures", []):
            if figure.get("file"):
                index[media_key(figure["url"])] = figure["file"]
    extra = ROOT / "scripts/editorial/note-images.json"
    if extra.exists():
        index.update({media_key(k): v for k, v in json.loads(extra.read_text()).items()})
    return index


def note_page(slug, module, label, *, source_url, archive_url, source_title, figures, pictures, trail,
              download_url="", edition=None):
    doc = BeautifulSoup((NOTES / f"{slug}.html").read_text(), "html.parser")
    css = doc.new_tag("style")
    css.string = STYLE
    doc.head.append(css)
    number = module.split("-")[0]
    back = f"../index.html#level-{number}"
    def anchor(name, href):
        return f'<a href="{escape(href, quote=True)}">{escape(name)}</a>'
    module_link = anchor(f"第 {number} 关 · {label}", "index.html")
    rail = anchor("← 闯关地图", back) + module_link + anchor("原文与归档 ↓", "#guide-source")
    bar = f'<div class="guide-rail"><nav aria-label="学习导航">{rail}</nav><span>关卡详读 · 编入 2026-12-22</span></div>'
    doc.body.insert(0, BeautifulSoup(bar, "html.parser"))
    used = set()
    for image in doc.select("img[src]"):
        key = media_key(image["src"])
        used.add(key)
        if key in pictures:
            figure = image.find_parent("figure")
            caption = figure.find("figcaption") if figure else None
            if caption:
                original = doc.new_tag("a", href=image["src"])
                original.string = "发布者原图"
                caption.append(" · ")
                caption.append(original)
            image["src"] = "../../originals/media/" + pictures[key]
        elif image["src"].startswith("https://developers.openai.com/images/blog/long-horizon-"):
            # These original figures returned HTTP 403 on all three retrieval attempts.
            alt = image.get("alt") or "出版方原图"
            fallback = doc.new_tag("a", href=image["src"])
            fallback.string = f"查看发布者原图 · {alt}（未取得离线副本）"
            image.replace_with(fallback)
            continue
        image["loading"] = "lazy"
    others = []
    for fig in figures:
        key = media_key(fig["url"])
        if key in used:
            continue
        used.add(key)
        src = "../../originals/media/" + pictures[key] if key in pictures else fig["url"]
        alt = escape(fig["alt"], quote=True)
        others.append(f'<figure><img loading="lazy" src="{escape(src,quote=True)}" alt="{alt}"><figcaption>{alt} · {anchor("发布者原图",fig["url"])}</figcaption></figure>')
    images = '<h2>原文补图</h2><div class="guide-diagrams">' + "".join(others) + "</div>" if others else ""
    links = anchor("本地原文与下载记录", archive_url) if archive_url else ""
    if source_url:
        links += anchor("发布者原文", source_url)
    elif slug == "codex-app-server-local-notes-v0.178.0":
        links += anchor("本地实测原稿", "../../originals/codex-app-server-local-notes-v0.178.0/observation.html")
    if download_url:
        links += anchor("下载归档原件", download_url)
    scope = f"<p>{escape(edition)}</p>" if edition else ""
    footer = f'<aside class="guide-sources" id="guide-source">{images}<h2>原文与学习索引</h2><p>{escape(source_title)}</p>{scope}<nav>{links}</nav>{trail}</aside>'
    doc.body.append(BeautifulSoup(footer, "html.parser"))
    return str(doc)
