# Claude Code 质量下降的三条因果链

- 整理时间 2026-12-18
- 模块 [07 追踪、调试与故障归因](README.md)
- 原文 [An update on Claude Code quality reports](https://www.anthropic.com/engineering/april-23-postmortem)
- 阅读入口 [原站当前页面](https://www.anthropic.com/research/april-23-postmortem)

## 核心内容

- 调查发现默认推理力度降低、缓存优化意外丢掉历史推理、减少冗长的系统指令三项独立变化均可能影响任务表现。团队分别恢复或修复了这些行为。
- 使用时间线、真实报障、分版本对比和 prompt 消融定位退化。模型服务、运行时默认项、上下文序列和提示需要同时纳入版本记录。

## 实践

复盘用户报告时用同一个任务、模型和环境复跑，仅改一个变量。给长会话和已有会话保留独立回归样本。

## 原文图表

![质量问题复盘原图](https://assets.claude.com/979ebec0e54a82a8f600a55225e60e4866be506f.png?w=2560&q=70&fm=webp&fit=max)

图源 [原图](https://assets.claude.com/979ebec0e54a82a8f600a55225e60e4866be506f.png?w=2560&q=70&fm=webp&fit=max) · [原文](https://www.anthropic.com/research/april-23-postmortem)
