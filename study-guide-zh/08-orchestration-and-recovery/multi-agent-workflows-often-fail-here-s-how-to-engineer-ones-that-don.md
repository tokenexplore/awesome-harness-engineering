# 把多代理交接变成带类型的契约

- 整理时间 2026-12-18
- 模块 [08 编排、并行与耐久执行](README.md)
- 原文 [Multi-Agent Workflows Often Fail. Here's How to Engineer Ones That Don't.](https://github.blog/ai-and-ml/generative-ai/multi-agent-workflows-often-fail-heres-how-to-engineer-ones-that-dont/)
- 阅读入口 [原站当前页面](https://blog.github.com/ai-and-ml/generative-ai/multi-agent-workflows-often-fail-heres-how-to-engineer-ones-that-dont/)

## 核心内容

- 文章强调代理之间交换的数据形状、动作范围与共享状态会带来新的失效点。用类型定义载荷，用动作 schema 表达什么操作可做，用稳定接口连接能力。
- 可靠的协调要求每步明确输入、输出以及可观察的成功或失败。MCP 统一工具交互接口，业务授权仍由宿主执行。

## 实践

先为一次交接定义必填项和失败返回，模拟上游遗漏字段与重复派发，确认下游能停止并给出原因。
