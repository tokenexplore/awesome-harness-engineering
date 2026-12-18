# 在代理、检索与工具之间传递 Trace Context

- 整理时间 2026-12-18
- 模块 [07 追踪、调试与故障归因](README.md)
- 原文 [Distributed Tracing for Agentic Workflows with OpenTelemetry](https://developers.redhat.com/articles/2026/04/06/distributed-tracing-agentic-workflows-opentelemetry)

## 核心内容

- 文章以多代理 quickstart 展示 OpenTelemetry span 如何穿过路由、专门代理、数据检索和 MCP。可从一个 trace 看到各服务关系。
- 自动和手工埋点需要共享上下文，远端传输必须转发适用标识。生产记录还要限制敏感输入。

## 实践

让一次请求跨两个服务后出错，检查 parent span、工具名称、持续时间和有界的错误信息能否闭环。

## 原文图表

![跨组件调用链的追踪](https://developers.redhat.com/sites/default/files/styles/article_floated/public/tracing-schema.png?itok=tBA4ycQD)

图源 [原图](https://developers.redhat.com/sites/default/files/styles/article_floated/public/tracing-schema.png?itok=tBA4ycQD) · [原文](https://developers.redhat.com/articles/2026/04/06/distributed-tracing-agentic-workflows-opentelemetry)
