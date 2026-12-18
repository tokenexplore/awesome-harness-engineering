# 从增强模型到工作流和自主代理

- 整理时间 2026-12-18
- 模块 [01 认识 Agent 与 Harness](README.md)
- 原文 [Building Effective Agents](https://www.anthropic.com/research/building-effective-agents)

## 核心内容

- Anthropic 用控制权区分两类系统。工作流把步骤和分支写进程序，代理让模型根据观察结果选择下一步。增强模型先接入检索、工具和记忆，再按任务复杂度组合。
- 链式提示支持逐段检查，路由把请求分给合适处理器，并行可拆分独立任务或投票。编排器可动态拆题，评价器可驱动迭代。

## 实践

先让一个简短流程工作，再用可测量的收益决定是否引入额外调用。给自治循环环境反馈、停止条件和人类介入点。原站提示 2024 年的工具生态已有变化，架构模式仍可作为入门。

## 原文图表

![可调用工具和检索的增强模型](https://assets.claude.com/bba3d0e7336751fea8440726d52709047334962d.png?w=2560&q=70&fm=webp&fit=max)

图源 [原图](https://assets.claude.com/bba3d0e7336751fea8440726d52709047334962d.png?w=2560&q=70&fm=webp&fit=max) · [原文](https://www.anthropic.com/research/building-effective-agents)

![编排器与工作代理](https://assets.claude.com/c8fc5373e187c2e37ab755fac1cf82b3bf366718.png?w=2560&q=70&fm=webp&fit=max)

图源 [原图](https://assets.claude.com/c8fc5373e187c2e37ab755fac1cf82b3bf366718.png?w=2560&q=70&fm=webp&fit=max) · [原文](https://www.anthropic.com/research/building-effective-agents)
