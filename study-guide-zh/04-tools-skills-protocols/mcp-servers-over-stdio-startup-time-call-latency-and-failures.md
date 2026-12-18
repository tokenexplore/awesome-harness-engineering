# 拆开测量 MCP 初始化和调用延迟

- 整理时间 2026-12-18
- 模块 [04 工具、Skills 与通信协议](README.md)
- 原文 [MCP servers over stdio: startup time, call latency and failures](https://theagenticweekly.com/research/mcp-servers-latency-and-failures)

## 核心内容

- 作者在单台机器上用官方 SDK 以 stdio 拉起 15 种服务器，分别记录初始化、一次工具调用和失败行为。不同语言运行时和外部依赖下数值差异明显。
- 冷启动、进程常驻成本和浏览器或远端工具调用走的是不同时间路径。文中测试是特定硬件与工具版本的快照。

## 实践

在计划部署环境分别测冷启动、重复调用的中位数和尾延迟。把依赖不可用时的结果纳入同一报告。
