# 用失败样本校准评估集与模型评分器

- 整理时间 2026-12-18
- 模块 [06 验收、评估与回归](README.md)
- 原文 [Why I Stopped Trusting Clean Benchmarks and LLM-as-Judge Alone](https://calderbuild.github.io/blog/2026/12/06/why-clean-benchmarks-and-llm-judges-fail/)

## 核心内容

- 作者报告固定标准表的程序查询优于生成式查找，且系统级平均分相近可能掩盖逐例评审的一致性很差。干净 OCR 基准也低估了真实发票难度。
- 文章倡议隔离模型或 Harness 变量、将超时计入分母、在生成前做确定性检查，并建立成本低的离线契约测试。

## 实践

对实际边缘样本同时记录逐项一致性、真实任务分数和超时比例。把确定查表类任务交给程序并测回归。
