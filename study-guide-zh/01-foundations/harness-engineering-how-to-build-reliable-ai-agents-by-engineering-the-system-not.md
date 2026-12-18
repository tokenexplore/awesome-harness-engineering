# 给代理故障做分层归因

- 整理时间 2026-12-18
- 模块 [01 认识 Agent 与 Harness](README.md)
- 原文 [Harness Engineering: How to Build Reliable AI Agents by Engineering the System, Not the Model](https://www.deepset.ai/blog/harness-engineering)

## 核心内容

- deepset 将失败分为上下文不足、约束不严、验证缺失和规划失误，把改动放到实际失效的层。外置技能和记忆，减少模型单靠一次对话承担的状态。
- 实践章节强调按任务路由、隔离子任务、约束工具和记录轨迹。排名和质量数字属于其所述基准与实现条件。

## 实践

为每个失败标注层级、首次可见的异常和可观测证据。先改一个层，再用原故障和邻近回归用例验证。

## 原文图表

![按原因区分代理故障](https://cdn.prod.website-files.com/6752ed91ddf74c98d49aa0e4/69ea2fe90f6296afa1045eba_diagram-failure-classification.avif)

图源 [原图](https://cdn.prod.website-files.com/6752ed91ddf74c98d49aa0e4/69ea2fe90f6296afa1045eba_diagram-failure-classification.avif) · [原文](https://www.deepset.ai/blog/harness-engineering)
