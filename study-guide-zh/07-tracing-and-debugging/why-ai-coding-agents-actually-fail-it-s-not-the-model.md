# 从约四千条失败中区分提示冲突与难任务

- 整理时间 2026-12-18
- 模块 [07 追踪、调试与故障归因](README.md)
- 原文 [Why AI Coding Agents Actually Fail (It's Not the Model)](https://www.faros.ai/blog/why-do-ai-coding-agents-fail)

## 核心内容

- Faros 用每任务的二元 rubric 衡量六种模型在真实工程任务上的代理行为，再聚类失败。常见失误来自指令冲突，也有流程粗糙、工具使用和能力问题。
- 升级模型可以消除部分模型特有问题。对所有模型都难的任务与 Harness 中可复现的错误需分别处理。

## 实践

先重放相同任务并清理一处冲突规则，比较同错误在不同模型是否消失。记录 rubric 和样本范围。

## 原文图表

![按评估维度比较各模型的失误](https://cdn.prod.website-files.com/695be6d603b11be779b0b9b2/6a85e829bdcc182b466ea0e0_Screenshot%202026-08-19%20at%2010.29.54%E2%80%AFAM.webp)

图源 [原图](https://cdn.prod.website-files.com/695be6d603b11be779b0b9b2/6a85e829bdcc182b466ea0e0_Screenshot%202026-08-19%20at%2010.29.54%E2%80%AFAM.webp) · [原文](https://www.faros.ai/blog/why-do-ai-coding-agents-fail)
