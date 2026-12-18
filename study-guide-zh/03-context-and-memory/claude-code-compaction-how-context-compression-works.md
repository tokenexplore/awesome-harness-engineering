# 理解 Claude Code 压缩后还留下什么

- 整理时间 2026-12-18
- 模块 [03 上下文、压缩与持久记忆](README.md)
- 原文 [Claude Code Compaction: How Context Compression Works](https://okhlopkov.com/claude-code-compaction-explained/)

## 核心内容

- 文章区分磁盘上的文件、会话中的细节与恢复后的摘要。自动或手动压缩会保留部分工作状态，只有聊天里出现过的具体决策和失败细节可能弱化。
- 可在边界主动整理，按需给出保留重点，也可以借 Hooks 和本地文件记录上下文。不同模型及版本的行为需要核实。

## 实践

具体验收、提交 ID 与剩余任务先落盘，再观察压缩后能否根据这些入口重建状态。
