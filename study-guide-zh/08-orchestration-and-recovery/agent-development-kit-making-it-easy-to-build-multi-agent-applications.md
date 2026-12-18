# 用 ADK 组织工具、工作流与多个子代理

- 整理时间 2026-12-18
- 模块 [08 编排、并行与耐久执行](README.md)
- 原文 [Agent Development Kit: Making it easy to build multi-agent applications](https://developers.googleblog.com/en/agent-development-kit-easy-to-build-multi-agent-applications/)

## 核心内容

- ADK 把构建、交互、评估、部署放在同一框架。模型驱动代理可选择工具和委派，显式工作流代理提供顺序、并行、循环等结构。
- 文章用简单代理和客服分工说明会话状态、代理转移和任务责任。评估关注回复与走过的工具步骤。

## 实践

先实现一个带工具的代理。工作步骤可预知时写成显式流程，确有独立职责时再让子代理分工。

## 原文图表

![ADK 的架构](https://storage.googleapis.com/gweb-developer-goog-blog-assets/images/ADK-architecture.original.png)

图源 [原图](https://storage.googleapis.com/gweb-developer-goog-blog-assets/images/ADK-architecture.original.png) · [原文](https://developers.googleblog.com/en/agent-development-kit-easy-to-build-multi-agent-applications/)
