# 把重复错误沉淀成可维护的约束

- 整理时间 2026-12-18
- 模块 [01 认识 Agent 与 Harness](README.md)
- 原文 [Agent Harness Engineering](https://addyosmani.com/blog/agent-harness-engineering/)

## 核心内容

- Addy Osmani 从目标行为逆推工具和约束，以文件与 Git 持久化、Shell、沙箱、外置记忆和压缩组织构件。
- 长程循环以计划和验证收口，Hooks 用确定性步骤落实政策。随能力提升，脚手架从补足旧模型弱点转向更难的权限、产物校验和团队流程。

## 实践

按失败频次维护待改进清单。能写明确判据的错误加自动检查，尚需团队判断的规则保留明确负责人和审阅证据。

## 原文图表

![模型及周围 Harness 构件](https://addyosmani.com/assets/images/harness-anatomy.jpeg)

图源 [原图](https://addyosmani.com/assets/images/harness-anatomy.jpeg) · [原文](https://addyosmani.com/blog/agent-harness-engineering/)
