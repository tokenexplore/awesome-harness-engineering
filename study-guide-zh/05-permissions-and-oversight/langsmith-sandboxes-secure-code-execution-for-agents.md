# 了解 LangSmith 托管沙箱的运行模型

- 整理时间 2026-12-18
- 模块 [05 权限、隔离与人工审批](README.md)
- 原文 [LangSmith Sandboxes: Secure Code Execution for Agents](https://blog.langchain.com/introducing-langsmith-sandboxes-secure-code-execution-for-agents/)
- 阅读入口 [原站当前页面](https://www.langchain.com/blog/introducing-langsmith-sandboxes-secure-code-execution-for-agents)

## 核心内容

- 发布文章介绍可配置镜像、隔离的代码执行、文件与网络治理，以及 SDK 和代理运行时的连接。
- 平台可把工具动作放在独立沙箱，控制台或 SDK 可管理生命周期。执行边界、凭据和区域条件要从具体配置查。

## 实践

验证一次从创建环境到取回产物及清理的完整流程，确认进程和环境终止后仍能取得必要证据。
