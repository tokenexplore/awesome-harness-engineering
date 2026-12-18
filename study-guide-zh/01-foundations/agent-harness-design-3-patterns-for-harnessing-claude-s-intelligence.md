# 用证据决定保留和删减哪些脚手架

- 整理时间 2026-12-18
- 模块 [01 认识 Agent 与 Harness](README.md)
- 原文 [Agent Harness Design: 3 Patterns for Harnessing Claude's Intelligence](https://claude.com/blog/harnessing-claudes-intelligence)
- 阅读入口 [原站当前页面](https://claude.com/resources/articles/harnessing-claudes-intelligence)

## 核心内容

- Anthropic 的三类做法是复用模型熟悉的工具，跟随模型能力删去过时的固定步骤，谨慎设定体验、成本与安全边界。
- 通用代码可在环境中处理大输入，筛选后才回传，避免所有数据进上下文。让模型改为动态组织动作时，应同步重新评估控制风险。

## 实践

列出每条脚手架对应的故障和原始假设。模型升级后复跑同样的对照用例，保留有可测价值的干预。

## 原文图表

![渐进加载技能的过程](https://assets.claude.com/606dbffc4fe38a3a1a05c4d88650c2a2e160766d.png)

图源 [原图](https://assets.claude.com/606dbffc4fe38a3a1a05c4d88650c2a2e160766d.png) · [原文](https://claude.com/resources/articles/harnessing-claudes-intelligence)
