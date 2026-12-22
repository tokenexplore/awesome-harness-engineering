"""Render the offline learning map and the entrance to each module's challenge."""

from __future__ import annotations

import html
import json
import posixpath
from pathlib import Path

EDITORIAL = Path(__file__).with_name("editorial")
QUESTS = {quest["key"]: quest for quest in json.loads((EDITORIAL / "quests.json").read_text())}

# Coordinates in the three locally drawn 360 × 206 pixel maps.
REGIONS = (
    ("起步平原", "构建第一个代理", ((53, 131), (121, 83), (212, 119), (305, 72))),
    ("验证峡谷", "让代理可靠交付", ((48, 129), (132, 73), (218, 123), (302, 67))),
    ("研究群岛", "对照实现并做实验", ((55, 126), (178, 82), (306, 107))),
)


def esc(value: str) -> str:
    return html.escape(value, quote=True)


def head(prefix: str = "") -> str:
    assets = esc(prefix + "assets/quest")
    return f'<link rel="stylesheet" href="{assets}.css">\n  <script defer src="{assets}.js"></script>'


def select_quest(module: dict) -> tuple[str, dict]:
    return module["key"][:2], QUESTS[module["key"]]


def readings(quest: dict, prefix: str) -> str:
    rows = []
    for slug, title, goal in quest["reads"]:
        url = posixpath.normpath(prefix + slug + ".html")
        rows.append(f'<li><a href="{esc(url)}">{esc(title)}</a><small>{esc(goal)}</small></li>')
    return '<ol class="quest-reading">' + "".join(rows) + "</ol>"


def module_intro(module: dict) -> str:
    number, quest = select_quest(module)
    return f'''<section class="quest-brief" aria-label="第 {number} 关学习任务">
<div class="quest-brief-main"><a href="../index.html#level-{number}" class="quest-return">← 学习地图 · {esc(quest["region"])}</a>
<h2>本关交付物 · {esc(quest["artifact"])}</h2>
<p>{esc(quest["task"])}</p><p><strong>验收条件</strong>　{esc(quest["verify"])}</p>
<a class="quest-button compact" href="../index.html#challenge-{number}">完成关卡挑战 <span aria-hidden="true">→</span></a></div>
<div class="quest-brief-books"><h3>推荐阅读顺序</h3>{readings(quest, "")}</div></section>'''


def map_node(number: str, quest: dict, coordinates: tuple[int, int]) -> str:
    x, y = coordinates
    return (f'<a class="quest-node" data-node="{number}" href="#level-{number}" '
            f'style="left:{x / 360:.4%};top:{y / 206:.4%}" '
            f'aria-label="第 {number} 关 {esc(quest["short"])}">'
            f'<b aria-hidden="true">{number}</b><span>{esc(quest["short"])}</span></a>')


def briefing(module: dict, active: bool) -> str:
    number, quest = select_quest(module)
    hidden = "" if active else " hidden"
    module_url = esc(module["key"]) + "/index.html"
    return f'''<article class="quest-mission" id="level-{number}" data-level="{number}" tabindex="-1"{hidden}>
<div class="quest-mission-meta"><span>第 {number} 关</span><span class="quest-state" data-state="{number}">可阅读</span></div>
<h2>{esc(module["title"])}</h2><p class="quest-objective">{esc(module["objective"])}</p>
<div class="quest-artifact"><small>本关交付物</small><strong>{esc(quest["artifact"])}</strong></div>
<a class="quest-button" href="{module_url}">进入本关学习 <span aria-hidden="true">→</span></a>
<a class="quest-link" href="#challenge-{number}">查看关卡挑战 <span aria-hidden="true">↗</span></a>
</article>'''


def question(number: str, index: int, item: dict) -> str:
    choices = []
    for option, label in enumerate(item["choices"]):
        choices.append(f'<label><input type="radio" name="q{number}-{index}" value="{option}" required>'
                       f'<span>{esc(label)}</span></label>')
    return (f'<fieldset class="quest-question" data-solution="{item["answer"]}"><legend>'
            f'<b>{index + 1:02}</b> {esc(item["stem"])}</legend>'
            f'<div class="quest-choices">{"".join(choices)}</div>'
            f'<p class="quest-feedback" aria-live="polite" hidden><strong></strong> {esc(item["why"])}</p></fieldset>')


def challenge(module: dict) -> str:
    number, quest = select_quest(module)
    questions = "".join(question(number, i, q) for i, q in enumerate(quest["questions"]))
    return f'''<section class="quest-challenge" id="challenge-{number}" data-challenge="{number}" tabindex="-1" hidden>
<div class="quest-challenge-head"><div><p class="quest-chapter">第 {number} 关 · 验收</p>
<h2>{esc(quest["short"])} · 情景挑战</h2></div><a class="quest-link" href="#level-{number}">返回地图 ↑</a></div>
<p class="quest-intro-task"><strong>练习</strong>　{esc(quest["task"])}</p>
<details class="quest-help"><summary>查看本关阅读线索</summary>{readings(quest, module["key"] + "/")}</details>
<div class="quest-prereq" hidden></div>
<form class="quest-form">
{questions}
<label class="quest-journal">我的练习记录 <small>选填，仅保存在此浏览器</small>
<textarea rows="2" maxlength="4000" placeholder="写下你的判断、证据位置或尚待验证的问题。"></textarea></label>
<div class="quest-submit"><button class="quest-button compact" type="submit">核对答案</button>
<span>两题答对即可通关</span></div>
<div class="quest-outcome" role="status" aria-live="polite"></div></form></section>'''


def home(modules: list[dict]) -> str:
    if [m["key"] for m in modules] != list(QUESTS):
        raise ValueError("Module order and the learning map must agree")
    maps, tabs, briefings, challenges, fallback = [], [], [], [], []
    for index, (name, purpose, coordinates) in enumerate(REGIONS, 1):
        selected = index == 1
        items = [m for m in modules if QUESTS[m["key"]]["region"] == name]
        if len(items) != len(coordinates):
            raise ValueError(f"Map nodes missing for {name}")
        nodes = []
        for module, xy in zip(items, coordinates):
            number, quest = select_quest(module)
            nodes.append(map_node(number, quest, xy))
            briefings.append(briefing(module, number == "01"))
            challenges.append(challenge(module))
            fallback.append(f'<li><a href="{esc(module["key"])}/index.html">{number} · {esc(module["title"])}</a></li>')
        first, last = items[0]["key"][:2], items[-1]["key"][:2]
        hidden = "" if selected else " hidden"
        tabs.append(f'<button type="button" data-region-tab="{index}" aria-pressed="{str(selected).lower()}" '
                    f'aria-controls="quest-region-{index}"><span class="quest-tab-mark" aria-hidden="true"></span>'
                    f'{name}<small>{first}–{last}</small></button>')
        maps.append(f'<div class="quest-region" id="quest-region-{index}" data-region="{index}" '
                    f'data-first="{first}" data-last="{last}" aria-label="{name}，第 {first} 至 {last} 关"{hidden}>'
                    f'<img src="assets/quest.region-{index}.png" width="360" height="206" alt="">'
                    f'<div class="quest-map-title"><b>{name}</b><small>{purpose}</small></div>'
                    f'{"".join(nodes)}</div>')
    return f'''<div class="quest-world" data-quest-world>
<header class="quest-heading"><div><h1>Harness 学习地图</h1>
<p>从检查一条坏链开始，逐关搭起能验证、能恢复的 AI 代理。</p></div>
<div class="quest-progress"><span>通关进度</span><strong><b data-pass-count>0</b> / {len(modules)}</strong>
<progress aria-label="已通过关卡" max="{len(modules)}" value="0"></progress></div></header>
<section class="quest-atlas" aria-label="学习地图与选中关卡">
<div class="quest-map"><div class="quest-tabs" role="group" aria-label="地图区域">{"".join(tabs)}</div>
<div class="quest-land">{"".join(maps)}</div>
<div class="quest-key"><span><i class="key-current"></i>已选关卡</span><span><i class="key-open"></i>可探索</span><span><i class="key-done"></i>已通关</span></div></div>
<aside class="quest-briefings" aria-label="当前关卡">{"".join(briefings)}</aside></section>
<p class="quest-storage" role="status" hidden></p>
<div class="quest-casebook">{"".join(challenges)}</div>
<noscript><h2>学习关卡目录</h2><p>所有模块可直接阅读。启用 JavaScript 后可在地图上选择关卡、答题并记录进度。</p>
<ol>{"".join(fallback)}</ol></noscript>
</div>'''
