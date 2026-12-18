# 把会话、推理循环与沙箱拆成独立服务

- 整理时间 2026-12-18
- 模块 [10 生产落地、运营与成本](README.md)
- 原文 [Scaling Managed Agents: Decoupling the Brain from the Hands](https://www.anthropic.com/engineering/managed-agents)
- 阅读入口 [原站当前页面](https://www.anthropic.com/research/managed-agents)

## 核心内容

- Anthropic 从每会话绑定一个容器转向把持久会话、运行控制与工具执行分离。沙箱处理实际动作，可按需复用或更换。
- 会话是可恢复的事实记录，上下文窗口是从中构造给模型的一份视图。解耦后可共享或并行调度算力，并独立处理隔离与生命周期。

## 实践

准备用于恢复的持久事件和执行环境快照。测试任一组件重启后仍能找回待完成的工具调用与产物。

## 原文图表

![托管代理的运行架构](https://assets.claude.com/7e932a72d45541a6a8a7585181f10efbf018d5c8.png?w=2560&q=70&fm=webp&fit=max)

图源 [原图](https://assets.claude.com/7e932a72d45541a6a8a7585181f10efbf018d5c8.png?w=2560&q=70&fm=webp&fit=max) · [原文](https://www.anthropic.com/research/managed-agents)
