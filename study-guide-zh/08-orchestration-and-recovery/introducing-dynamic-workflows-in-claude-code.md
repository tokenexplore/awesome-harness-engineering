# 让 Claude Code 生成并执行动态工作流

- 整理时间 2026-12-18
- 模块 [08 编排、并行与耐久执行](README.md)
- 原文 [Introducing dynamic workflows in Claude Code](https://claude.com/blog/introducing-dynamic-workflows-in-claude-code)
- 阅读入口 [原站当前页面](https://claude.com/resources/articles/introducing-dynamic-workflows-in-claude-code)

## 核心内容

- 目标较大时，Claude 编写编排脚本，把可并行的部分分给独立代理。调度与并行规模由脚本显式表达，独立验证和汇总负责收口。
- 文章以 Bun 重写等早期案例说明动态工作流可以持续追踪依赖和执行结果。平台功能的可用性与版本有关。

## 实践

先确认任务可以切分且验收可分派。把并发和总预算写出来，并定义某分支失败后是补做、重规划还是暂停。

## 原文图表

![Claude Code 动态工作流](https://assets.claude.com/60506cfb5eb2692bedfbf445234d3958787966e5.png)

图源 [原图](https://assets.claude.com/60506cfb5eb2692bedfbf445234d3958787966e5.png) · [原文](https://claude.com/resources/articles/introducing-dynamic-workflows-in-claude-code)
