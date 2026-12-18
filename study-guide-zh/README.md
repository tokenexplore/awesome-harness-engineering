# Harness Engineering 中文学习路线

[进入 HTML 学习网站](site/index.html) · [HTML 来源与归档状态](site/sources.html)

[打开 HTML 速记卡片](cards.html) · [查阅来源状态](source-status.md) · [返回英文资源清单](../README.md)

原文学习站生成入口：运行 `python3 study-guide-zh/scripts/build_site.py`，再打开 [原文路线图与全文搜索](site/index.html)。该站只把状态为 `archived` 且来源 URL 匹配的原文列为可读页面；其余文章显示待归档状态。

整理于 2026-12-18。第一次学习时，先做完模块 01–06 的主线与练习，再选一个真实场景练习追踪、恢复和部署。各模块首页给出精读顺序。模块后半部分可以按需要查阅。

速记卡片可以在本地浏览器打开。用左右方向键或页面按钮翻页，从目录跳到指定模块。

**Harness** 是把模型接入真实任务的运行系统。它负责组织上下文、执行工具、保存状态、约束副作用和提供验证。一次请求中，模型根据当前信息选择下一步，运行时执行并回传观察结果，直到达到完成条件或需要暂停。

## 一条练习穿过整套路线

选择一个你熟悉的小型 Markdown 仓库，做一个会定位坏链并生成报告的 Agent。第一版可以是草图或脚本。随着学习深入，给同一个任务加入进度文件、工具契约、受控权限、可执行验收、追踪和恢复。这样每个组件解决的问题都能在同一任务上观察。

- **从零开始**　按 01–06 学习，目标是交付一份有证据的坏链报告。
- **面向工程落地**　在主线之上继续 07–10，完成一次故障定位、暂停恢复和发布演练。
- **追踪研究和新进展**　完成 06 后可先读 11，再补 08 和 10。用论文摘要理解假设，用实现和运行记录验证能否迁移。

## 模块目录

| 顺序 | 模块 | 学完能够 |
| --- | --- | --- |
| 01 | [认识 Agent 与 Harness](01-foundations/README.md) | 知道模型、工具、运行时和反馈各做什么。能判断一项任务适合固定工作流还是自己决定下一步的 Agent。 |
| 02 | [循环、停止条件与任务规划](02-loop-and-planning/README.md) | 理解一次工具调用如何回到模型，学会用计划、里程碑和外部产物让代理接着工作。 |
| 03 | [上下文、压缩与持久记忆](03-context-and-memory/README.md) | 知道信息何时进入当前窗口、何时留在外部，以及怎样识别缓存命中、压缩丢失和记忆陈旧。 |
| 04 | [工具、Skills 与通信协议](04-tools-skills-protocols/README.md) | 能设计模型可用的工具契约，区分工具执行、按需过程知识和宿主间通信。 |
| 05 | [权限、隔离与人工审批](05-permissions-and-oversight/README.md) | 能说明身份、权限范围、实际隔离和审批之间的关系，并为工具调用指定问责路径。 |
| 06 | [验收、评估与回归](06-verification-and-evals/README.md) | 从真实任务设计评分器，检查最终状态和过程风险，分开衡量新能力和已知回归。 |
| 07 | [追踪、调试与故障归因](07-tracing-and-debugging/README.md) | 能从一次任务的 trace 找到首次异常，区分配置、上下文、权限、工具和评分器的失误。 |
| 08 | [编排、并行与耐久执行](08-orchestration-and-recovery/README.md) | 能选择单代理或多个分工者，并设计暂停、租约、重试、幂等和受控交接。 |
| 09 | [动手搭建与对照实现](09-reference-implementations/README.md) | 把前八个模块的概念映射到可运行项目，读出实现里的循环、状态、工具、隔离和交付边界。 |
| 10 | [生产落地、运营与成本](10-production-and-operations/README.md) | 能衡量任务交付、可恢复性、隔离、预算与上线后质量，理解新一代托管 Harness 的运行边界。 |
| 11 | [跟进研究与 Harness 演进](11-evolution-and-research/README.md) | 能根据失败轨迹和模型变化决定保留、删除或改写 Harness，并读懂新论文的实验边界。 |

## 发展脉络

- **2022–2024 · 动作循环和工作流模式。** ReAct 将推理、行动和观察交替起来。实践逐渐形成路由、并行、编排和评价器等可组合模式。[ReAct 摘要](https://arxiv.org/abs/2210.03629) · [代理设计模式](01-foundations/building-effective-agents.md)
- **2025 · 真实执行有了边界和连续性。** 汇聚工具接入、按需上下文、沙箱和跨会话交接，长任务可被验证和恢复。[上下文工程](03-context-and-memory/effective-context-engineering-for-ai-agents.md) · [沙箱与审批](05-permissions-and-oversight/beyond-permission-prompts.md) · [长程交接](02-loop-and-planning/effective-harnesses-for-long-running-agents.md)
- **2026 上半年 · Harness 成为独立工程对象。** 团队开始让仓库规则、工具、测试和反馈主动塑造代理行为，研究尝试给出系统定义与可度量层级。[OpenAI 工程案例](01-foundations/harness-engineering.md) · [前馈与反馈](01-foundations/harness-engineering-for-coding-agent-users.md) · [运行时成熟度论文摘要](https://arxiv.org/abs/2605.13357)
- **2026 下半年 · 持续改进、可靠性和运营。** 工作区、上下文保真、真实轨迹与可复现实验成为研究和规模化落地的一部分。[跨代理共享记忆](03-context-and-memory/one-brain-many-agents.md) · [代理规模的版本控制](10-production-and-operations/redesigning-source-control-at-anthropic.md) · [生产评估案例](06-verification-and-evals/why-i-stopped-trusting-clean-benchmarks-and-llm-as-judge-alone.md)

## 从最近的材料继续读

| 你关心的问题 | 入口 |
| --- | --- |
| 怎么保护压缩后的关键信息 | [SpecCompact 摘要](https://arxiv.org/abs/2611.06876) · [现场对照试验](03-context-and-memory/context-engineering-in-2026-why-we-stopped-compacting-our-agent-s-context.md) |
| 如何知道一次任务是不是真的成功 | [基准与评分失误](06-verification-and-evals/why-i-stopped-trusting-clean-benchmarks-and-llm-as-judge-alone.md) · [编码代理过度修改研究摘要](https://arxiv.org/abs/2611.34875) |
| 怎样验证模型升级后原规则仍有价值 | [Claude Code 访谈](11-evolution-and-research/boris-cherny-building-claude-code-yc-startup-school-july-2026.md) · [HarnessFlow 摘要](https://arxiv.org/abs/2611.06254) |
| 工具中断后怎么确认外部状态 | [工具动作的故障注入研究摘要](https://arxiv.org/abs/2611.23353) · [核验与可恢复发布](08-orchestration-and-recovery/lightdag-lightagent.md) |

## 本仓库模板

- 用 [AGENTS.md](../templates/AGENTS.md) 给新会话提供任务环境和约束。
- 把里程碑写进 [PLAN.md](../templates/PLAN.md)，用 [IMPLEMENT.md](../templates/IMPLEMENT.md) 保留执行决策和交接。
- 用 [VERIFICATION_GATES.md](../templates/VERIFICATION_GATES.md) 验证门禁会在错误输入上失败，再按 [HARNESS_CHECKLIST.md](../templates/HARNESS_CHECKLIST.md) 检查上线边界。

## 阅读范围

索引覆盖英文 README 的 **628 个主条目**和条目内 **23 个互补链接**。同一原始链接在多个旧分类出现时，按主要用途收录一次。文章与技术说明使用中文笔记，报告按原文整理，论文、仓库、规范草案和产品入口用摘要或官网简介定位。外部集合保留原站入口。原图来自发布者，显示取决于来源网站。无法取得正文、版本过期及链接迁移的材料见[来源状态](source-status.md)。
