# 给 turn、目标、定时和主动循环配停止条件

- 整理时间 2026-12-18
- 模块 [02 循环、停止条件与任务规划](README.md)
- 原文 [Loop engineering: Getting started with loops](https://claude.com/blog/getting-started-with-loops)
- 阅读入口 [原站当前页面](https://claude.com/resources/articles/getting-started-with-loops)

## 核心内容

- 文章按触发机制和持续性区分普通交互、目标达成、定时执行、主动响应事件等循环。各自依赖可见的完成信号和运行时权限。
- 目标循环要能检查条件。时间循环需要定义频率和重启语义。主动循环还要决定哪些事件配得上动作和通知。

## 实践

先把轮询或事件触发与任务逻辑分开。写清每类执行何时成功、何时退出及什么时候向人报告。

## 原文图表

![循环工程原图](https://assets.claude.com/0c0fab39c03f3bef320d3a017d73ecd8592dd7b6.png)

图源 [原图](https://assets.claude.com/0c0fab39c03f3bef320d3a017d73ecd8592dd7b6.png) · [原文](https://claude.com/resources/articles/getting-started-with-loops)
