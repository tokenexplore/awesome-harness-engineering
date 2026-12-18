# 为可恢复代理划分控制面与执行环境

- 整理时间 2026-12-18
- 模块 [05 权限、隔离与人工审批](README.md)
- 原文 [The Agent Harness Belongs Outside the Sandbox](https://www.mendral.com/blog/agent-harness-belongs-outside-sandbox)
- 阅读入口 [原站当前页面](https://mendral.com/blog/agent-harness-belongs-outside-sandbox)

## 核心内容

- Mendral 比较 Harness 与执行沙箱共置或解耦。解耦让会话继续存在，沙箱按需创建、停止或替换，同时带来远程接口和文件同步成本。
- 统一工具接口能适配不同后端。文件持久化、网络通信和生命周期由调用方握住。

## 实践

模拟执行环境不可用后重建，核验控制层能恢复记录、重新连接必要文件，并以可重试方式处理未决动作。

## 原文图表

![控制循环在沙箱内外的两种架构](https://mendral.com/blog/multi-player-agents-sandbox/architecture.svg)

图源 [原图](https://mendral.com/blog/multi-player-agents-sandbox/architecture.svg) · [原文](https://mendral.com/blog/agent-harness-belongs-outside-sandbox)
