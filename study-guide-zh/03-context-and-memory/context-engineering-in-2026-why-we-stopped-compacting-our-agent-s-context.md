# 用实际教学任务比较缓存和压缩

- 整理时间 2026-12-18
- 模块 [03 上下文、压缩与持久记忆](README.md)
- 原文 [Context Engineering in 2026: Why We Stopped Compacting Our Agent's Context](https://www.louisbouchard.ai/context-engineering-2026/)

## 核心内容

- 作者在 AI 辅导产品中用真实轨迹、分级评分和门禁比较上下文策略。缓存命中高时，保持原会话前缀在其测试中可能比周期开新摘要便宜。
- 对重复、庞大的工具返回进行裁剪仍有收益。缓存命中率、会话长度、复用模式和质量要求会改变结论。

## 实践

从缓存读取率和流量形态开始测量，用实际对话对照质量、延迟与成本后再设压缩阈值。

## 原文图表

![AI 导师测试的会话记忆召回](https://www.louisbouchard.ai/media/posts/context-engineering-2026/memory-recall-results.webp)

图源 [原图](https://www.louisbouchard.ai/media/posts/context-engineering-2026/memory-recall-results.webp) · [原文](https://www.louisbouchard.ai/context-engineering-2026/)
