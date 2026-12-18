# 在循环中间件统一插入可复用行为

- 整理时间 2026-12-18
- 模块 [02 循环、停止条件与任务规划](README.md)
- 原文 [How Middleware Lets You Customize Your Agent Harness](https://blog.langchain.com/how-middleware-lets-you-customize-your-agent-harness/)
- 阅读入口 [原站当前页面](https://www.langchain.com/blog/how-middleware-lets-you-customize-your-agent-harness)

## 核心内容

- 中间件在代理循环已有的节点上处理任务状态、动态提示、工具包装和模型调用。组合行为可以复用，同时仍保留业务代码对工作流的控制。
- 不同 Hook 适用于模型或工具调用前后，以及包裹调用本身。上下文裁剪、审批、重试和遥测适合从重复业务代码移到生命周期层。

## 实践

给中间件定义执行顺序和可变更的字段。用一个小场景检查当策略、遥测和异常处理同时生效的结果。

## 原文图表

![中间件插入运行循环的方式](https://cdn.prod.website-files.com/65c81e88c254bb0f97633a71/69cb92b5ec0262e781f84946_middleware.png)

图源 [原图](https://cdn.prod.website-files.com/65c81e88c254bb0f97633a71/69cb92b5ec0262e781f84946_middleware.png) · [原文](https://www.langchain.com/blog/how-middleware-lets-you-customize-your-agent-harness)
