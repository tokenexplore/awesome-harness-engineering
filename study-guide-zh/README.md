# Harness Engineering 中文学习路线

从 [HTML 闯关地图](site/index.html) 开始，也可以直接打开本目录的 [index.html](index.html)。三张地图串起十一关，从第一个工具循环走到生产运行和研究。每关有推荐读物、练习产物和两道情景题。可以提前阅读任意章节，按顺序完成挑战后，本浏览器会保存通关进度。

[速记卡片](cards.html)可用左右方向键翻页，每张关卡卡片都链接到中文详读与挑战。[来源档案馆](site/sources.html)可按关卡、标题和资料类型查找发布者地址、下载记录及本地原件。关卡资料和卡片可直接离线阅读。

本站共 179 篇中文阅读页。24 篇沿用仓库的 `notes-zh` 长笔记，其余 155 篇按各自原文编排。可从[截图验收一项 PR](site/06-verification-and-evals/how-i-verify-claude-code-output-without-reading-every-line.html)看案例，从[函数调用的请求与回填](site/04-tools-skills-protocols/function-calling-openai-docs.html)对照代码，或从[何时压缩上下文](site/03-context-and-memory/claude-code-compaction-how-context-compression-works.html)跟着操作。每篇保留发布者与本地出处。

文章章节和练习保存在 `scripts/editorial/` 下各模块的 JSON。更新后，在仓库根目录运行 `uv run study-guide-zh/scripts/build_site.py` 重建静态页，再运行 `python3 study-guide-zh/scripts/check_site.py` 核对阅读路径、原文归档与清单覆盖。

**Harness** 是把模型接入真实任务的运行系统。它负责组织上下文、执行工具、保存状态、约束副作用和提供验证。一次请求中，模型根据当前信息选择下一步，运行时执行并回传观察结果，直到达到完成条件或需要暂停。

## 一条练习穿过整套路线

选择一个你熟悉的小型 Markdown 仓库，做一个会定位坏链并生成报告的 Agent。第一版可以是草图或脚本。随着学习深入，给同一个任务加入进度文件、工具契约、受控权限、可执行验收、追踪和恢复。这样每个组件解决的问题都能在同一任务上观察。

- **从零开始**　按 01–06 学习，目标是交付一份有证据的坏链报告。
- **面向工程落地**　在主线之上继续 07–10，完成一次故障定位、暂停恢复和发布演练。
- **追踪研究和新进展**　完成 06 后可先读 11，再补 08 和 10。用论文摘要理解假设，用实现和运行记录验证能否迁移。

## 模块目录

| 顺序 | 模块 | 学完能够 |
| --- | --- | --- |
| 01 | [认识 Agent 与 Harness](site/01-foundations/index.html) | 知道模型、工具、运行时和反馈各做什么。能判断一项任务适合固定工作流还是自己决定下一步的 Agent。 |
| 02 | [循环、停止条件与任务规划](site/02-loop-and-planning/index.html) | 理解一次工具调用如何回到模型，学会用计划、里程碑和外部产物让代理接着工作。 |
| 03 | [上下文、压缩与持久记忆](site/03-context-and-memory/index.html) | 知道信息何时进入当前窗口、何时留在外部，以及怎样识别缓存命中、压缩丢失和记忆陈旧。 |
| 04 | [工具、Skills 与通信协议](site/04-tools-skills-protocols/index.html) | 能设计模型可用的工具契约，区分工具执行、按需过程知识和宿主间通信。 |
| 05 | [权限、隔离与人工审批](site/05-permissions-and-oversight/index.html) | 能说明身份、权限范围、实际隔离和审批之间的关系，并为工具调用指定问责路径。 |
| 06 | [验收、评估与回归](site/06-verification-and-evals/index.html) | 从真实任务设计评分器，检查最终状态和过程风险，分开衡量新能力和已知回归。 |
| 07 | [追踪、调试与故障归因](site/07-tracing-and-debugging/index.html) | 能从一次任务的 trace 找到首次异常，区分配置、上下文、权限、工具和评分器的失误。 |
| 08 | [编排、并行与耐久执行](site/08-orchestration-and-recovery/index.html) | 能选择单代理或多个分工者，并设计暂停、租约、重试、幂等和受控交接。 |
| 09 | [动手搭建与对照实现](site/09-reference-implementations/index.html) | 把前八个模块的概念映射到可运行项目，读出实现里的循环、状态、工具、隔离和交付边界。 |
| 10 | [生产落地、运营与成本](site/10-production-and-operations/index.html) | 能衡量任务交付、可恢复性、隔离、预算与上线后质量，理解新一代托管 Harness 的运行边界。 |
| 11 | [跟进研究与 Harness 演进](site/11-evolution-and-research/index.html) | 能根据失败轨迹和模型变化决定保留、删除或改写 Harness，并读懂新论文的实验边界。 |

## 发展脉络

- **2022–2024 · 动作循环和工作流模式。** ReAct 将推理、行动和观察交替起来。实践逐渐形成路由、并行、编排和评价器等可组合模式。[ReAct 摘要](site/01-foundations/react-synergizing-reasoning-acting.html) · [代理设计模式](site/01-foundations/building-effective-agents.html)
- **2025 · 真实执行有了边界和连续性。** 汇聚工具接入、按需上下文、沙箱和跨会话交接，长任务可被验证和恢复。[上下文工程](site/03-context-and-memory/effective-context-engineering-for-ai-agents.html) · [沙箱与审批](site/05-permissions-and-oversight/beyond-permission-prompts.html) · [长程交接](site/02-loop-and-planning/effective-harnesses-for-long-running-agents.html)
- **2026 上半年 · Harness 成为独立工程对象。** 团队开始让仓库规则、工具、测试和反馈主动塑造代理行为，研究尝试给出系统定义与可度量层级。[OpenAI 工程案例](site/01-foundations/harness-engineering.html) · [前馈与反馈](site/01-foundations/harness-engineering-for-coding-agent-users.html) · [运行时成熟度论文摘要](site/sources.html#source-97)
- **2026 下半年 · 持续改进、可靠性和运营。** 工作区、上下文保真、真实轨迹与可复现实验成为研究和规模化落地的一部分。[跨代理共享记忆](site/03-context-and-memory/one-brain-many-agents.html) · [代理规模的版本控制](site/10-production-and-operations/redesigning-source-control-at-anthropic.html) · [生产评估案例](site/06-verification-and-evals/why-i-stopped-trusting-clean-benchmarks-and-llm-as-judge-alone.html)

## 从最近的材料继续读

| 你关心的问题 | 入口 |
| --- | --- |
| 怎么保护压缩后的关键信息 | [SpecCompact 摘要](site/sources.html#source-205) · [现场对照试验](site/03-context-and-memory/context-engineering-in-2026-why-we-stopped-compacting-our-agent-s-context.html) |
| 如何知道一次任务是不是真的成功 | [基准与评分失误](site/06-verification-and-evals/why-i-stopped-trusting-clean-benchmarks-and-llm-as-judge-alone.html) · [编码代理过度修改研究摘要](site/sources.html#source-748) |
| 怎样验证模型升级后原规则仍有价值 | [Claude Code 访谈](site/11-evolution-and-research/boris-cherny-building-claude-code-yc-startup-school-july-2026.html) · [HarnessFlow 摘要](site/sources.html#source-579) |
| 工具中断后怎么确认外部状态 | [工具动作的故障注入研究摘要](site/sources.html#source-228) · [核验与可恢复发布](site/08-orchestration-and-recovery/lightdag-lightagent.html) |

## 本仓库模板

- 用 [AGENTS.md](../templates/AGENTS.md) 给新会话提供任务环境和约束。
- 把里程碑写进 [PLAN.md](../templates/PLAN.md)，用 [IMPLEMENT.md](../templates/IMPLEMENT.md) 保留执行决策和交接。
- 用 [VERIFICATION_GATES.md](../templates/VERIFICATION_GATES.md) 验证门禁会在错误输入上失败，再按 [HARNESS_CHECKLIST.md](../templates/HARNESS_CHECKLIST.md) 检查上线边界。

## 阅读范围

索引覆盖英文 README 的 **628 个主条目**、条目内 **23 个互补链接**，以及介绍和各节正文推荐的 **4 个技能目录**。同一原始链接在多个旧分类出现时，按主要用途收录一次。文章与技术说明使用中文笔记，报告按原文整理，论文、仓库、规范草案和产品入口用摘要或官网简介定位。外部集合保留原站入口。有本地副本的原图随站点提供，其余图保留发布者入口。无法取得正文、版本过期及链接迁移的材料见[收录核对与原文可用范围](site/sources.html#coverage)。
