# 用 MCP 隧道连接私网工具服务

- 整理时间 2026-12-18
- 模块 [10 生产落地、运营与成本](README.md)
- 原文 [Claude Platform — MCP tunnels](https://platform.claude.com/docs/en/agents-and-tools/mcp-tunnels/overview)

## 核心内容

- Claude 文档覆盖 Claude Platform 与 Claude Enterprise 两种入口。隧道把可访问的私网 MCP 服务器接给宿主，不要求公开端点。
- 同一服务器给多个产品使用时需要按产品分别设置。隧道解决连接，工具权限、调用者身份、网络路径和撤销仍要按部署审查。

## 实践

用一个私网只读工具验证隧道连通、失败行为和访问日志，再检查撤销凭据后调用是否停止。
