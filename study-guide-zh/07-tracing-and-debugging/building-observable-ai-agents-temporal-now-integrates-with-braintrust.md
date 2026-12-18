# 把 Temporal 的执行历史和 Braintrust 的模型追踪关联

- 整理时间 2026-12-18
- 模块 [07 追踪、调试与故障归因](README.md)
- 原文 [Building Observable AI Agents: Temporal Now Integrates with Braintrust](https://temporal.io/blog/building-observable-ai-agents-temporal-now-integrates-with-braintrust)

## 核心内容

- 例子用研究代理说明用 Temporal 管理持久任务和重试，用 Braintrust 捕捉模型调用、成本及评估。
- 将应用的 workload、Activity 和调用标识传到追踪端，可以跨两套系统定位同一次运行。重试职责应归一层管理。

## 实践

模拟一次模型超时，核对工作流重试记录和模型 span 是否按原订单关联，并明确是否产生重复成本。
