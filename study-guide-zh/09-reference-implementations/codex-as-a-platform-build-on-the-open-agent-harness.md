# 选择集成 Codex 的运行时接口

- 整理时间 2026-12-18
- 模块 [09 动手搭建与对照实现](README.md)
- 原文 [Codex as a platform: build on the open agent harness](https://developers.openai.com/blog/codex-as-a-platform)

## 核心内容

- 文章把 Agent loop 作为可复用核心，同时介绍 SDK、App Server 等入口，可按是否需要交互、流式进度和嵌入界面选择。
- 集成方负责业务触发、任务输入、用户体验、弃权或审批和验证。Relay 示例说明可在 Agent 之外建立自己的工作流。

## 实践

按集成目标列出需要的会话持久化、事件、审批与产物。选最小接口完成一个受控的端到端任务。

## 原文图表

![业务逻辑、工具和 Codex 的分工](https://developers.openai.com/images/blog/codex-platform-agent-stack.webp)

图源 [原图](https://developers.openai.com/images/blog/codex-platform-agent-stack.webp) · [原文](https://developers.openai.com/blog/codex-as-a-platform)
