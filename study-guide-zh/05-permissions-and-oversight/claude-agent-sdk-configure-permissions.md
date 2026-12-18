# 掌握 Claude Agent SDK 的权限决策顺序

- 整理时间 2026-12-18
- 模块 [05 权限、隔离与人工审批](README.md)
- 原文 [Claude Agent SDK — Configure Permissions](https://platform.claude.com/docs/en/agent-sdk/permissions)
- 阅读入口 [原站当前页面](https://code.claude.com/docs/en/agent-sdk/permissions)

## 核心内容

- 文档说明挂钩、拒绝和允许规则、运行模式及回调如何影响工具决策，路径模式和特殊动作还有额外规则。
- 允许编辑、计划模式及自动模式适合不同职责。应用可以通过回调把有风险的动作交给用户，并处理允许和拒绝的结果。

## 实践

写一张项目权限矩阵，按具体路径和工具测试解析优先级。用当前版本文档核对模式适用范围。

## 原文图表

![工具权限的判定顺序](https://mintcdn.com/claude-code/jYgs7qigNjO1Badj/images/agent-sdk/permissions-flow.svg?fit=max&auto=format&n=jYgs7qigNjO1Badj&q=85&s=c771ad9085b1277d3708027a49c744bc)

图源 [原图](https://mintcdn.com/claude-code/jYgs7qigNjO1Badj/images/agent-sdk/permissions-flow.svg?fit=max&auto=format&n=jYgs7qigNjO1Badj&q=85&s=c771ad9085b1277d3708027a49c744bc) · [原文](https://code.claude.com/docs/en/agent-sdk/permissions)
