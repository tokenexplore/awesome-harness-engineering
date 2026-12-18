# 用历史事件回放测试生产可靠性

- 整理时间 2026-12-18
- 模块 [10 生产落地、运营与成本](README.md)
- 原文 [Backtesting AI Agents: How SRE Teams Prove Reliability Before Production](https://drdroid.io/blog/backtesting-ai-agents-how-sre-teams-prove-reliability-before-production)

## 核心内容

- DrDroid 将真实 SRE 事件整理为正常、边缘、对抗和回归数据，重复评估代理诊断及处置建议。关注任务是否每次都能稳定通过。
- 分层评分可组合确定性检查、模型评审与人工复核。历史数据要保留上下文并隔离真实环境副作用。

## 实践

挑几起历史事故做可重放输入，比较重复运行的可靠性、时间、实质结果和建议风险。
