# 在 LangSmith 追踪复杂代理的失败

- 整理时间 2026-12-18
- 模块 [07 追踪、调试与故障归因](README.md)
- 原文 [Debugging Deep Agents with LangSmith](https://blog.langchain.com/debugging-deep-agents-with-langsmith/)
- 阅读入口 [原站当前页面](https://www.langchain.com/blog/debugging-deep-agents-with-langsmith)

## 核心内容

- 长时间代理会多次调用模型、工具和子代理。LangSmith 用结构化 trace 显示层次、调用参数、延迟和失败，帮助证据化地排查。
- 用 UI、读取轨迹的 CLI 或诊断助手缩小范围。工作环境和执行版本需要与 trace 关联。

## 实践

从失败的高层结果定位到最早异常的 span，回看当时模型实际看到和执行的内容。

## 原文图表

![LangSmith 轨迹界面](https://cdn.prod.website-files.com/65c81e88c254bb0f97633a71/69cbaa1c866be8993c5156b3_Screenshot-2025-12-09-at-1.57.42---PM.png)

图源 [原图](https://cdn.prod.website-files.com/65c81e88c254bb0f97633a71/69cbaa1c866be8993c5156b3_Screenshot-2025-12-09-at-1.57.42---PM.png) · [原文](https://www.langchain.com/blog/debugging-deep-agents-with-langsmith)
