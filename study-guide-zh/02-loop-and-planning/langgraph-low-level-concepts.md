# 用节点、状态和边表达 LangGraph 工作流

- 整理时间 2026-12-18
- 模块 [02 循环、停止条件与任务规划](README.md)
- 原文 [Graph API overview - Docs by LangChain](https://langchain-ai.github.io/langgraph/concepts/low_level/)
- 阅读入口 [原站当前页面](https://docs.langchain.com/oss/python/langgraph/graph-api)

## 核心内容

- 图以 schema 定义共享状态，节点执行工作，边决定下一步。条件边和 Command 可依据结果路由，reducer 定义多个更新怎样合并。
- 图可按 super-step 执行，节点恢复时可能重跑。采用 checkpointer 和稳定线程 ID 时，副作用必须有清楚的幂等设计。

## 实践

建两个条件分支及一个共享状态字段。模拟节点中断后恢复，验证状态合并和终止条件。
