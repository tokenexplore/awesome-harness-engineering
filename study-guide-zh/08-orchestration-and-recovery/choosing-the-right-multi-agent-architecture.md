# 从协调方式选择多代理结构

- 整理时间 2026-12-18
- 模块 [08 编排、并行与耐久执行](README.md)
- 原文 [Choosing the Right Multi-Agent Architecture](https://blog.langchain.com/choosing-the-right-multi-agent-architecture/)
- 阅读入口 [原站当前页面](https://www.langchain.com/blog/choosing-the-right-multi-agent-architecture)

## 核心内容

- 文章比较集中调度的子代理、按需加载的 Skills、基于状态的 Handoffs，以及面向多个领域查询的并行 Router。不同结构改变会话历史、状态所有权和交互方式。
- 单次与重复请求的开销可能不同。跨领域汇总更重视隔离，持续对话更重视状态连续，复用领域知识可从按需加载技能起步。

## 实践

列出消息数、可见上下文、错误恢复和是否需要代理直接和用户对话。依据这些要求选一项最简单可行的结构。

## 原文图表

![多代理架构示意图](https://cdn.prod.website-files.com/65c81e88c254bb0f97633a71/69cbaa03649e3ebd9d135314_image--9--1.png)

图源 [原图](https://cdn.prod.website-files.com/65c81e88c254bb0f97633a71/69cbaa03649e3ebd9d135314_image--9--1.png) · [原文](https://www.langchain.com/blog/choosing-the-right-multi-agent-architecture)
