# 用轨迹定位 Deep Agents 的可改进环节

- 整理时间 2026-12-18
- 模块 [11 跟进研究与 Harness 演进](README.md)
- 原文 [Improving Deep Agents with Harness Engineering](https://blog.langchain.com/improving-deep-agents-with-harness-engineering/)
- 阅读入口 [原站当前页面](https://www.langchain.com/blog/improving-deep-agents-with-harness-engineering)

## 核心内容

- 团队固定模型与评估任务，在环境提示、自我验证、停下来重审计划和推理预算上迭代。轨迹分析技能帮助归类实际失败。
- 构建后进行测试，以及让代理了解运行环境，比普遍增加提示更有针对性。榜单变化对应原文的 Terminal-Bench 2.0 实验条件。

## 实践

先看失败轨迹中代理在哪一步失去了证据，再针对那个阶段加反馈或减少信息噪声。

## 原文图表

![将自我验证加入运行循环](https://cdn.prod.website-files.com/65c81e88c254bb0f97633a71/69cba9e9e691fa7cd1fac8c3_self-verification-loop.png)

图源 [原图](https://cdn.prod.website-files.com/65c81e88c254bb0f97633a71/69cba9e9e691fa7cd1fac8c3_self-verification-loop.png) · [原文](https://www.langchain.com/blog/improving-deep-agents-with-harness-engineering)
