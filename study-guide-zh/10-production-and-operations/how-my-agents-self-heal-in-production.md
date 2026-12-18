# 从部署后的异常触发诊断和修复提议

- 整理时间 2026-12-18
- 模块 [10 生产落地、运营与成本](README.md)
- 原文 [How My Agents Self-Heal in Production](https://blog.langchain.com/production-agents-self-heal/)
- 阅读入口 [原站当前页面](https://www.langchain.com/blog/how-my-agents-self-heal-in-production)

## 核心内容

- 作者用 CI 捕捉构建失败，监控部署后的异常计数，并用 Poisson 检查判断波动是否值得处理。分诊代理收集证据，Open SWE 可提交修复 PR。
- 因果判断、低频异常和归组是难点。系统持续收集历史基线并把修复留在评审流程。

## 实践

为一个可回放的部署故障测试异常、分诊证据和 PR 上的验收。避免未确认的告警触发外部执行。

## 原文图表

![自动发现部署回归并提修复的流程](https://cdn.prod.website-files.com/65c81e88c254bb0f97633a71/69d77b988a0b947a48e8de49_self-healing-flow.png)

图源 [原图](https://cdn.prod.website-files.com/65c81e88c254bb0f97633a71/69d77b988a0b947a48e8de49_self-healing-flow.png) · [原文](https://www.langchain.com/blog/how-my-agents-self-heal-in-production)
