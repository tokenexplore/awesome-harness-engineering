# 在 GitHub Actions 中用受约束的代理工作流

- 整理时间 2026-12-18
- 模块 [09 动手搭建与对照实现](README.md)
- 原文 [GitHub Agentic Workflows are now in technical preview](https://github.blog/changelog/2026-02-13-github-agentic-workflows-are-now-in-technical-preview/)
- 阅读入口 [原站当前页面](https://blog.github.com/changelog/2026-02-13-github-agentic-workflows-are-now-in-technical-preview/)
- 版本说明 技术预览期公告。

## 核心内容

- 技术预览将仓库自动化任务写为 Markdown，编译成 GitHub Actions 工作流。代理可在事件触发后做需要判断的仓库工作。
- 预览版本重视最小权限和受检查的输出。开放能力、支持命令及默认配置会随发布变化。

## 实践

先部署到测试仓库，记录触发、只读查询、生成草稿及放行真正写入的策略。
