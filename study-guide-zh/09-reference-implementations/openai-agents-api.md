# 按运行控制权选择 OpenAI Agents 入口

- 整理时间 2026-12-18
- 模块 [09 动手搭建与对照实现](README.md)
- 原文 [OpenAI Agents API](https://developers.openai.com/api/docs/guides/agents)

## 核心内容

- 官方总览对照托管 Agents API 和在应用侧执行的 SDK 等选项，核心区别在于谁维护编排、状态和执行环境。
- 工具、技能、提示缓存及沙箱有各自的文档与支持范围。会话状态和治理由所选入口决定。

## 实践

先选择需要保留的控制责任及恢复要求，再用小任务验证，随后查实际入口的当前兼容性。
