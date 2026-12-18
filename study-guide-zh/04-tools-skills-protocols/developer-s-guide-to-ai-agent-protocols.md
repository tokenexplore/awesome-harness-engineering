# 按交互边界选择 Agent 协议

- 整理时间 2026-12-18
- 模块 [04 工具、Skills 与通信协议](README.md)
- 原文 [Developer's Guide to AI Agent Protocols](https://developers.googleblog.com/en/developers-guide-to-ai-agent-protocols/)

## 核心内容

- 文章以采购和餐厅场景串联 MCP 的数据与工具访问、A2A 的跨代理委派、UCP 和 AP2 的商务和支付，以及 UI 协议。
- 协议之间可以组合。工具调用、异步协作和界面显示各自涉及不同身份、状态与验收信号。

## 实践

先明确谁发起交互、谁拥有状态、谁验证结果，再选择相应协议。避免由缩写决定架构。

## 原文图表

![餐厅采购示例里的协议组合](https://storage.googleapis.com/gweb-developer-goog-blog-assets/images/kichen_manager_agent_overall.original.png)

图源 [原图](https://storage.googleapis.com/gweb-developer-goog-blog-assets/images/kichen_manager_agent_overall.original.png) · [原文](https://developers.googleblog.com/en/developers-guide-to-ai-agent-protocols/)
