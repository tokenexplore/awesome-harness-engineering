# 追踪 MCP 2026-07-28 候选版的接口变迁

- 整理时间 2026-12-18
- 模块 [04 工具、Skills 与通信协议](README.md)
- 原文 [The 2026-07-28 MCP Specification Release Candidate](https://blog.modelcontextprotocol.io/posts/2026-07-28-release-candidate/)
- 版本说明 候选版发布记录。

## 核心内容

- 候选版把协议层转向无状态设计，把版本及能力信息移到每次请求。服务端请求、可扩展能力与授权安排随之调整。
- 文章对照旧初始化及会话模式，提到 Apps、Tasks 扩展和完整 JSON Schema 2020-12，并解释部分旧特性的弃用。

## 实践

为客户端列兼容矩阵，重点回归会话生命周期、请求头和授权。候选版提出的日期和行为应由正式规范确认。

## 原文图表

![候选版发布前后的传输结构](https://blog.modelcontextprotocol.io/posts/images/2026-07-28-rc/stateless-topology.svg)

图源 [原图](https://blog.modelcontextprotocol.io/posts/images/2026-07-28-rc/stateless-topology.svg) · [原文](https://blog.modelcontextprotocol.io/posts/2026-07-28-release-candidate/)
