# 根据产品边界组合代理防护层

- 整理时间 2026-12-18
- 模块 [05 权限、隔离与人工审批](README.md)
- 原文 [How we contain Claude across products](https://www.anthropic.com/engineering/how-we-contain-claude)
- 阅读入口 [原站当前页面](https://www.anthropic.com/research/how-we-contain-claude)

## 核心内容

- Anthropic 将风险与执行环境、能力访问和监控分别讨论。短生命周期容器、有人在环的本地沙箱和有状态托管任务采用不同组合。
- 即使不能越过操作系统隔离，动作和源数据也可能在边界内部有风险。考虑对读取、动作和信息流分别控制。

## 实践

为一个实际产品画模型、工具、凭据和网络边界。用已授权的正常与超范围样本验证各层控制能独立生效。

## 原文图表

![模型、执行环境与能力三层](https://assets.claude.com/5fae1ecca4cd8aaefb9ac949348e96967f9a5100.png?w=2560&q=70&fm=webp&fit=max)

图源 [原图](https://assets.claude.com/5fae1ecca4cd8aaefb9ac949348e96967f9a5100.png?w=2560&q=70&fm=webp&fit=max) · [原文](https://www.anthropic.com/research/how-we-contain-claude)
