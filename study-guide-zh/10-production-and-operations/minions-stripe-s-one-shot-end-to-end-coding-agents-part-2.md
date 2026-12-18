# 用 Stripe Minions 看稳定的大规模后台编码

- 整理时间 2026-12-18
- 模块 [10 生产落地、运营与成本](README.md)
- 原文 [Minions: Stripe's one-shot, end-to-end coding agents—Part 2](https://stripe.dev/blog/minions-stripes-one-shot-end-to-end-coding-agents-part-2)

## 核心内容

- Minions 使用预热 Devbox、仓库规则和精选 MCP 工具。Blue­prints 将固定的确定性步骤与模型可自行决策的步骤连起来。
- 运行环境准备好依赖与系统权限。到达提交 PR 前有 lint、测试及反馈回路，团队仍用现有审核流程。

## 实践

从一类重复修复任务选模板，定义可修改范围、起始状态、自动验证和人工合并责任。
