# 用事件处置串起 Azure SRE Agent

- 整理时间 2026-12-18
- 模块 [10 生产落地、运营与成本](README.md)
- 原文 [How We Build Azure SRE Agent with Agentic Workflows](https://techcommunity.microsoft.com/blog/appsonazureblog/how-we-build-azure-sre-agent-with-agentic-workflows/4508753)
- 阅读入口 [原站当前页面](https://techcommunity.microsoft.com/blog/appsonazureblog/how-we-build-and-use-azure-sre-agent-with-agentic-workflows/4508753)

## 核心内容

- Azure 团队把监控告警、遥测、变更历史、源代码和事件管理交给一个面向运维的工作流。代理先分析现象、提出可验证假设，再使用工具收集证据。
- 生产上线需要治理、人工检查及可复用的经验。文章报告了特定团队的减负和处置结果，读数取决于服务和流程。

## 实践

先收窄到只读诊断与建议，分别记录诊断准确度和到达有效缓解的时间。负责人据证据决定能否扩大执行范围。
