# 把专家判断反馈到工作流、上下文和评分器

- 整理时间 2026-12-18
- 模块 [11 跟进研究与 Harness 演进](README.md)
- 原文 [Human Judgment in the Agent Improvement Loop](https://blog.langchain.com/human-judgment-in-the-agent-improvement-loop/)
- 阅读入口 [原站当前页面](https://www.langchain.com/blog/human-judgment-in-the-agent-improvement-loop)

## 核心内容

- 文章以交易团队需要可靠市场信息为例，说明专家怎样指出数据、工具行为及工作方式应如何改变。
- 在开发期收集带证据的好坏样本并校准评估，在生产中挑选失败和边缘轨迹进行复核。让规则随业务经验更新。

## 实践

建立可复用的评审记录，包含期望、证据、建议修改层和确认人。将可靠的标准移入自动评估。

## 原文图表

![专家判断加入代理迭代循环](https://cdn.prod.website-files.com/65c81e88c254bb0f97633a71/69dce8f18d5f7e336d258f2c_agent-improvement-loop.png)

图源 [原图](https://cdn.prod.website-files.com/65c81e88c254bb0f97633a71/69dce8f18d5f7e336d258f2c_agent-improvement-loop.png) · [原文](https://www.langchain.com/blog/human-judgment-in-the-agent-improvement-loop)
