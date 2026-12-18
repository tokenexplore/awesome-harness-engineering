# 拆解企业内部编码代理 Open SWE

- 整理时间 2026-12-18
- 模块 [10 生产落地、运营与成本](README.md)
- 原文 [Open SWE: An Open-Source Framework for Internal Coding Agents](https://blog.langchain.com/open-swe-an-open-source-framework-for-internal-coding-agents/)
- 阅读入口 [原站当前页面](https://www.langchain.com/blog/open-swe-an-open-source-framework-for-internal-coding-agents)

## 核心内容

- 文章从 Stripe 等实践归纳隔离工作区、精选工具、仓库说明、子代理、独立中间件和 PR 反馈，并把这些模式落实到 Deep Agents 上的 Open SWE。
- 入口可接任务系统或团队聊天。环境和工具提供真实执行，平台负责审计、验收与协作。

## 实践

采用相同模式前先列出要读取的任务材料、环境准备和 PR 门禁。手工复核一次 PR 并追查调用证据。
