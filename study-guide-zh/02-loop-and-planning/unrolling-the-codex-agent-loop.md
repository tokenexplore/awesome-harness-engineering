# 用 Codex 看清一次 Agent 循环

- 整理时间 2026-12-18
- 模块 [02 循环、停止条件与任务规划](README.md)
- 原文 [Unrolling the Codex agent loop](https://openai.com/index/unrolling-the-codex-agent-loop/)

## 核心内容

- 运行时把系统和开发者指令、消息及工具定义组织成模型输入。模型产出工具调用后，由客户端执行，再将工具结果回填，直到模型给出终止输出。
- 文章追踪 Responses API 的消息项目、会话前缀复用和压缩。稳定前缀有利于缓存，过长历史则需要运行时提供更短的后续上下文。

## 实践

画出一轮工具调用的请求、执行、结果和下一次推理。给调用和结果匹配 ID，明确重试由哪一层负责。

## 原文图表

![模型、工具与反馈的基本循环](https://images.ctfassets.net/kftzwdyauwt9/6eFpyKRVVEF6nNnKv7Tp1o/557f226a1f0e9c704af62a5c842a3037/oai_Unrolling_the_Codex_agent_loop_Agent_loop_desktop-light.svg?w=3840&q=90)

图源 [原图](https://images.ctfassets.net/kftzwdyauwt9/6eFpyKRVVEF6nNnKv7Tp1o/557f226a1f0e9c704af62a5c842a3037/oai_Unrolling_the_Codex_agent_loop_Agent_loop_desktop-light.svg?w=3840&q=90) · [原文](https://openai.com/index/unrolling-the-codex-agent-loop/)
