# 用 LangGraph Interrupt 暂停、审阅并继续

- 整理时间 2026-12-18
- 模块 [05 权限、隔离与人工审批](README.md)
- 原文 [Interrupts - Docs by LangChain](https://langchain-ai.github.io/langgraph/concepts/human_in_the_loop/)
- 阅读入口 [原站当前页面](https://docs.langchain.com/oss/python/langgraph/interrupts)

## 核心内容

- interrupt 将提示与必要信息返回宿主，通过 checkpointer 保存状态。人确认或编辑以后，用同一 thread_id 和 Command 恢复工作。
- 恢复会从相应节点重新执行，放在 interrupt 之前的副作用需要保证幂等。并行中断要把回应与原 ID 匹配。

## 实践

用一个持久化检查点做批准和拒绝，重启应用后再继续。检查重复回复不会触发第二次写入。
