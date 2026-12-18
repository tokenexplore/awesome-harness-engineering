# 从代理能力反推 Harness 原语

- 整理时间 2026-12-18
- 模块 [01 认识 Agent 与 Harness](README.md)
- 原文 [The Anatomy of an Agent Harness](https://blog.langchain.com/the-anatomy-of-an-agent-harness/)
- 阅读入口 [原站当前页面](https://www.langchain.com/blog/the-anatomy-of-an-agent-harness)

## 核心内容

- 文章从模型缺少的能力推导文件系统、通用代码执行、沙箱、记忆检索、上下文管理及长时间运行。文件兼顾持久状态、交接和按需加载。
- 可运行的环境让代理观察并验证结果。规划和上下文压缩支撑延续工作。模型训练用过的接口也会塑造它对特定 Harness 的适应程度。

## 实践

从一个预期行为倒推所需工具和状态，明确何时用文件、何时调用模型，以及谁负责验证。
