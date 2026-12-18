# 把 MCP 注解读作风险提示

- 整理时间 2026-12-18
- 模块 [05 权限、隔离与人工审批](README.md)
- 原文 [Tool Annotations as Risk Vocabulary](https://blog.modelcontextprotocol.io/posts/2026-03-16-tool-annotations/)

## 核心内容

- readOnly、destructive、idempotent、openWorld 等注解为客户端提供行为词汇，也可支持 UI 提示或审计。危险往往来自工具、数据与外部连通性的组合。
- 工具服务器声明只是一个输入。执行许可应由宿主的信任策略、用户授权和实测行为共同决定。

## 实践

对已部署工具建立独立访问策略，再用注解丰富审批提示，测试同一工具在不同连接组合下的边界。
