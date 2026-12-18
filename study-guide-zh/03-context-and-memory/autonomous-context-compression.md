# 让模型在合适的阶段主动压缩上下文

- 整理时间 2026-12-18
- 模块 [03 上下文、压缩与持久记忆](README.md)
- 原文 [Autonomous Context Compression](https://blog.langchain.com/autonomous-context-compression/)
- 阅读入口 [原站当前页面](https://www.langchain.com/blog/autonomous-context-compression)

## 核心内容

- Deep Agents 提供显式工具，使模型在完成一段搜索或子任务后提出压缩。运行时把更早的消息转换为包含进度和剩余问题的摘要。
- 基于模型的时机判断可以比固定阈值更贴合阶段，硬预算仍可兜底。过早压缩会增加调用成本并丢掉近距离有用的细节。

## 实践

对阶段触发和阈值触发使用同一长任务，检查成本、丢失信息和最终成功率。

## 原文图表

![Deep Agents 自主压缩](https://cdn.prod.website-files.com/65c81e88c254bb0f97633a71/69cba9a7649e3ebd9d1326b4_image-3.png)

图源 [原图](https://cdn.prod.website-files.com/65c81e88c254bb0f97633a71/69cba9a7649e3ebd9d1326b4_image-3.png) · [原文](https://www.langchain.com/blog/autonomous-context-compression)
