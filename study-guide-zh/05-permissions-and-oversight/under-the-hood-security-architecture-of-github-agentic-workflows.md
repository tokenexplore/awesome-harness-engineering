# 用双阶段输出机制保护 GitHub Actions

- 整理时间 2026-12-18
- 模块 [05 权限、隔离与人工审批](README.md)
- 原文 [Under the Hood: Security Architecture of GitHub Agentic Workflows](https://github.blog/ai-and-ml/generative-ai/under-the-hood-security-architecture-of-github-agentic-workflows/)
- 阅读入口 [原站当前页面](https://blog.github.com/ai-and-ml/generative-ai/under-the-hood-security-architecture-of-github-agentic-workflows/)

## 核心内容

- GitHub 将会读到仓库内容的代理作业与高权限写入作业隔开。代理提出安全输出，独立可信步骤按 schema 验证后再执行。
- 避免把高权 token 暴露给模型，限制网络和输出形状，并记录运行和外部写入。

## 实践

为自动提草稿 PR 做测试，确认代理可提交提议，超范围输出无法进入真正写入阶段。

## 原文图表

![从代理提议到可信写入](https://blog.github.com/wp-content/uploads/2026/03/image3.jpg)

图源 [原图](https://blog.github.com/wp-content/uploads/2026/03/image3.jpg) · [原文](https://blog.github.com/ai-and-ml/generative-ai/under-the-hood-security-architecture-of-github-agentic-workflows/)
