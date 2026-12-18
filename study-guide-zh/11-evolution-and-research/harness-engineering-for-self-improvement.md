# 从手工改进走向可复测的自改进 Harness

- 整理时间 2026-12-18
- 模块 [11 跟进研究与 Harness 演进](README.md)
- 原文 [Harness Engineering for Self-Improvement](https://lilianweng.github.io/posts/2026-07-04-harness/)

## 核心内容

- Lilian Weng 先归纳工作流自动化、文件持久化、子代理与后台任务，再梳理技能、上下文、工作流和代码脚手架如何根据轨迹演化。
- 结构化上下文更新可降低整段重写的压缩偏差。进化搜索用可执行评估筛选候选，联合训练还要测模型对不同 Harness 的适应性。

## 实践

给自动演化限制可修改文件和搜索预算，用隔离环境、保留集和人工发布来验证长期收益。文章讨论的方向成熟度各异。

## 原文图表

![Self-Harness 的候选和验证闭环](https://lilianweng.github.io/posts/2026-07-04-harness/self-harness.png)

图源 [原图](https://lilianweng.github.io/posts/2026-07-04-harness/self-harness.png) · [原文](https://lilianweng.github.io/posts/2026-07-04-harness/)
