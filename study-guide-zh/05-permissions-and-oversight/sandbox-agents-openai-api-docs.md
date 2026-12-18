# 在 OpenAI Agents SDK 中配置执行环境与产物

- 整理时间 2026-12-18
- 模块 [05 权限、隔离与人工审批](README.md)
- 原文 [Sandbox Agents \| OpenAI API Docs](https://developers.openai.com/api/docs/guides/agents/sandboxes)

## 核心内容

- 指南覆盖沙箱工作区、挂载、凭据、能力、技能和前端预览，解释应用自己运行 Harness 时怎样与不同沙箱后端配合。
- 挂载和输出决定数据可见范围，凭据可用受控通道提供。持续任务需保存可恢复状态，工具访问应随任务用途配置。

## 实践

用一次只写工作区的任务验证执行、产物取回和重开。检查未声明文件与未授权出站请求。

## 原文图表

![Harness 与沙箱算力分离](https://developers.openai.com/images/api/agents/harness_separate_from_compute.png)

图源 [原图](https://developers.openai.com/images/api/agents/harness_separate_from_compute.png) · [原文](https://developers.openai.com/api/docs/guides/agents/sandboxes)
