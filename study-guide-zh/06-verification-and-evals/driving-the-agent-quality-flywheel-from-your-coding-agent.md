# 从真实失败到修复、复测和门禁

- 整理时间 2026-12-18
- 模块 [06 验收、评估与回归](README.md)
- 原文 [Driving the Agent Quality Flywheel from Your Coding Agent](https://developers.googleblog.com/en/driving-the-agent-quality-flywheel-from-your-coding-agent/)

## 核心内容

- Google 用 trip planner 的多轮修改展示如何重放交互、分解失败并用评估保住行为。评分看到的是轨迹和真实结果。
- 优化者与评分者分离，利用模拟用户重复覆盖不同修改类型。看似合理的答复可能漏掉用户要求更新的行程项。

## 实践

对响应与实际状态分别打分。修改一个环节后先重跑失败用例，再比较稳定的保留任务。

## 原文图表

![开发与质量评估的反馈循环](https://storage.googleapis.com/gweb-developer-goog-blog-assets/images/flywheel_two_cadence.original.png)

图源 [原图](https://storage.googleapis.com/gweb-developer-goog-blog-assets/images/flywheel_two_cadence.original.png) · [原文](https://developers.googleblog.com/en/driving-the-agent-quality-flywheel-from-your-coding-agent/)
