# 在代理运行之外验证每个敏感写入

- 整理时间 2026-12-18
- 模块 [05 权限、隔离与人工审批](README.md)
- 原文 [Build zero-trust AI agents with Google's Agent Development Kit](https://developers.googleblog.com/build-zero-trust-ai-agents-with-googles-agent-development-kit/)

## 核心内容

- Google 以退款支持代理说明零信任设计。工具与执行端可结合隔离、短期授权和可审计签名，确保请求符合身份、参数和政策。
- 高影响请求的准备、批准与执行应有可分辨的边界。运行时检查与目标系统的授权共同限制写入。

## 实践

用模拟退款请求验证额度、身份、审批和审计关联，再测试无效或过期批准被拒绝。

## 原文图表

![带权限边界的代理应用](https://storage.googleapis.com/gweb-developer-goog-blog-assets/images/zero-trust-agents_app.original.png)

图源 [原图](https://storage.googleapis.com/gweb-developer-goog-blog-assets/images/zero-trust-agents_app.original.png) · [原文](https://developers.googleblog.com/build-zero-trust-ai-agents-with-googles-agent-development-kit/)
