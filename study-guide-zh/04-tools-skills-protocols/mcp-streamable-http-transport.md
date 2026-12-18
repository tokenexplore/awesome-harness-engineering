# 核对旧版 MCP 的 Streamable HTTP 传输约定

- 整理时间 2026-12-18
- 模块 [04 工具、Skills 与通信协议](README.md)
- 原文 [MCP Streamable HTTP Transport](https://modelcontextprotocol.io/specification/2025-11-25/basic/transports)
- 版本说明 2025-11-25 版传输规范。

## 核心内容

- 2025-11-25 版定义 stdin/stdout 的 stdio 传输和 HTTP POST、可选 GET 流。规范还讨论会话 ID、重连和协议版本。
- HTTP 服务器需要校验 Origin 并配置认证。协议版本会改变会话与请求头语义。

## 实践

现有系统仍用该版本时按文档维护。新项目从当前版本规范核对兼容性，避免把旧会话语义带入新版。
