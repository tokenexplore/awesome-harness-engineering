# 从编码评估中找出基础设施噪声

- 整理时间 2026-12-18
- 模块 [06 验收、评估与回归](README.md)
- 原文 [Quantifying Infrastructure Noise in Agentic Coding Evals](https://www.anthropic.com/engineering/infrastructure-noise)
- 阅读入口 [原站当前页面](https://www.anthropic.com/research/infrastructure-noise)

## 核心内容

- Anthropic 在编码基准中改变资源配置，观察计算和执行环境如何移动分数。网络、容器、限额、并发和超时也可能造成差异。
- 排名差距可能与基础设施差异处在同一量级。应记录执行配置并重复运行，区分超时和任务真实错误。

## 实践

固定容器、CPU、内存和并行度，分组测量超时与未通过，并和基准的报告配置一起发布。

## 原文图表

![执行基础设施对评估成绩的影响](https://assets.claude.com/36ce2ba5ce208fb8531d1a840a9cd35ff4959a02.png?w=2560&q=70&fm=webp&fit=max)

图源 [原图](https://assets.claude.com/36ce2ba5ce208fb8531d1a840a9cd35ff4959a02.png?w=2560&q=70&fm=webp&fit=max) · [原文](https://www.anthropic.com/research/infrastructure-noise)
