# 把 Codex 的运行时和客户端解耦

- 整理时间 2026-12-18
- 模块 [02 循环、停止条件与任务规划](README.md)
- 原文 [Unlocking the Codex Harness: How We Built the App Server](https://openai.com/index/unlocking-the-codex-harness/)

## 核心内容

- App Server 把已有 Codex 核心包装为双向 JSON-RPC。客户端用线程、轮次和条目呈现会话进度，服务端可以主动发送流式通知和审批请求。
- 文章比较本地应用、云端、TUI 和 MCP 等集成方式。完整交互客户端需要维护会话语义和展示执行过程，单次自动化还有 exec 和 SDK。

## 实践

先列清客户端必须处理的生命周期事件，随后分别测试事件顺序、取消、断线恢复和审批请求。

## 原文图表

![App Server 的线程与轮次生命周期](https://images.ctfassets.net/kftzwdyauwt9/6GFxYOY7QzdeoFtAV45izd/e821e0f39c72c78312f1a5dca030d983/OAI_Unlocking_the_Codex_harness_2_Thread_and_turn_lifecycle_desktop-light.svg?w=3840&q=90)

图源 [原图](https://images.ctfassets.net/kftzwdyauwt9/6GFxYOY7QzdeoFtAV45izd/e821e0f39c72c78312f1a5dca030d983/OAI_Unlocking_the_Codex_harness_2_Thread_and_turn_lifecycle_desktop-light.svg?w=3840&q=90) · [原文](https://openai.com/index/unlocking-the-codex-harness/)
