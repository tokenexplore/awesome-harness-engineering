# 把仓库建成 Codex 能理解并验证的工作环境

- 整理时间 2026-12-18
- 模块 [01 认识 Agent 与 Harness](README.md)
- 原文 [Harness engineering: leveraging Codex in an agent-first world](https://openai.com/index/harness-engineering/)

## 核心内容

- OpenAI 团队从空仓库开始构建内部产品。工程师把时间转向说明意图、建设反馈接口、划分架构边界和处理随代码产量积累的偏差。
- 短 AGENTS.md 导向仓库内的设计、规格和执行计划。代理通过浏览器、日志、指标检查实际行为，结构依赖和代码规则通过 lint 与 CI 守住，文档和代码漂移由周期任务清理。

## 实践

先整理一条从任务到代码、从代码到验收证据的可发现路径。把重复的审阅意见写成能失败的检查，并让报错指向修复办法。

## 原文图表

![Codex 通过 Chrome DevTools MCP 验证实际界面](https://images.ctfassets.net/kftzwdyauwt9/1Gu58eNlqDEuITmbqJDmq9/1e2e62f7e15fb16d2da0da5407240564/fig_1__codex_drives_the_app_.png?w=3840&q=90&fm=webp)

图源 [原图](https://images.ctfassets.net/kftzwdyauwt9/1Gu58eNlqDEuITmbqJDmq9/1e2e62f7e15fb16d2da0da5407240564/fig_1__codex_drives_the_app_.png?w=3840&q=90&fm=webp) · [原文](https://openai.com/index/harness-engineering/)

![代理可见的仓库知识边界](https://images.ctfassets.net/kftzwdyauwt9/7uWHsJIC6o3uQPsnQ2Avz9/8be3e321892054bd215afb2b250a176a/OAI_Harness_engineering_The_limits_of_agent_knowledge_desktop-light.png?w=3840&q=90&fm=webp)

图源 [原图](https://images.ctfassets.net/kftzwdyauwt9/7uWHsJIC6o3uQPsnQ2Avz9/8be3e321892054bd215afb2b250a176a/OAI_Harness_engineering_The_limits_of_agent_knowledge_desktop-light.png?w=3840&q=90&fm=webp) · [原文](https://openai.com/index/harness-engineering/)
