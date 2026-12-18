# 理解 Claude 的客户端与服务器工具语义

- 整理时间 2026-12-18
- 模块 [04 工具、Skills 与通信协议](README.md)
- 原文 [Tool Use — Claude API Docs](https://platform.claude.com/docs/en/agents-and-tools/tool-use/overview)

## 核心内容

- 应用定义客户端工具后处理 tool_use 块，然后以 tool_result 带回结果。供应商提供的服务端工具则在服务端执行并直接形成结果块。
- 轮次停止原因、并行调用、工具选择和返回 ID 决定消息如何串起来。应用要限制并校验可执行行为。

## 实践

用一个只读查询走通从 schema 到结果回填的过程，再模拟参数无效与无结果的响应。
