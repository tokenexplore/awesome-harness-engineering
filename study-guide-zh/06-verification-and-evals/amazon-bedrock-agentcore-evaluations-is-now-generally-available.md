# 了解 Bedrock AgentCore 的在线质量评估能力

- 整理时间 2026-12-18
- 模块 [06 验收、评估与回归](README.md)
- 原文 [Amazon Bedrock AgentCore Evaluations Is Now Generally Available](https://aws.amazon.com/about-aws/whats-new/2026/03/agentcore-evaluations-generally-available/)

## 核心内容

- GA 公告描述对生产轨迹持续评估和对指定执行进行按需评估，提供内置评分器与自定义指标。
- 在线评估有助于发现质量趋势。评分器及样本需要校准，并与执行状态和用户反馈关联。

## 实践

先用已知好坏的任务验证一个评分器，再设生产采样比例、告警和人工复核规则。
