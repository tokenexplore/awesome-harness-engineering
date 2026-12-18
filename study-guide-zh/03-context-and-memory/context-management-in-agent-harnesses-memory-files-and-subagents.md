# 用文件、截断和子代理管理上下文增长

- 整理时间 2026-12-18
- 模块 [03 上下文、压缩与持久记忆](README.md)
- 原文 [Context management in agent harnesses: memory, files, and subagents](https://arize.com/blog/context-management-in-agent-harnesses/)

## 核心内容

- Arize 比较 Pi、OpenClaw、Claude Code 和 Letta 在会话剪枝、文件输出、记忆与子代理上下文上的设计。大数据留在可检索位置，只把有用部分送进模型。
- 剪枝多在运行时按消息、工具结果或阶段处理。上下文隔离控制主代理的信息负担，文件路径和产物索引方便回查。

## 实践

读取真实轨迹，找出最大、最长时间无用的消息。给大输出设体积和引用规则，再决定是否需要压缩或拆子代理。

## 原文图表

![四款 Harness 的上下文能力对照](https://arize.com/wp-content/uploads/2026/04/image-HG21GZqbEAA1ZzV.png)

图源 [原图](https://arize.com/wp-content/uploads/2026/04/image-HG21GZqbEAA1ZzV.png) · [原文](https://arize.com/blog/context-management-in-agent-harnesses/)
