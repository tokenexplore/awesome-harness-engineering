# 让连接的所有者与凭据类型独立配置

- 整理时间 2026-12-18
- 模块 [05 权限、隔离与人工审批](README.md)
- 原文 [Connections: Managed Credentials and Per-Caller Identity for Managed Deep Agents](https://www.langchain.com/blog/connections-managed-credentials-and-per-caller-identity-for-managed-deep-agents)

## 核心内容

- Managed Deep Agents 的 Connections 将凭据存到工作区，区分代理持有的 secret 和调用者授权的连接。工具按调用身份获取所需能力。
- 凭据可独立轮换和撤销，代码和项目文件无需保存明文。声明 owner 与 credential type 有助于控制复用。

## 实践

练习在共享代理中访问两个用户的账户。撤销其中一方授权，检查另一方和代理自己的权限仍可按预期工作。

## 原文图表

![工具运行时使用托管连接](https://cdn.prod.website-files.com/65c81e88c254bb0f97633a71/6aa732235e1e0993e93b1aee_connections-runtime.png)

图源 [原图](https://cdn.prod.website-files.com/65c81e88c254bb0f97633a71/6aa732235e1e0993e93b1aee_connections-runtime.png) · [原文](https://www.langchain.com/blog/connections-managed-credentials-and-per-caller-identity-for-managed-deep-agents)
