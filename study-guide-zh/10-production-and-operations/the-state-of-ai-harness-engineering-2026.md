# 用实验和维护纪律减少 Harness 漂移

- 整理时间 2026-12-18
- 模块 [10 生产落地、运营与成本](README.md)
- 原文 [The State Of AI Harness Engineering 2026](https://marmelab.com/blog/2026/09/24/the-state-of-ai-harness-engineering-2026.html)

## 核心内容

- Marmelab 调查自称 Harness 的仓库及非 AI 开源项目，检查文档、脚本和使用方式。文章提醒样本有选择偏差，外部任务数据有限。
- 作者建议构建可执行评估，实现最小脚手架，能用脚本表达的硬规则尽量可运行，让模型亲自启动应用，测真实使用轨迹并清理过时规则。

## 实践

拿近期真实返工录入小评估集，将一条高频提示规则改为明确失败的脚本，比较修改前后轨迹及成本。
