# 在工具调用时重新评估企业访问策略

- 整理时间 2026-12-18
- 模块 [05 权限、隔离与人工审批](README.md)
- 原文 [Authorization and Governance for AI Agents: Runtime Authorization Beyond Identity at Scale](https://techcommunity.microsoft.com/blog/microsoft-security-blog/authorization-and-governance-for-ai-agents-runtime-authorization-beyond-identity/4509161)

## 核心内容

- 微软把身份保护扩展为运行时授权。结合角色、属性、风险和按需审批，对代理请求中的主体、操作与目标资源作判断。
- RBAC 表达职责，ABAC 结合环境和资源属性，JIT 审批使高风险操作在短期内可追踪。下游需要真正执行该决策。

## 实践

设计一条低风险任务和一条越权任务，检查短期审批的作用范围、过期、撤销和审计链是否完整。
