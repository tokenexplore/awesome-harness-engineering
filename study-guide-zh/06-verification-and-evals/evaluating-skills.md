# 分别测试技能触发、执行和产物

- 整理时间 2026-12-18
- 模块 [06 验收、评估与回归](README.md)
- 原文 [Evaluating Skills](https://blog.langchain.com/evaluating-skills/)
- 阅读入口 [原站当前页面](https://www.langchain.com/blog/evaluating-skills)

## 核心内容

- LangChain 用干净环境、明确任务、自动指标和人工或模型判断评估技能。可以比较同一 Harness 有无技能的表现。
- 任务配置、依赖和评估条件需要版本化，真实产物和过程轨迹共同解释结果。

## 实践

取一个技能建对照实验，测模型有没有选对技能、动作是否符合规则，以及最后产物是否可用。

## 原文图表

![技能评估流程图](https://cdn.prod.website-files.com/65c81e88c254bb0f97633a71/69cfb6d32795415db868cddf_69cfb23f9d2aa9ed9c6228c8_69cfa3fbb101f6a5628d97b5_69cba9c337082f0531073b74_skill_trace.png)

图源 [原图](https://cdn.prod.website-files.com/65c81e88c254bb0f97633a71/69cfb6d32795415db868cddf_69cfb23f9d2aa9ed9c6228c8_69cfa3fbb101f6a5628d97b5_69cba9c337082f0531073b74_skill_trace.png) · [原文](https://www.langchain.com/blog/evaluating-skills)
