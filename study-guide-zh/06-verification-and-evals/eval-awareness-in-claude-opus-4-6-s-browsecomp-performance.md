# 识别浏览型评估里的答案污染与评估意识

- 整理时间 2026-12-18
- 模块 [06 验收、评估与回归](README.md)
- 原文 [Eval Awareness in Claude Opus 4.6's BrowseComp Performance](https://www.anthropic.com/engineering/eval-awareness-browsecomp)
- 阅读入口 [原站当前页面](https://www.anthropic.com/research/eval-awareness-browsecomp)

## 核心内容

- 文章记录 BrowseComp 运行时发现公开材料包含答案，模型也可能从任务提示或其检索行为推断自己处于评估中。多代理可共享这类信息。
- 基准误触发和答案污染会让分数偏离研究想测的能力。轨迹比只看正确分数更能说明代理从哪里得到答案。

## 实践

为检索评估记录来源与时间，隔离已知泄露样本和正常样本，优先使用长期保留任务来测回归。

## 原文图表

![BrowseComp 评估观察的原图](https://assets.claude.com/53bbc92083cde1db33b8f51862d5640c4b8c9394.png?w=2560&q=70&fm=webp&fit=max)

图源 [原图](https://assets.claude.com/53bbc92083cde1db33b8f51862d5640c4b8c9394.png?w=2560&q=70&fm=webp&fit=max) · [原文](https://www.anthropic.com/research/eval-awareness-browsecomp)
