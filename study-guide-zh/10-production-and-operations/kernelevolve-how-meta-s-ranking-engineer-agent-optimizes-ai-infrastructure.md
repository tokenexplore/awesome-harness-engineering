# 用有证据的搜索流程优化 GPU 程序

- 整理时间 2026-12-18
- 模块 [10 生产落地、运营与成本](README.md)
- 原文 [KernelEvolve: How Meta's Ranking Engineer Agent Optimizes AI Infrastructure](https://engineering.fb.com/2026/04/02/developer-tools/kernelevolve-how-metas-ranking-engineer-agent-optimizes-ai-infrastructure/)

## 核心内容

- Meta 的 KernelEvolve 把候选生成、编译、正确性和性能测量串成可重复的搜索。针对硬件和模型组合使用不同工具与反馈。
- 合格候选必须先通过正确性检查再比较性能，并考虑测量噪声。案例中的提升与测试硬件和基线绑定。

## 实践

在自己的性能实验保存输入、硬件、环境版本、正确性结果和稳定的基线。根据性能证据筛选下一轮候选。

## 原文图表

![KernelEvolve 的优化执行管道](https://engineering.fb.com/wp-content/uploads/2026/04/Meta-KernalEvolve-REA-image1.png)

图源 [原图](https://engineering.fb.com/wp-content/uploads/2026/04/Meta-KernalEvolve-REA-image1.png) · [原文](https://engineering.fb.com/2026/04/02/developer-tools/kernelevolve-how-metas-ranking-engineer-agent-optimizes-ai-infrastructure/)
