# 把可暂停的入职流程建成耐久状态机

- 整理时间 2026-12-18
- 模块 [08 编排、并行与耐久执行](README.md)
- 原文 [Build Long-running AI agents that pause, resume, and never lose context with ADK](https://developers.googleblog.com/build-long-running-ai-agents-that-pause-resume-and-never-lose-context-with-adk/)

## 核心内容

- Google 用 ADK 把入职任务的业务状态定义为 schema，工具推进明确的状态转移。会话与业务字段持久化，需要等待时可暂停并恢复。
- 将已执行步骤、等待状态和下一步存于外部，使进程重启或接收外部完成事件后的行为有据可查。

## 实践

在流程中加入一个等待节点，停掉进程后根据持久状态恢复，并压测重复回调是否会推进两次。

## 原文图表

![可恢复入职流程](https://storage.googleapis.com/gweb-developer-goog-blog-assets/images/live-onboarding-overview.original.png)

图源 [原图](https://storage.googleapis.com/gweb-developer-goog-blog-assets/images/live-onboarding-overview.original.png) · [原文](https://developers.googleblog.com/build-long-running-ai-agents-that-pause-resume-and-never-lose-context-with-adk/)
