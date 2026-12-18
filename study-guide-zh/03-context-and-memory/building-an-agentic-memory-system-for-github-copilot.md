# 用代码证据验证跨代理记忆

- 整理时间 2026-12-18
- 模块 [03 上下文、压缩与持久记忆](README.md)
- 原文 [Building an Agentic Memory System for GitHub Copilot](https://github.blog/ai-and-ml/github-copilot/building-an-agentic-memory-system-for-github-copilot/)
- 阅读入口 [原站当前页面](https://blog.github.com/ai-and-ml/github-copilot/building-an-agentic-memory-system-for-github-copilot/)

## 核心内容

- Copilot 跨编码代理、CLI 和审查复用仓库经验。记忆包含可追溯的代码证据，在使用之前按当前仓库状态验证，减少陈旧内容影响。
- 创建、检索和验证各在不同阶段发生，过期或已被代码反驳的记忆可以失效。产品有数据边界和启用条件。

## 实践

让一次重构改变记忆引用的文件位置，验证代理发现过时迹象后回查仓库，而后再决定是否继续使用。

## 原文图表

![Copilot 记忆的创建、引用和核验](https://blog.github.com/wp-content/uploads/2026/01/01_Memory_generation-Blog-1200x630_15-12-25_1.jpg)

图源 [原图](https://blog.github.com/wp-content/uploads/2026/01/01_Memory_generation-Blog-1200x630_15-12-25_1.jpg) · [原文](https://blog.github.com/ai-and-ml/github-copilot/building-an-agentic-memory-system-for-github-copilot/)
