# 了解 AutoGen 0.2 的人工输入模式

- 整理时间 2026-12-18
- 模块 [05 权限、隔离与人工审批](README.md)
- 原文 [Allowing Human Feedback in Agents](https://microsoft.github.io/autogen/0.2/docs/tutorial/human-in-the-loop/)
- 版本说明 AutoGen 0.2 接口。

## 核心内容

- 旧版文档通过 ConversableAgent 说明 NEVER、ALWAYS 和 TERMINATE 三种模式，以及终止条件和自动回复计数。
- 这些模式决定什么时候暂停向人询问。0.2 的接口有版本范围，仍可用于理解审批和终止语义。

## 实践

用示例对话分别模拟每轮询问和仅终止时询问。在当前系统核对相应 API。

## 原文图表

![AutoGen 0.2 的人工输入流程](https://microsoft.github.io/autogen/0.2/assets/images/human-in-the-loop-56dc002683ab4481042ffd3d346d1759.png)

图源 [原图](https://microsoft.github.io/autogen/0.2/assets/images/human-in-the-loop-56dc002683ab4481042ffd3d346d1759.png) · [原文](https://microsoft.github.io/autogen/0.2/docs/tutorial/human-in-the-loop/)
