# 用稳定提示前缀节省重复输入成本

- 整理时间 2026-12-18
- 模块 [03 上下文、压缩与持久记忆](README.md)
- 原文 [Prompt Caching — Claude API Docs](https://docs.anthropic.com/en/docs/build-with-claude/prompt-caching)
- 阅读入口 [原站当前页面](https://platform.claude.com/docs/en/build-with-claude/prompt-caching)

## 核心内容

- Claude 支持自动缓存与显式断点，把重复的工具、系统提示和消息前缀保存起来。缓存命中依赖前缀一致，也受模型最小 token 和 TTL 影响。
- 缓存创建和读取分别计费与计量。顺序及易变输入影响前缀复用，5 分钟和 1 小时 TTL 适合不同请求频率。

## 实践

把稳定资料放在可缓存前缀，把每次变化的数据放到后部。追踪 cache creation、cache read 与真实成本。
