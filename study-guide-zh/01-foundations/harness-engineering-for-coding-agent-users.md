# 用前馈和反馈塑造编码代理的行为

- 整理时间 2026-12-18
- 模块 [01 认识 Agent 与 Harness](README.md)
- 原文 [Harness engineering for coding agent users](https://martinfowler.com/articles/harness-engineering.html)

## 核心内容

- Birgitta Böckeler 把控制拆为前馈和反馈。前者通过文档、例子和任务边界引导生成，后者借助测试、传感器和自动审阅让代理修正结果。
- 可计算的规则适合 deterministic 检查，语义和主观判断可交给推断型传感器并用人工校准。可维护性、架构适应度、行为是三类可分开治理的质量。

## 实践

把一个反复出错的行为前置成指引，再补一个能检测失败的传感器。尽量把反馈送回正在执行的代理，缩短修复环路。

## 原文图表

![前馈指引和反馈传感器](https://martinfowler.com/articles/harness-engineering/harness-overview.png)

图源 [原图](https://martinfowler.com/articles/harness-engineering/harness-overview.png) · [原文](https://martinfowler.com/articles/harness-engineering.html)
