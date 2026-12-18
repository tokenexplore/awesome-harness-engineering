# 让多日 ML 实验可以休眠和恢复

- 整理时间 2026-12-18
- 模块 [10 生产落地、运营与成本](README.md)
- 原文 [Ranking Engineer Agent (REA): Meta's Autonomous AI System for Ads Ranking](https://engineering.fb.com/2026/03/17/developer-tools/ranking-engineer-agent-rea-autonomous-ai-system-accelerating-meta-ads-ranking-innovation/)

## 核心内容

- REA 把假设提出、代码变更、实验运行、指标分析和后续实验连在一起。训练作业的长等待通过持久记录和唤醒机制处理，代理随后依据结果调度。
- 系统用结构化工作流、专用工具和已有工程基础设施约束实验，支持复用历史记录及处理失败。文中报告的产出提升来自 Meta 内部的广告排序实践。

## 实践

把外部作业 ID、假设、指标准则和继续执行的触发条件保存成检查点。将等待成本和推理成本分别考虑。

## 原文图表

![Meta 的 REA 系统图](https://engineering.fb.com/wp-content/uploads/2027/03/Meta-Ranking-Engineer-Agent-REA.png)

图源 [原图](https://engineering.fb.com/wp-content/uploads/2027/03/Meta-Ranking-Engineer-Agent-REA.png) · [原文](https://engineering.fb.com/2026/03/17/developer-tools/ranking-engineer-agent-rea-autonomous-ai-system-accelerating-meta-ads-ranking-innovation/)
