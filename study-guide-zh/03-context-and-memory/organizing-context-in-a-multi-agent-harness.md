# 按任务选择隔离或分叉的子代理上下文

- 整理时间 2026-12-18
- 模块 [03 上下文、压缩与持久记忆](README.md)
- 原文 [Organizing Context in a Multi-Agent Harness](https://www.langchain.com/blog/organizing-context-in-a-multi-agent-harness)

## 核心内容

- 隔离模式从目标与必要输入开始，减少噪声和偏见。分叉模式继承父级会话，适合延续既有工作或用已有交互提取记忆。
- 验证者适合独立接收规格与产物。延续工作的 worker 常需继承背景。调查者和记忆代理需要分别约定回传数据。

## 实践

定义交接字段，优先传可定位的证据与结果。用一个验证用例比较继承原实现推理和独立启动的结果。

## 原文图表

![子代理上下文的传递方式](https://cdn.prod.website-files.com/65c81e88c254bb0f97633a71/6a9f9ebb18c02828b5e69194_image.png)

图源 [原图](https://cdn.prod.website-files.com/65c81e88c254bb0f97633a71/6a9f9ebb18c02828b5e69194_image.png) · [原文](https://www.langchain.com/blog/organizing-context-in-a-multi-agent-harness)
