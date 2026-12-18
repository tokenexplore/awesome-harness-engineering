# 为会调用工具的代理建立评估体系

- 整理时间 2026-12-18
- 模块 [06 验收、评估与回归](README.md)
- 原文 [Demystifying evals for AI agents](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents)
- 阅读入口 [原站当前页面](https://www.anthropic.com/research/demystifying-evals-for-ai-agents)

## 核心内容

- 把任务、重复 trial、运行轨迹、真实环境结果和 grader 分开。用户看到的回答可以与实际工作区、数据库或工具状态不同，评估应检查目标状态。
- 代码评分适于精确可执行条件，模型评分适于需要判断的输出，人类评分适于校准和复核。能力集衡量还在进步的任务，回归集守住已经可靠的能力。

## 实践

从真实失败收集约二十到五十个任务，固定环境，验证评分器能区分好坏。区分多试一次的 pass@k 与每次都成功的 pass^k。

## 原文图表

![代理评估的构成](https://assets.claude.com/0205b36f9639fc27f2f6566f73cb56b06f59d555.png?w=2560&q=70&fm=webp&fit=max)

图源 [原图](https://assets.claude.com/0205b36f9639fc27f2f6566f73cb56b06f59d555.png?w=2560&q=70&fm=webp&fit=max) · [原文](https://www.anthropic.com/research/demystifying-evals-for-ai-agents)

![随着试验次数增长，两个成功率指标的变化](https://assets.claude.com/3ddac5be07a0773922ec9df06afec55922f8194a.png?w=2560&q=70&fm=webp&fit=max)

图源 [原图](https://assets.claude.com/3ddac5be07a0773922ec9df06afec55922f8194a.png?w=2560&q=70&fm=webp&fit=max) · [原文](https://www.anthropic.com/research/demystifying-evals-for-ai-agents)
