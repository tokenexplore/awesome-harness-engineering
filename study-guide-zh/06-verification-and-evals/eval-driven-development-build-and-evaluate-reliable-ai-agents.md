# 把真实对话和已知坏对话放进评估开发循环

- 整理时间 2026-12-18
- 模块 [06 验收、评估与回归](README.md)
- 原文 [Eval-Driven Development: Build and Evaluate Reliable AI Agents](https://developers.redhat.com/articles/2026/03/23/eval-driven-development-build-evaluate-ai-agents)

## 核心内容

- Red Hat 用示例对话先做人工验证，再用 DeepEval 自动衡量系统。可由生成器扩展用例，同时加入确知失败的对话校准评分。
- 每段对话可分别观察意图、答案、工作流和安全行为，自动生成也需要检查真实性和生成成本。

## 实践

为一条多轮对话存输入、参考行为、检查和已知坏结果。把评估推入 CI 前验证其可重复。

## 原文图表

![对话评价的多种指标](https://developers.redhat.com/sites/default/files/styles/article_floated/public/image3_128.png?itok=wi8nX5VR)

图源 [原图](https://developers.redhat.com/sites/default/files/styles/article_floated/public/image3_128.png?itok=wi8nX5VR) · [原文](https://developers.redhat.com/articles/2026/03/23/eval-driven-development-build-evaluate-ai-agents)
