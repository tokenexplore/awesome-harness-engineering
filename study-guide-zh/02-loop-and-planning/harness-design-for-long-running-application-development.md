# 给长时间应用开发分配规划、实现和评审角色

- 整理时间 2026-12-18
- 模块 [02 循环、停止条件与任务规划](README.md)
- 原文 [Harness design for long-running apps](https://www.anthropic.com/engineering/harness-design-long-running-apps)
- 阅读入口 [原站当前页面](https://www.anthropic.com/research/harness-design-long-running-apps)

## 核心内容

- 文章先解决前端设计难评分，再将经过测试的设计 rubric 扩展到全栈开发。规划者把宽泛要求变成规格，实现者交付功能，评价者用浏览器操作和检查行为。
- 团队尝试了清空上下文并从外部产物交接，以及把实现拆成 sprint。更强模型降低了强制切分的必要性，浏览器和评价反馈仍能揭露遗漏。

## 实践

把硬功能验收和主观设计评价分别写清楚。每次增加角色或环节都比较质量、耗时和 token 成本，并在模型升级时重新做消融测试。

## 原文图表

![完整 Harness 生成的应用界面](https://assets.claude.com/a8bef95425966495629095a5cb38bde4a8b13558.png?w=2560&q=70&fm=webp&fit=max)

图源 [原图](https://assets.claude.com/a8bef95425966495629095a5cb38bde4a8b13558.png?w=2560&q=70&fm=webp&fit=max) · [原文](https://www.anthropic.com/research/harness-design-long-running-apps)
