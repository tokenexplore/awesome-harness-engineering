# 11 跟进研究与 Harness 演进

[学习索引](../README.md) · [速记卡片](../cards.html)

能根据失败轨迹和模型变化决定保留、删除或改写 Harness，并读懂新论文的实验边界。

## 按顺序读

1. [用实验和维护纪律减少 Harness 漂移](../10-production-and-operations/the-state-of-ai-harness-engineering-2026.md)
2. [从手工改进走向可复测的自改进 Harness](harness-engineering-for-self-improvement.md)
3. [模型更新时重新验证 Claude Code 的脚手架](boris-cherny-building-claude-code-yc-startup-school-july-2026.md)
4. [用评估集调校开源模型所用 Harness](tuning-the-harness-not-the-model-a-nemotron-3-ultra-playbook.md)

## 练习与验收

选择一条早先加入的规则，在固定模型和数据的情况下做消融。随后更换模型，用同一批任务复测。

**验收**　能用结果解释质量、成本和副作用的变化，并写出回滚与继续验证条件。

## 资源索引

- [从失败轨迹到可验证的持续改进](#feedback-learning)
- [生成、搜索和改进 Harness 的实证研究](#meta-harness)
- [比较可配置生成器与自改进实现](#builders)

<a id="feedback-learning"></a>

### 从失败轨迹到可验证的持续改进

- [从手工改进走向可复测的自改进 Harness](harness-engineering-for-self-improvement.md) · 中文笔记
- [用轨迹定位 Deep Agents 的可改进环节](improving-deep-agents-with-harness-engineering.md) · 中文笔记
- [用评估集调校开源模型所用 Harness](tuning-the-harness-not-the-model-a-nemotron-3-ultra-playbook.md) · 中文笔记
- [模型更新时重新验证 Claude Code 的脚手架](boris-cherny-building-claude-code-yc-startup-school-july-2026.md) · 已整理逐字稿
- [分别理解模型、Harness 与上下文的持续学习](continual-learning-for-ai-agents.md) · 中文笔记
- [把专家判断反馈到工作流、上下文和评分器](human-judgment-in-the-agent-improvement-loop.md) · 中文笔记
- [AutoHarness: Improving LLM Agents by Automatically Synthesizing a Code Harness](https://arxiv.org/abs/2603.03329) · 论文摘要。研究模型生成可执行策略或脚手架之后，任务性能和成本如何变化。
- [VeRO: An Evaluation Harness for Agents to Optimize Agents](https://arxiv.org/abs/2602.22480) · 论文摘要。为自动优化代理提供版本快照、预算控制与可重复评估。
- [Live-SWE-agent: Autonomous Software Agent with Self-Evolving Harness](https://arxiv.org/html/2511.13646v3) · 论文摘要。研究软件代理怎样在执行期间修改自己的脚手架与工具。
- [Training Agents to Evolve with Their Harness: TaoLive Digital Avatar Agent Technical Report](https://arxiv.org/abs/2608.15763) · 论文摘要。通过训练时改变技能和 hooks，让模型适应后续脚手架变化。

<a id="meta-harness"></a>

### 生成、搜索和改进 Harness 的实证研究

- [Freehand: The Bitter Lesson Comes to Agent Harnesses](https://github.com/microsoft/FreeHand) · 仓库。The bitter lesson, applied to agent harnesses: preset workflows help weaker models but hold frontier ones back. Freehand keeps only one bash tool, a ~200-word prompt, a context the model…
  - [Freehand — companion paper](https://arxiv.org/abs/2612.02442) · 论文摘要。给模型 Shell、记忆和预算控制，用通用机制覆盖多类任务。
- [Meta-Harness: End-to-End Optimization of Model Harnesses](https://arxiv.org/abs/2603.28052) · 论文摘要。以代理提出候选并用评估筛选，研究整个可执行 Harness 的外层搜索。
- [Self-Harness: Harnesses That Improve Themselves](https://arxiv.org/abs/2606.09498) · 论文摘要。让代理从自身弱点提出有界改动，再用既有评估约束更新。
- [Recursive self-improvement of AI research agents](https://arxiv.org/abs/2609.26457) · 论文摘要。以 AIDE² 实验修改研究代理自身代码、跑基准和保留候选的循环。
- [通过评估循环理解可修改的代理实现](hyperagents-self-improving-ai-systems.md) · 中文笔记
- [Harness-R1: Learning to Edit Executable Runtime Harnesses from Agent Failure Trajectories](https://arxiv.org/abs/2608.02276) · 论文摘要。从失败轨迹出发修改现有可执行 Harness 的多个生命周期环节。
- [AutoRef: Harness Optimization for Agentic Multi-Reference Image Generation](https://arxiv.org/abs/2609.35530) · 论文摘要。在多参考图像生成任务上以评价驱动 Harness 优化。
  - [AutoRef — implementation](https://github.com/KuOnoda/AutoRef) · 仓库。\[ICLR 2027\] AutoRef: Harness Optimization for Agentic Multi-Reference Image Generation
- [MemoHarness: Agent Harnesses That Learn from Experience](https://arxiv.org/abs/2607.14159) · 论文摘要。利用过去运行的反馈更新拆分后的 Harness 构件。
  - [MemoHarness — implementation](https://github.com/HowieHwong/MemoHarness) · 仓库。MemoHarness: Agent Harnesses That Learn from Experience
- [Harness-Zero: Harness Distillation via Agent-as-Harness](https://arxiv.org/abs/2609.24974) · 论文摘要。以优化后的功能为指导，让生成代理把 Harness 行为迁移到新实现。
  - [Harness-Zero — implementation](https://github.com/metaevo-ai/harness-zero) · 仓库。Harness-Zero: Harness Distillation via Agent-as-Harness
- [Harness Evolution Hits a Ceiling: When Weight Training Should Begin](https://arxiv.org/abs/2610.11655) · 论文摘要。比较冻结模型下的 Harness 演进与权重训练，研究收益何时趋缓。
- [SBCO: Self-Supervised, Verifier-Grounded Harness Optimization for Planning Agents](https://arxiv.org/abs/2608.10157) · 论文摘要。用验证器引导坐标式搜索，降低规划 Harness 优化成本。
- [Causal Improvement Graph for Agentic Harness Optimization](https://arxiv.org/abs/2610.05039) · 论文摘要。把候选配置和因果影响表示为图，用于追踪不同改动的收益。
- [HarnessFlow: MCTS-Guided Harness Optimization for LLM Agents](https://arxiv.org/abs/2611.06254) · 论文摘要。用蒙特卡洛树搜索在候选预算有限时探索可执行 Harness。
- [HarnessDev: Can LLMs Create and Evolve Their Own Agent Harness?](https://arxiv.org/abs/2609.01437) · 论文摘要。把能否生成和修改可运行基础设施作为基准的主要测量对象。
- [Harness Handbook: Making Evolving Agent Harnesses Readable, Navigable, and Editable](https://arxiv.org/abs/2607.13285) · 论文摘要。从代码自动生成面向行为的手册，帮助理解与维护反复变化的 Harness。
- [EnvHarness: Awakening Static Worlds for Agent Learning](https://github.com/google-research/envharness) · 仓库。Contribute to google-research/envharness development by creating an account on GitHub.
  - [EnvHarness — companion paper](https://arxiv.org/abs/2608.19880) · 论文摘要。为静态环境增加可编程适配层，从交互和反馈塑造可用于学习的任务。

<a id="builders"></a>

### 比较可配置生成器与自改进实现

- [ruvnet/metaharness](https://github.com/ruvnet/metaharness) · 仓库。🛠️ The meta-harness for AI agents — scaffold your own focused, branded agent harness with its own npx CLI, MCP server, memory, learning loop, and witness-signed releases. Works with Claude…
- [revfactory/harness](https://github.com/revfactory/harness) · 仓库。A meta-skill that designs domain-specific agent teams, defines specialized agents, and generates the skills they use.
- [raphaelchristi/harness-evolver](https://github.com/raphaelchristi/harness-evolver) · 仓库。Automated harness evolution for AI agents. A Claude Code plugin that iteratively optimizes system prompts, routing, retrieval, and orchestration code using full-trace counterfactual…
- [neosigmaai/auto-harness](https://github.com/neosigmaai/auto-harness) · 仓库。Bring your own agent and build a self-improving agentic system. Automatically mine failures, optimize the agent harness, and gate against regressions.
- [agentic-harness-engineering](https://github.com/china-qijizhifeng/agentic-harness-engineering) · 仓库。Official AHE code — Agentic Harness Engineering: observability-driven automatic evolution of coding-agent harnesses (concurrent w/ meta-harness). NexAU-AHE reaches 84.7% ± 2.1 pass@1 on…
- [AutoAgent](https://github.com/kevinrgu/autoagent) · 仓库。autonomous harness engineering
- [metaharness](https://github.com/SuperagenticAI/metaharness) · 仓库。Meta Harness Implementation
- [meta-agent](https://github.com/canvas-org/meta-agent) · 仓库。Continual harness optimization
- [stanford-iris-lab/meta-harness](https://github.com/stanford-iris-lab/meta-harness) · 仓库。Official code for Meta-Harness (2603.28052)
- [autocontext](https://github.com/greyhaven-ai/autocontext) · 仓库。a recursive self-improving harness designed to help your agents (and future iterations of those agents) succeed on any task
- [retro-harness](https://github.com/wbopan/retro-harness) · 仓库。RHO: Evolving Agents in the Dark — Retrospective Harness Optimization via Self-Preference. Improving LLM agents from unlabeled past trajectories (arXiv:2606.05922).
- [Continual Harness](https://github.com/sethkarten/continual-harness) · 仓库。Official repository of the paper: Continual Harness: Online Adaptation for Self-Improving Foundation Agents and PokeAgent Speedrun Track 2
- [Beagle](https://github.com/SalesforceAIResearch/Beagle) · 仓库。:dog: Beagle is designed to be the unified platform for the broader Recursive Self-Improvement (RSI) ecosystem. Think of it as Hugging Face Trainer for agent evolution. Its efficient…
  - [DarwinX — companion paper](https://arxiv.org/abs/2608.07545) · 论文摘要。保持模型固定，将选择和变异施加到 Harness 群体。
- [EvoMap/awesome-agent-evolution](https://github.com/EvoMap/awesome-agent-evolution) · 仓库。A curated list of AI Agent evolution, memory systems, multi-agent architectures, and self-improvement projects. \| evomap.ai

[返回学习索引](../README.md)
