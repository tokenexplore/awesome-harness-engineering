# 把企业级代理部署纳入分层治理

- 整理时间 2026-12-18
- 模块 [05 权限、隔离与人工审批](README.md)
- 原文 [Governing agents in GitHub Enterprise](https://wellarchitected.github.com/library/governance/recommendations/governing-agents/)
- 阅读入口 [原站当前页面](https://learn.github.com/well-architected/library/governance/recommendations/governing-agents/)

## 核心内容

- GitHub 指南覆盖企业、组织和仓库的政策设置。企业层管模型限制和统一审计等底线，组织为特定需求配置 MCP、代理和环境。
- 短生命周期 runner、受维护的沙箱及既有 PR 审查作为执行控制。保护代理配置文件，使用会话监控和外部审计汇聚，按主体核算使用量。

## 实践

拿一个组织画出三层配置和责任，验证规则继承、提交审查、成本额度和审计出口。
