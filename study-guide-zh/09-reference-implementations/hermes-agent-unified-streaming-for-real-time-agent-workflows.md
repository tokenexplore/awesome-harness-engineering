# 让 Hermes 用户在运行中看见反馈

- 整理时间 2026-12-18
- 模块 [09 动手搭建与对照实现](README.md)
- 原文 [Hermes Agent: Unified Streaming for Real-Time Agent Workflows](https://juliangoldie.com/hermes-agent-unified-streaming/)

## 核心内容

- 第三方文章围绕统一流式事件讨论同步展示文字、工具进度和多种客户端的反馈。长任务可更早暴露等待和执行阶段。
- 实现需要可靠关联输出与本次工具动作，并在连接不稳时标记状态。文中功能介绍的版本以项目发布记录为准。

## 实践

为一次含耗时工具调用的对话绘制事件时间线，检查前端断线后仍能确定正在执行、失败或已完成。

## 原文图表

![工具反馈与会话时限示例](https://juliangoldie.com/wp-content/plugins/contextual-related-posts/default.png)

图源 [原图](https://juliangoldie.com/wp-content/plugins/contextual-related-posts/default.png) · [原文](https://juliangoldie.com/hermes-agent-unified-streaming/)
