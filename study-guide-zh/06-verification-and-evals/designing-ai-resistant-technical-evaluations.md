# 随着模型变化反复验证技术评估

- 整理时间 2026-12-18
- 模块 [06 验收、评估与回归](README.md)
- 原文 [Designing AI-Resistant Technical Evaluations](https://www.anthropic.com/engineering/AI-resistant-technical-evaluations)
- 阅读入口 [原站当前页面](https://www.anthropic.com/research/AI-resistant-technical-evaluations)

## 核心内容

- Anthropic 以性能工程招聘作业为例，在模型开始快速解决既有题型后调整测量目标、仿真约束和任务形状。
- 对固定测验的适应速度会削弱其区分度。评估还应为人类候选者公平可完成，改动不能仅增加形式复杂度。

## 实践

为旧测试记录它衡量的能力，定期用新模型和人类样本重跑，达到失去区分度的条件时重新设计。

## 原文图表

![技术评估的结果原图](https://assets.claude.com/006a27c5a2d3f669b50879fc66409fe15a8cfd3a.png?w=2560&q=70&fm=webp&fit=max)

图源 [原图](https://assets.claude.com/006a27c5a2d3f669b50879fc66409fe15a8cfd3a.png?w=2560&q=70&fm=webp&fit=max) · [原文](https://www.anthropic.com/research/AI-resistant-technical-evaluations)
