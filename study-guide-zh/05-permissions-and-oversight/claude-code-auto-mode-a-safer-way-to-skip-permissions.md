# 用行为审核和隔离降低审批疲劳

- 整理时间 2026-12-18
- 模块 [05 权限、隔离与人工审批](README.md)
- 原文 [Claude Code Auto Mode: A Safer Way to Skip Permissions](https://www.anthropic.com/engineering/claude-code-auto-mode)
- 阅读入口 [原站当前页面](https://www.anthropic.com/research/claude-code-auto-mode)

## 核心内容

- Claude Code Auto Mode 用运行环境隔离和独立分类器判断动作风险。分类器分阶段评估，并对读入的不可信内容和实际行为设不同边界。
- 文章讨论策略模板、如何构造分类器输入，以及两阶段分类的效率与召回。自动放行仍是带误判风险的策略决策。

## 实践

按工具、数据和目的地设计允许与拒绝案例。额外记录误拒、漏拒、人工介入与实际后果。

## 原文图表

![权限模式和代理自主性](https://assets.claude.com/d6b34bdb92808fd5739e4d14340a1752d5607dda.png?w=2560&q=70&fm=webp&fit=max)

图源 [原图](https://assets.claude.com/d6b34bdb92808fd5739e4d14340a1752d5607dda.png?w=2560&q=70&fm=webp&fit=max) · [原文](https://www.anthropic.com/research/claude-code-auto-mode)
