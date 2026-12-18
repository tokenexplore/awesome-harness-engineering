# 以指令、工具、编排和护栏构建首个代理

- 整理时间 2026-12-18
- 模块 [01 认识 Agent 与 Harness](README.md)
- 原文 [A Practical Guide to Building AI Agents](https://openai.com/business/guides-and-resources/a-practical-guide-to-building-ai-agents/)

## 核心内容

- OpenAI 从多步骤决策、规则难以维护和非结构化数据三个适用条件出发，覆盖模型选择、工具设计及可执行指令。
- 先用单代理。确需多代理时，管理者集中汇总各工作方，移交模式让各方分阶段接管。护栏可以在输入、输出和高风险工具处协同工作。

## 实践

以一条实际用户请求验证端到端流程，写明何时停止、何时重试，以及超过何种风险或失败阈值要转人工。

## 原文图表

![管理者与工作代理的编排方式](https://images.ctfassets.net/kftzwdyauwt9/4sByKlZXqJTjObemg4joUK/0910907c98cda7b706d5bdbd5140cca1/Manager_Pattern_MEDIA.png?w=3840&q=90&fm=webp)

图源 [原图](https://images.ctfassets.net/kftzwdyauwt9/4sByKlZXqJTjObemg4joUK/0910907c98cda7b706d5bdbd5140cca1/Manager_Pattern_MEDIA.png?w=3840&q=90&fm=webp) · [原文](https://openai.com/business/guides-and-resources/a-practical-guide-to-building-ai-agents/)
