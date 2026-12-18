# 把 Claude Managed Agents 的工具执行留在自有环境

- 整理时间 2026-12-18
- 模块 [10 生产落地、运营与成本](README.md)
- 原文 [Claude Managed Agents: Self-Hosted Sandboxes and MCP Tunnels](https://platform.claude.com/docs/en/managed-agents/self-hosted-sandboxes)

## 核心内容

- 文档解释由自有 worker 和沙箱承载文件、代码执行和网络出站，同时与托管会话连接。工作节点认证、网络和启动配置各有要求。
- MCP 通道支持把内部能力接入托管运行。外部连接的可见范围、身份、工作区和清理仍由组织控制。

## 实践

用最小权限 worker 跑一条只读任务，测试代理端断线、密钥轮换及 sandbox 重建后的恢复和日志。

## 关联资料

- [用 MCP 隧道连接私网工具服务](claude-platform-mcp-tunnels.md)
