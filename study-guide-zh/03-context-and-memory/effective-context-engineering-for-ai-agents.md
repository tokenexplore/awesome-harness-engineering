# 把上下文当作有限的工作记忆

- 整理时间 2026-12-18
- 模块 [03 上下文、压缩与持久记忆](README.md)
- 原文 [Effective Context Engineering for AI Agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)
- 阅读入口 [原站当前页面](https://www.anthropic.com/research/effective-context-engineering-for-ai-agents)

## 核心内容

- 上下文涵盖系统提示、工具、消息、检索结果和环境状态。随着 token 增加，模型定位重点的能力可能下降，选入信息比堆入信息更重要。
- 建议用简洁明确的指令、少而清楚的工具和代表性例子。混合预先检索与按需打开资料。长任务可用压缩、结构化笔记和子代理隔离。

## 实践

测一次长对话中信息的可恢复性，把大输出存外部并只传索引或摘要。保留约束、已证实事实和下一步。

## 原文图表

![从写提示到持续选择上下文](https://assets.claude.com/40cb719b19a16e6b505519933a19250177f25bb8.png?w=2560&q=70&fm=webp&fit=max)

图源 [原图](https://assets.claude.com/40cb719b19a16e6b505519933a19250177f25bb8.png?w=2560&q=70&fm=webp&fit=max) · [原文](https://www.anthropic.com/research/effective-context-engineering-for-ai-agents)
