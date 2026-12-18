# 让 Claude 按需发现和加载工具定义

- 整理时间 2026-12-18
- 模块 [04 工具、Skills 与通信协议](README.md)
- 原文 [Tool Search Tool — Claude API Docs](https://platform.claude.com/docs/en/agents-and-tools/tool-use/tool-search-tool)

## 核心内容

- 为低频工具标记 defer_loading，模型可用 regex 或 BM25 搜索目录，由工具引用加载实际 schema。也可提供自建搜索并返回引用结果。
- 高频基础工具可提前暴露，延迟工具定义可以减少初始输入并保持缓存前缀稳定。错误分为声明配置与搜索执行两类。

## 实践

对同一批复杂任务比较全部预载和按需查找的调用准确度、首轮 token 与失败重试，保持检索结果可追踪。
