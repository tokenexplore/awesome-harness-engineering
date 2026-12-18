# 从长轨迹定位第一处关键错误

- 整理时间 2026-12-18
- 模块 [07 追踪、调试与故障归因](README.md)
- 原文 [AgentRx: Systematic Debugging for AI Agents](https://www.microsoft.com/en-us/research/blog/systematic-debugging-for-ai-agents-introducing-the-agentrx-framework/)

## 核心内容

- AgentRx 在执行轨迹中检测违反约束的步骤，再定位导致失败的关键点。研究提供带标注的失败轨迹和分类，用于评价诊断正确性。
- 最终症状可能比起因晚很多。将工具失败、计划偏移和工作状态约束联系起来，能帮助定位应改的组件。

## 实践

手工给一条失败轨迹标首个可修复环节，比较运行时自动诊断是否重现相同证据。

## 原文图表

![AgentRx 从失败轨迹定位关键步骤](https://www.microsoft.com/en-us/research/wp-content/uploads/2026/03/agentrx.png)

图源 [原图](https://www.microsoft.com/en-us/research/wp-content/uploads/2026/03/agentrx.png) · [原文](https://www.microsoft.com/en-us/research/blog/systematic-debugging-for-ai-agents-introducing-the-agentrx-framework/)
