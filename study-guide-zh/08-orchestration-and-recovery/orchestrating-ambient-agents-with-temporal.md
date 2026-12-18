# 用 Temporal 管理定时与外部信号驱动的代理

- 整理时间 2026-12-18
- 模块 [08 编排、并行与耐久执行](README.md)
- 原文 [Orchestrating Ambient Agents with Temporal](https://temporal.io/blog/orchestrating-ambient-agents-with-temporal)

## 核心内容

- 文章将主动代理映射为 Schedule 和耐久 Workflow。Signals 传事件，Queries 查询状态，Activities 执行外部工作，MCP 给代理提供受控入口。
- Temporal 的运行历史支持恢复和诊断。外部调用单独设计重试和幂等，并保留用户反馈与执行结果的关联。

## 实践

用只读定时例子验证进程中断、重复信号、超时与人工反馈。观察任务历史能否解释最终状态。

## 原文图表

![Temporal 的主动代理工作流](https://images.ctfassets.net/0uuz8ydxyd9p/7ytPvbWiNfUyO1Mew6im1R/e924f13a5673a5fb85a3e8b6af3ae1bd/Screenshot_2025-09-17_at_12.01.37%C3%A2__PM.png)

图源 [原图](https://images.ctfassets.net/0uuz8ydxyd9p/7ytPvbWiNfUyO1Mew6im1R/e924f13a5673a5fb85a3e8b6af3ae1bd/Screenshot_2025-09-17_at_12.01.37%C3%A2__PM.png) · [原文](https://temporal.io/blog/orchestrating-ambient-agents-with-temporal)
