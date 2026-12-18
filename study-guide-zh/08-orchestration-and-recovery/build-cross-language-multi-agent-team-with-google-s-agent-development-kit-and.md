# 通过 A2A 协作 Python 与 Go 合规代理

- 整理时间 2026-12-18
- 模块 [08 编排、并行与耐久执行](README.md)
- 原文 [Build Cross-Language Multi-Agent Team with Google's Agent Development Kit and A2A](https://developers.googleblog.com/en/build-cross-language-multi-agent-team-with-google-agent-development-kit-and-a2a/)

## 核心内容

- 示例用 Python ADK 代理提取合同字段，由 Go 代理独立检查规则。Agent Card 宣告能力，统一任务和消息结构提供跨语言交接。
- 文章展示共享状态承载抽取结果及后续检查，最终由编排层聚合。需要同时处理发现、调用和任务进度。

## 实践

先固定两个实现之间的字段和错误协议，用缺失字段、审核超时和重复派发测试集成。

## 原文图表

![Python 与 Go 代理协作](https://storage.googleapis.com/gweb-developer-goog-blog-assets/images/diagram_1_2.original.png)

图源 [原图](https://storage.googleapis.com/gweb-developer-goog-blog-assets/images/diagram_1_2.original.png) · [原文](https://developers.googleblog.com/en/build-cross-language-multi-agent-team-with-google-agent-development-kit-and-a2a/)
