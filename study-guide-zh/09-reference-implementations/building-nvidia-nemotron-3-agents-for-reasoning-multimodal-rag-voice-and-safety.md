# 将多模态、语音和安全能力分配给不同组件

- 整理时间 2026-12-18
- 模块 [09 动手搭建与对照实现](README.md)
- 原文 [Building NVIDIA Nemotron 3 Agents for Reasoning, Multimodal RAG, Voice, and Safety](https://developer.nvidia.com/blog/building-nvidia-nemotron-3-agents-for-reasoning-multimodal-rag-voice-and-safety/)

## 核心内容

- NVIDIA 文章展示 Nemotron 系列如何覆盖多代理推理、内容安全、语音交互和多模态检索。各组件通过可组合的运行框架接入。
- 组件选择应看端到端延迟、事件流和输出验证。公开介绍中的模型参数及兼容性与当时版本相关。

## 实践

从一个文本或语音场景出发，先列出每阶段需要的输入、输出和时延预算，再决定如何组合。

## 原文图表

![语音代理组件的性能对照](https://developer-blogs.nvidia.com/wp-content/uploads/2026/03/image1-11.webp)

图源 [原图](https://developer-blogs.nvidia.com/wp-content/uploads/2026/03/image1-11.webp) · [原文](https://developer.nvidia.com/blog/building-nvidia-nemotron-3-agents-for-reasoning-multimodal-rag-voice-and-safety/)
