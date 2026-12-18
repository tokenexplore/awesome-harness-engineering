# 把工具当作面向代理的交互接口

- 整理时间 2026-12-18
- 模块 [04 工具、Skills 与通信协议](README.md)
- 原文 [Writing effective tools for AI agents](https://www.anthropic.com/engineering/writing-tools-for-agents)
- 阅读入口 [原站当前页面](https://www.anthropic.com/research/writing-tools-for-agents)

## 核心内容

- 文章以原型、真实任务评估和轨迹分析迭代工具。工具应直接解决一个目标，名称、参数和例子帮助模型在可选工具之间决策。
- 优先返回可辨识、可检索的字段及有意义的错误。支持过滤、分页和不同详细程度，避免让成页的内部 ID 和低价值元数据占据上下文。

## 实践

为一个常用工具建一组真实任务。观察错调用、重试、token 和完成率，再决定合并接口、改描述还是改响应。

## 原文图表

![用真实任务评估工具](https://assets.claude.com/50174ea4fc501866625b411b73d490f84059560c.png?w=2560&q=70&fm=webp&fit=max)

图源 [原图](https://assets.claude.com/50174ea4fc501866625b411b73d490f84059560c.png?w=2560&q=70&fm=webp&fit=max) · [原文](https://www.anthropic.com/research/writing-tools-for-agents)
