# 把 Claude Code 的执行能力嵌入自己的应用

- 整理时间 2026-12-18
- 模块 [09 动手搭建与对照实现](README.md)
- 原文 [Claude Agent SDK](https://platform.claude.com/docs/en/agent-sdk/overview)
- 阅读入口 [原站当前页面](https://code.claude.com/docs/en/agent-sdk/overview)

## 核心内容

- Agent SDK 总览说明 Python 和 TypeScript 包在应用控制的进程里运行 Claude Code，提供工具、权限与会话相关能力。
- 文档对比 SDK、CLI、应用和底层 API 的使用边界。应用保有环境、身份和用户交互的控制权。

## 实践

用 SDK 跑一个只读工作区任务，然后依次查权限配置、交互和部署章节。
