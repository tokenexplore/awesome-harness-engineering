# 在新版 OpenAI Agents SDK 中运行受控的长任务

- 整理时间 2026-12-18
- 模块 [09 动手搭建与对照实现](README.md)
- 原文 [The next evolution of the Agents SDK](https://openai.com/index/the-next-evolution-of-the-agents-sdk/)

## 核心内容

- 新版 SDK 为代理提供原生沙箱工具，让模型检查文件、运行任务和生成产物。运行清单记录环境所需内容，应用设置执行范围。
- 文章把 Agent loop 与执行计算环境分开，讨论安全、持久化、可扩展性及可替换的沙箱后端。

## 实践

先用零副作用任务验证环境初始化、可见文件范围、产物回传与恢复。再按当前 SDK 版确认能力和后端兼容性。

## 原文图表

![SDK 与沙箱执行环境的编排](https://images.ctfassets.net/kftzwdyauwt9/0CDmKna4q9MihFzOSA6x/1d84c545399ba4487a404beee8864ff3/AgentSDK_HarnessSeparate-LightMode-500px__1_.svg?w=3840&q=90)

图源 [原图](https://images.ctfassets.net/kftzwdyauwt9/0CDmKna4q9MihFzOSA6x/1d84c545399ba4487a404beee8864ff3/AgentSDK_HarnessSeparate-LightMode-500px__1_.svg?w=3840&q=90) · [原文](https://openai.com/index/the-next-evolution-of-the-agents-sdk/)
