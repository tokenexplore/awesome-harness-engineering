# 将本地 Codex 会话嵌入应用

- 整理时间 2026-12-18
- 模块 [09 动手搭建与对照实现](README.md)
- 原文 [Codex SDK](https://developers.openai.com/codex/sdk)
- 阅读入口 [原站当前页面](https://learn.chatgpt.com/docs/codex-sdk)

## 核心内容

- SDK 文档说明 TypeScript 与 Python 通过线程启动、继续或恢复本地 Codex，如何传入外部内容及覆盖部分配置。
- 编辑工作区、历史加载和每轮配置有不同控制点。SDK 与 CLI、App Server 适合不同的集成规模。

## 实践

先用只读线程完成来源可查的小任务，再测试恢复 thread ID 时会装入哪些历史和授权。
