# 通过里程碑文件支撑长任务

- 整理时间 2026-12-18
- 模块 [02 循环、停止条件与任务规划](README.md)
- 原文 [Run Long-Horizon Tasks with Codex](https://developers.openai.com/blog/run-long-horizon-tasks-with-codex/)

## 核心内容

- 作者用空仓库和设计工具规格做长时间运行实验，将期望产品、实施步骤、执行约定和项目日志外置为 Prompt.md、Plan.md、Implement.md、Documentation.md。
- 验证嵌在每个里程碑，代理完成一个阶段就运行检查并记录决策。这样即使发生压缩或换会话，后续工作也能从可见进展恢复。

## 实践

为第一个里程碑写结果、可执行验收和失败时的下一步。文章的长时间案例用了完整权限，组织可按任务风险限定可写范围。

## 原文图表

![记录里程碑状态的项目文档](https://developers.openai.com/images/blog/long-horizon-8.jpeg)

图源 [原图](https://developers.openai.com/images/blog/long-horizon-8.jpeg) · [原文](https://developers.openai.com/blog/run-long-horizon-tasks-with-codex)
