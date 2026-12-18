# 将 Claude 的批准请求与澄清问题交给用户

- 整理时间 2026-12-18
- 模块 [05 权限、隔离与人工审批](README.md)
- 原文 [Claude Agent SDK — Handle Approvals and User Input](https://platform.claude.com/docs/en/agent-sdk/user-input)
- 阅读入口 [原站当前页面](https://code.claude.com/docs/en/agent-sdk/user-input)

## 核心内容

- SDK 文档用工具权限回调接收操作参数并反馈允许或拒绝，用用户输入工具呈现带选项或自由文本的问题。
- 用户批准某个动作和补齐业务信息是不同交互。流式模式的持续、并行和回调行为受 SDK 版本限制。

## 实践

做一个最小界面，把工具、数据范围、影响和暂停原因显示给用户，并为超时和拒绝提供可恢复状态。
