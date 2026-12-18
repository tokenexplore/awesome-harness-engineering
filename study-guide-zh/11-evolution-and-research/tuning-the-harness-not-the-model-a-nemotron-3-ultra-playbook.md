# 用评估集调校开源模型所用 Harness

- 整理时间 2026-12-18
- 模块 [11 跟进研究与 Harness 演进](README.md)
- 原文 [Tuning the harness, not the model: a Nemotron 3 Ultra playbook](https://blog.langchain.com/tuning-the-harness-not-the-model-a-nemotron-3-ultra-playbook)
- 阅读入口 [原站当前页面](https://www.langchain.com/blog/tuning-the-harness-not-the-model-a-nemotron-3-ultra-playbook)

## 核心内容

- LangChain 以 Deep Agents 套件迭代 Nemotron 3 Ultra 的提示和中间件，记录失败轨迹，并比较搜索、工具行为和提示改动。
- 最佳单次分值为 0.86，文中与 Opus 4.8 最佳 0.87 对照，每次运行成本约 4.48 对 43.48 美元。来源同时讨论未生效的调法及性能边界。

## 实践

将提示和中间件分开做消融。比较同任务的多次结果、成本和失败类别，避免仅凭最佳一次决定切换。

## 原文图表

![调校结果的原始对照](https://cdn.prod.website-files.com/65c81e88c254bb0f97633a71/6a4dd4c908cde3dc0e2e4135_deep-agents-evals-nemotron-3-ultra.png)

图源 [原图](https://cdn.prod.website-files.com/65c81e88c254bb0f97633a71/6a4dd4c908cde3dc0e2e4135_deep-agents-evals-nemotron-3-ultra.png) · [原文](https://www.langchain.com/blog/tuning-the-harness-not-the-model-a-nemotron-3-ultra-playbook)
