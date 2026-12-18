# 用人工审核的知识库给多个代理共享记忆

- 整理时间 2026-12-18
- 模块 [03 上下文、压缩与持久记忆](README.md)
- 原文 [One Brain, Many Agents](https://mm7382.github.io/pec-ai-agent-training/journal-one-brain-many-agents-deep-dive.html)

## 核心内容

- 作者让多个代理读同一份用户拥有的知识库，结合向量和关键词检索。代理可以提出候选记忆，只有人工审过才进入可读的正式内容。
- 文章记录了四个月的个人场景。混合检索可找回专有词和近义描述，来源约束和明确无答案能减少凭空补全。

## 实践

为一条共享记忆写候选、来源和审核记录。修改源事实后验证检索与问答是否反映更新。

## 原文图表

![跨代理共用的经审核知识库](https://mm7382.github.io/pec-ai-agent-training/assets/journal/one-brain-many-agents.webp)

图源 [原图](https://mm7382.github.io/pec-ai-agent-training/assets/journal/one-brain-many-agents.webp) · [原文](https://mm7382.github.io/pec-ai-agent-training/journal-one-brain-many-agents-deep-dive.html)
