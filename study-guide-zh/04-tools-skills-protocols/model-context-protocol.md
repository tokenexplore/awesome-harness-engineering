# 理解 MCP 的宿主、客户端与服务器角色

- 整理时间 2026-12-18
- 模块 [04 工具、Skills 与通信协议](README.md)
- 原文 [Model Context Protocol](https://modelcontextprotocol.io/introduction)
- 阅读入口 [原站当前页面](https://modelcontextprotocol.io/docs/2026-07-28/getting-started/intro)

## 核心内容

- MCP 统一 AI 应用连接外部数据与能力的方式。宿主可连接多个服务器，每个适配器提供可发现的工具、资源或提示等能力。
- 规范将接入接口与模型推理分开。实际许可、确认、传输和数据范围仍在相应的宿主与服务器规则里执行。

## 实践

用本地演示服务梳理能力发现、调用和返回的顺序，再读同版本的权限与传输章节。

## 原文图表

![AI 应用通过 MCP 连接外部能力](https://mintcdn.com/mcp/bEUxYpZqie0DsluH/images/mcp-simple-diagram.png?fit=max&auto=format&n=bEUxYpZqie0DsluH&q=85&s=35268aa0ad50b8c385913810e7604550)

图源 [原图](https://mintcdn.com/mcp/bEUxYpZqie0DsluH/images/mcp-simple-diagram.png?fit=max&auto=format&n=bEUxYpZqie0DsluH&q=85&s=35268aa0ad50b8c385913810e7604550) · [原文](https://modelcontextprotocol.io/docs/2026-07-28/getting-started/intro)
