# 用 SQLite 保持动态任务图和可验收产物

- 整理时间 2026-12-18
- 模块 [08 编排、并行与耐久执行](README.md)
- 原文 [LightDAG (LightAgent)](https://github.com/wanxingai/LightAgent/blob/v0.11.0/docs/lightdag.md)

## 核心内容

- LightDAG 文档定义事件驱动的动态任务、有限并发和 worker 契约。运行状态与产物记录进入 SQLite，租约和 fencing 用于处理进程中断。
- 业务 verifier 决定任务完成与产物可否发布。文档标明单宿主等边界，以及调用方负责的授权。

## 实践

模拟 worker 在写完产物后崩溃，确认新 worker 不会接受过期租约，也不会将未经验证的内容发布。
