# 把人工确认作为 Dify 流程的可恢复节点

- 整理时间 2026-12-18
- 模块 [05 权限、隔离与人工审批](README.md)
- 原文 [1.13.0 - Human-in-the-Loop and Workflow Execution Upgrades · langgenius/dify · Discussion #32245](https://github.com/langgenius/dify/discussions/32245)

## 核心内容

- 发布说明中的 Human Input 节点可以暂停流程、发出审核表单，等待人修改、确认或选择后续路径。流程按响应或超时继续。
- 发布还涉及工作流执行基础设施。本文适合研究人工节点的状态与路由约定，实际功能按版本核对。

## 实践

为一个外部写动作加入批准、拒绝和超时路径，检查重启后仍能绑定原任务并且审批只生效一次。
