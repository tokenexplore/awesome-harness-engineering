# 把代理隔离策略落实到操作系统

- 整理时间 2026-12-18
- 模块 [05 权限、隔离与人工审批](README.md)
- 原文 [Practical Security Guidance for Sandboxing Agentic Workflows](https://developer.nvidia.com/blog/practical-security-guidance-for-sandboxing-agentic-workflows-and-managing-execution-risk/)

## 核心内容

- NVIDIA 指南按工作区写权限、凭据和配置保护、出站网络限制等列出系统层控制。间接提示注入风险使运行环境的强制规则尤其重要。
- 细分任务权限并记录异常。检查开发表面与生产环境、操作系统配置和外部工具之间的边界。

## 实践

采用文中原则做防守验收，逐项验证未授权网络、文件和凭据访问被拒绝。
