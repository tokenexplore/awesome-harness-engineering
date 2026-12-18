# 08 编排、并行与耐久执行

[学习索引](../README.md) · [速记卡片](../cards.html)

能选择单代理或多个分工者，并设计暂停、租约、重试、幂等和受控交接。

## 按顺序读

1. [从协调方式选择多代理结构](choosing-the-right-multi-agent-architecture.md)
2. [把多代理交接变成带类型的契约](multi-agent-workflows-often-fail-here-s-how-to-engineer-ones-that-don.md)
3. [把可暂停的入职流程建成耐久状态机](build-long-running-ai-agents-that-pause-resume-and-never-lose-context-with.md)
4. [用 Temporal 管理定时与外部信号驱动的代理](orchestrating-ambient-agents-with-temporal.md)
5. [用 SQLite 保持动态任务图和可验收产物](lightdag-lightagent.md)

## 练习与验收

让两个独立 worker 检查不同目录，使用租约协调。中断一个 worker 并用其任务 ID 恢复。

**验收**　并行产物可验收和合并。重复派发与进程重启均不会造成两次写入。

## 资源索引

- [选择调度、委派和汇总方式](#coordination)
- [用持久状态处理暂停、重试与恢复](#durability)
- [用 SDK 和框架实现调度](#frameworks)
- [调度后台任务和隔离工作区](#workspaces)

<a id="coordination"></a>

### 选择调度、委派和汇总方式

- [从协调方式选择多代理结构](choosing-the-right-multi-agent-architecture.md) · 中文笔记
- [把多代理交接变成带类型的契约](multi-agent-workflows-often-fail-here-s-how-to-engineer-ones-that-don.md) · 中文笔记
- [让 Claude Code 生成并执行动态工作流](introducing-dynamic-workflows-in-claude-code.md) · 中文笔记
- [用编译器实验观察并行代理协作](building-a-c-compiler-with-a-team-of-parallel-claudes.md) · 中文笔记
- [通过 A2A 协作 Python 与 Go 合规代理](build-cross-language-multi-agent-team-with-google-s-agent-development-kit-and.md) · 中文笔记
- [在任务彼此独立时再使用并行编码代理](how-to-orchestrate-agents-using-mission-control.md) · 中文笔记
- [Agyn: A Multi-Agent System for Team-Based Autonomous Software Engineering](https://arxiv.org/abs/2602.01465) · 论文摘要。用多个角色和协作流程模拟软件团队处理编码任务。
- [Task-Adaptive Multi-Agent Orchestration (AdaptOrch)](https://arxiv.org/abs/2602.16873) · 论文摘要。根据任务结构在四种协作拓扑间切换，研究何时采用不同的调度结构。
- [open-multi-agent](https://github.com/JackChen-me/open-multi-agent) · 仓库。Self-hosted TypeScript agent runtime with durable approvals and verifiable run records. Own it, approve it, audit it.
- [Atomic Agent Fusion](https://github.com/AtomicBot-ai/atomic-agent) · 仓库。Atomic Agent is a local-first AI agent. Runs open-weight models on your own machine via llama.cpp.
- [Carpool: what delegating small fixes costs in Claude Code](https://github.com/nmayp/carpool) · 仓库。trying to make LLM calls cheaper while preserving quality (especially in Claude Code) :)

<a id="durability"></a>

### 用持久状态处理暂停、重试与恢复

- [把可暂停的入职流程建成耐久状态机](build-long-running-ai-agents-that-pause-resume-and-never-lose-context-with.md) · 中文笔记
- [用 Temporal 管理定时与外部信号驱动的代理](orchestrating-ambient-agents-with-temporal.md) · 中文笔记
- [用 SQLite 保持动态任务图和可验收产物](lightdag-lightagent.md) · 中文笔记
- [Fault Tolerance Patterns: OpenClaw Journey Six—Core Retry Loop and Seven-Layer Fault-Tolerance](https://tonylixu.medium.com/openclaw-journey-six-core-retry-loop-and-seven-layer-fault-tolerance-7a9ce03147e2) · **三次未取到资料**（HTTP 403 × 3）。
- [Recoverability Has a Law: The ERR Measure for Tool-Augmented Agents](https://arxiv.org/abs/2601.22352) · 论文摘要。提出 ERR 指标描述带工具代理从执行错误中恢复的条件。
- [AgentRewind: Recoverable Execution for Long-Horizon LLM Agents](https://arxiv.org/abs/2608.14380) · 论文摘要。对齐上下文和环境检查点，以便代理能够回到先前可恢复状态。
- [Conductor](https://github.com/microsoft/conductor) · 仓库。A CLI tool for defining and running multi-agent workflows with the GitHub Copilot SDK and Anthropic Agents SDK.
- [Shopify Roast](https://github.com/Shopify/roast) · 仓库。Structured AI workflows made easy
- [Flue](https://github.com/withastro/flue) · 仓库。The sandbox agent framework
- [waggle](https://github.com/modiqo/waggle) · 仓库。Attributed, resolvable artifact references for agent handoffs — a ~30-byte token instead of pasted context. MCP-native; the reference layer for the agent-harness world.
- [Volt](https://github.com/LeulAria/VOLT) · 仓库。The best open-source Agentic development environment.
- [Aixle Flow](https://github.com/AixleHQ/flow) · 仓库。Aixle Flow — orchestrate coding agents through durable, inspectable workflows.

<a id="frameworks"></a>

### 用 SDK 和框架实现调度

- [用 ADK 组织工具、工作流与多个子代理](agent-development-kit-making-it-easy-to-build-multi-agent-applications.md) · 中文笔记
- [LangGraph](https://github.com/langchain-ai/langgraph) · 仓库。Build resilient agents
- [OpenAI Agents SDK](https://github.com/openai/openai-agents-python) · 仓库。A lightweight, powerful framework for multi-agent workflows
- [Google ADK](https://github.com/google/adk-python) · 仓库。An open-source, code-first Python toolkit for building, evaluating, and deploying sophisticated AI agents with flexibility and control.
- [strands-agents/harness-sdk](https://github.com/strands-agents/harness-sdk) · 仓库。Build an agent harness and control it end-to-end. Open-source SDK for production AI agents in Python & TypeScript - any model, any cloud.
- [AutoGen](https://github.com/microsoft/autogen) · 仓库。A programming framework for agentic AI
- [CrewAI](https://github.com/crewAIInc/crewAI) · 仓库。Framework for orchestrating role-playing, autonomous AI agents. By fostering collaborative intelligence, CrewAI empowers agents to work together seamlessly, tackling complex tasks.
- [Pydantic AI v2](https://github.com/pydantic/pydantic-ai) · 仓库。How Python does AI. Agents, realtime voice, image generation, embeddings. Every model, every interface, typed end to end.
- [AgentScope Java](https://github.com/agentscope-ai/agentscope-java) · 仓库。Build distributed, production-grade, long-running agents.
- [Vercel AI SDK](https://github.com/vercel/ai) · 仓库。The AI Toolkit for TypeScript. From the creators of Next.js, the AI SDK is a free open-source library for building AI-powered applications and agents - GitHub - vercel/ai: The AI Toolkit…
- [Mastra](https://github.com/mastra-ai/mastra) · 仓库。Mastra is the modern TypeScript framework for AI-powered applications and agents.

<a id="workspaces"></a>

### 调度后台任务和隔离工作区

- [Symphony](https://github.com/openai/symphony) · 仓库。Symphony turns project work into isolated, autonomous implementation runs, allowing teams to manage work instead of supervising coding agents.
- [Harmonist](https://github.com/GammaLabTechnologies/harmonist) · 仓库。Portable AI agent orchestration with mechanical protocol enforcement. 186 agents, zero runtime dependencies.
- [Hive](https://github.com/aden-hive/hive) · 仓库。Multi-Agent Harness for Production AI
- [thClaws](https://github.com/thClaws/thClaws) · 仓库。Open-source AI agent harness in native Rust — GUI, CLI, headless, and webapp from one binary. Multi-provider, MCP, skills, plugins, agent teams.
- [sandcastle](https://github.com/mattpocock/sandcastle) · 仓库。Orchestrate sandboxed coding agents in TypeScript with sandcastle.run()
- [bernstein](https://github.com/sipyourdrink-ltd/bernstein) · 仓库。Open-source AI agent governance. Write the rules declaratively, Bernstein enforces them and produces the verifiable, replayable record. Free, Apache-2.0. See live: https://demo.bernstein.run
- [Orca](https://github.com/stablyai/orca) · 仓库。Orca lets you run a fleet of bots with your own subscription (e.g. Claude Code, Grok, Agy, Codex). Available on desktop, mobile and remote runtime.
- [LoopX](https://github.com/huangruiteng/loopx) · 仓库。The control plane for 24/7 always-on agents. Turn long-horizon goals into verifiable results across Codex, Claude Code, and custom runtimes—from local SQLite to team scale.
- [Scion](https://github.com/GoogleCloudPlatform/scion) · 仓库。Contribute to GoogleCloudPlatform/scion development by creating an account on GitHub.
- [Sno Station](https://github.com/sno-ai/sno-station) · 仓库。When Claude Code hits its usage limit, Codex picks the task up from the same memory. Sno Station puts Codex, Claude Code, Cursor, Hermes Agent and OpenClaw on one squad: they hand work to…
- [Orchestrator](https://github.com/OrchestratorInc/agent-orchestrator) · 仓库。Plan, run and supervise fleets of agents from task to merged PR. Desktop (macOS, Windows, Linux) + iPhone & Android apps. Supports Claude Code, Codex & 35+ coding agents.
- [Kraft](https://github.com/itsOmidKarami/kraft) · 仓库。A local orchestrator that takes your coding agent from spec to pull request, stopping only when a decision is yours.
- [Friday](https://github.com/splashxmoon/friday-code) · 仓库。Run a swarm of AI agents with your claude, codex, etc including local models to help you build and ship faster.
- [agy-hq](https://github.com/zjshen14/agy-hq) · 仓库。Lightweight, proactive Personal Agent OS for Google Antigravity
- [Hermes Super Agent](https://github.com/JerryLiu369/hermes-super-agent) · 仓库。Hermes Super Agent — Hermes Agent plugin that runs your chat assistant like a secretary with background workers: responsive turns, briefed subagents, verified results, and a local SQLite task ledger.
- [builderz-labs/mission-control](https://github.com/builderz-labs/mission-control) · 仓库。Self-hosted control plane for AI agents: dispatch tasks, review runs, track spend, and operate OpenClaw, Claude Code, Codex, and other runtimes.

[返回学习索引](../README.md)
