# 用文件与网络隔离减少重复审批

- 整理时间 2026-12-18
- 模块 [05 权限、隔离与人工审批](README.md)
- 原文 [Making Claude Code safer with sandboxing](https://www.anthropic.com/engineering/claude-code-sandboxing)
- 阅读入口 [原站当前页面](https://www.anthropic.com/research/claude-code-sandboxing)

## 核心内容

- 文章从频繁的命令审批出发，展示如何用操作系统边界限制 Bash 子进程可以读写的路径和可访问的网络。云端执行另有隔离工作环境和凭据边界。
- 文件访问和网络访问同时影响风险。把允许的工作范围交给运行时执行，越界请求再交由审批处理。

## 实践

给一次正常任务和一次越界任务分别测试隔离效果。重点检查子进程以及凭据和网络是否继承了过宽能力。

## 原文图表

![文件和网络隔离架构](https://assets.claude.com/0d1c612947c798aef48e6ab4beb7e8544da9d41a.png?w=2560&q=70&fm=webp&fit=max)

图源 [原图](https://assets.claude.com/0d1c612947c798aef48e6ab4beb7e8544da9d41a.png?w=2560&q=70&fm=webp&fit=max) · [原文](https://www.anthropic.com/research/claude-code-sandboxing)
