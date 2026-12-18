# 把治理要求落实到代理的运行与审计

- 整理时间 2026-12-18
- 模块 [05 权限、隔离与人工审批](README.md)
- 原文 [Building Governed AI Agents](https://developers.openai.com/cookbook/examples/partners/agentic_governance_guide/agentic_governance_cookbook)

## 核心内容

- 这份 OpenAI Cookbook 从工作场景出发，将身份、工具约束、审批、日志和评估接到同一个代理示例。业务规则和运行时检查共同约束动作。
- 文中把可信执行描述为一组可测的控制，提示工程只是项目的一部分。示例环境可从本地逐步扩展。

## 实践

给一个外部写操作加权限检查与人工门禁，保留审计 ID，再用拒绝和回滚用例检查恢复。

## 原文图表

![治理 Cookbook 的架构](https://developers.openai.com/cookbook/assets/images/01_alti_agent_governance.png)

图源 [原图](https://developers.openai.com/cookbook/assets/images/01_alti_agent_governance.png) · [原文](https://developers.openai.com/cookbook/examples/partners/agentic_governance_guide/agentic_governance_cookbook)
