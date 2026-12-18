# 在投资评估基础设施前校准成功标准

- 整理时间 2026-12-18
- 模块 [06 验收、评估与回归](README.md)
- 原文 [Agent Evaluation Readiness Checklist](https://blog.langchain.com/agent-evaluation-readiness-checklist/)
- 阅读入口 [原站当前页面](https://www.langchain.com/blog/agent-evaluation-readiness-checklist)

## 核心内容

- 先由领域专家检查二十到五十条真实轨迹，明确一个任务的成功条件、归因失败和可区分的标签，再考虑自动评分。
- 能力和回归集分别维护。评估有 owner。先排除基础设施、数据和观测错误，避免把故障算在代理能力上。

## 实践

挑一个可重放任务写好及坏样本，验证评分一致以后才扩大数据集和运行频率。

## 原文图表

![单步、单轮和多轮三种评估粒度](https://cdn.prod.website-files.com/65c81e88c254bb0f97633a71/69d65b77176e0383eebdb7f2_69cb92adf48cfd92b76f3ee7_From-Debugging-Code-to-Debugging-Reasoning-03-1.svg)

图源 [原图](https://cdn.prod.website-files.com/65c81e88c254bb0f97633a71/69d65b77176e0383eebdb7f2_69cb92adf48cfd92b76f3ee7_From-Debugging-Code-to-Debugging-Reasoning-03-1.svg) · [原文](https://www.langchain.com/blog/agent-evaluation-readiness-checklist)
