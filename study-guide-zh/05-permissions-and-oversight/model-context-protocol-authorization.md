# 按指定版本实现远程 MCP 授权

- 整理时间 2026-12-18
- 模块 [05 权限、隔离与人工审批](README.md)
- 原文 [Model Context Protocol — Authorization](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)

## 核心内容

- MCP 规范定义受保护资源的发现、授权服务器元数据、作用域选择和 OAuth 授权流程。资源标识约束令牌的使用对象。
- 服务端应确认 token 适用于自己与对应权限。注册、认证和兼容选项受 2026-07-28 版规范约束。

## 实践

针对错误资源、过期 token 和缺少 scope 设计集成测试，再确认所用客户端和服务器协商的是同一版本。
