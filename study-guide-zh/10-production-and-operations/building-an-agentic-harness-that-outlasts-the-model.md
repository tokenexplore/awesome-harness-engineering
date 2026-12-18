# 让代码安全审查的证据跨模型复用

- 整理时间 2026-12-18
- 模块 [10 生产落地、运营与成本](README.md)
- 原文 [Building an Agentic Harness That Outlasts the Model](https://shopify.engineering/building-an-agentic-harness-that-outlasts-the-model)

## 核心内容

- Shopify 把代理的发现、独立验证、修复建议和验收拆成阶段，以可执行证据支撑防御性代码审查。测试和确定性处理提升相同问题的结果一致性。
- 模型可升级，运行轨迹、质量门禁和对真实变化的验证可以继续使用。文章也讨论减少重复调用与控制成本。

## 实践

选择已修复的历史问题测试审查流程，记录两个模型的可复核发现、误报和修复是否通过既有回归。
