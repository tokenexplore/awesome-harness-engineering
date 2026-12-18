# 在 Claude 请求里配置和保留扩展思考

- 整理时间 2026-12-18
- 模块 [02 循环、停止条件与任务规划](README.md)
- 原文 [Extended Thinking — Claude API Docs](https://docs.anthropic.com/en/docs/build-with-claude/extended-thinking)
- 阅读入口 [原站当前页面](https://platform.claude.com/docs/en/build-with-claude/extended-thinking)

## 核心内容

- 文档区分固定 budget_tokens 与支持模型的自适应思考，展示返回的 thinking、摘要和文本块，以及这些块如何在工具轮次中继续传递。
- 思考预算受模型和请求参数约束。流式响应、工具调用和缓存场景都依赖正确地保留消息块边界。

## 实践

按目标模型的兼容表选择配置，记录实际用量与结果。把保留思考块的行为写进会话恢复测试。
