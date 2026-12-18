# 在 OpenAI Agents SDK 中暂停并恢复待审批的动作

- 整理时间 2026-12-18
- 模块 [05 权限、隔离与人工审批](README.md)
- 原文 [OpenAI Agents SDK — Human-in-the-Loop](https://openai.github.io/openai-agents-python/human_in_the_loop/)

## 核心内容

- 工具声明是否需要审批，流程运行结果给出中断及待决工具动作。宿主向人展示动作，接到允许或拒绝后恢复该次运行。
- 长时间等待应在服务端持久化，审批与版本、工具参数和原运行关联。流式调用同样需要拿到有效状态。

## 实践

为允许、拒绝、过期和服务重启测试同一个高风险动作，确保拒绝和过期都留有明确结果。
