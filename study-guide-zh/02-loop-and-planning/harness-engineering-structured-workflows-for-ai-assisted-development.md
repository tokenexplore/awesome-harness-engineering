# 先画仓库影响图，再让代理实施

- 整理时间 2026-12-18
- 模块 [02 循环、停止条件与任务规划](README.md)
- 原文 [Harness Engineering: Structured Workflows for AI-Assisted Development](https://developers.redhat.com/articles/2026/04/07/harness-engineering-structured-workflows-ai-assisted-development)

## 核心内容

- Red Hat 的双阶段做法先生成仓库影响图，标明业务改动触及的现有模块、边界和数据流。确认地图以后，再生成适合交付的结构化任务。
- 人工检查点前移到规划阶段，容易识别能编译却解决错问题的方案。任务模板明确范围、预期行为、约束和验证。

## 实践

拿一个旧工单重写影响图，请维护者核对受影响文件和依赖，然后比较代理按旧工单和新任务产生的差异。
