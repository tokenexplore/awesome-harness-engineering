# 用真实使用轨迹测量代理自治

- 整理时间 2026-12-18
- 模块 [05 权限、隔离与人工审批](README.md)
- 原文 [Measuring AI Agent Autonomy in Practice](https://www.anthropic.com/news/measuring-agent-autonomy)
- 阅读入口 [原站当前页面](https://www.anthropic.com/research/measuring-agent-autonomy)

## 核心内容

- Anthropic 以 Claude Code 会话和 API 工具使用数据观察持续运行、自动审批、工具风险及主动澄清。经验丰富者更常允许自动化，同时也主动中断。
- 一次会话能持续多久、是否需要人和是否有高风险动作是不同度量。样本反映该产品和人群的使用行为。

## 实践

分别统计无人工干预的连续时长、停止原因与高影响动作。不要用单一时长代表可安全委派的范围。

## 原文图表

![按目标复杂度比较主动澄清和人工中断](https://assets.claude.com/ff8122208d6b9aa0739994f75cab63b476203904.png?w=2560&q=70&fm=webp&fit=max)

图源 [原图](https://assets.claude.com/ff8122208d6b9aa0739994f75cab63b476203904.png?w=2560&q=70&fm=webp&fit=max) · [原文](https://www.anthropic.com/research/measuring-agent-autonomy)
