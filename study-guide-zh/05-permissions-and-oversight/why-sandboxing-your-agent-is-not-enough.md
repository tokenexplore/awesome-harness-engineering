# 区分 Kubernetes 的隔离环境与上层运行时

- 整理时间 2026-12-18
- 模块 [05 权限、隔离与人工审批](README.md)
- 原文 [Why sandboxing your agent is not enough](https://www.cncf.io/blog/2026/07/07/why-sandboxing-your-agent-is-not-enough/)

## 核心内容

- CNCF 文章比较 agent-sandbox 提供的沙箱生命周期，和 agent-substrate 在代理执行环境、管理和集成方面的补充职责。
- 容器隔离、状态治理和应用接入属于不同层。kagent 示例展示可以叠加项目来覆盖完整运行链路。

## 实践

画出现有平台每层负责的资源与权限。只对缺失的职责增加组件，并验证故障时从哪里找状态。

## 原文图表

![kagent 集成的操作界面](https://www.cncf.io/wp-content/uploads/2026/06/image-7-2.jpg)

图源 [原图](https://www.cncf.io/wp-content/uploads/2026/06/image-7-2.jpg) · [原文](https://www.cncf.io/blog/2026/07/07/why-sandboxing-your-agent-is-not-enough/)
