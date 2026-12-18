# 为本地代理适配不同操作系统的沙箱

- 整理时间 2026-12-18
- 模块 [05 权限、隔离与人工审批](README.md)
- 原文 [Implementing a Secure Sandbox for Local Agents](https://cursor.com/blog/agent-sandboxing)

## 核心内容

- Cursor 介绍同一类终端动作如何在 macOS、Linux 和 Windows 上受不同底层隔离机制约束。默认范围兼顾项目工作和目录、网络边界。
- 代理也要知道哪些动作受限，受阻结果可以反馈给模型或用户。授权范围须能用系统测试确认。

## 实践

用相同一组正常及越界任务测试各平台，将差异写入团队支持矩阵。

## 原文图表

![原文在 IDE 使用场景中的中断次数对比](https://cursor.com/marketing-static/_next/image?url=https%3A%2F%2Fptht05hbb1ssoooe.public.blob.vercel-storage.com%2Fassets%2Fblog%2Fsandboxing-chart-r2.png&w=3840&q=70)

图源 [原图](https://cursor.com/marketing-static/_next/image?url=https%3A%2F%2Fptht05hbb1ssoooe.public.blob.vercel-storage.com%2Fassets%2Fblog%2Fsandboxing-chart-r2.png&w=3840&q=70) · [原文](https://cursor.com/blog/agent-sandboxing)
