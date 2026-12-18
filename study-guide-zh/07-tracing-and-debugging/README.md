# 07 追踪、调试与故障归因

[学习索引](../README.md) · [速记卡片](../cards.html)

能从一次任务的 trace 找到首次异常，区分配置、上下文、权限、工具和评分器的失误。

## 按顺序读

1. [在代理、检索与工具之间传递 Trace Context](distributed-tracing-for-agentic-workflows-with-opentelemetry.md)
2. [从长轨迹定位第一处关键错误](agentrx-systematic-debugging-for-ai-agents.md)
3. [Claude Code 质量下降的三条因果链](an-update-on-recent-claude-code-quality-reports.md)
4. [从约四千条失败中区分提示冲突与难任务](why-ai-coding-agents-actually-fail-it-s-not-the-model.md)

## 练习与验收

给代理、工具与验收记录统一 run ID。让某个工具超时，定位失败的 span 及后续状态。

**验收**　仅凭日志可以定位首次失败、实际副作用、停止原因与复跑参数。

## 资源索引

- [以分布式追踪还原调用链](#tracing)
- [观测平台、信号与事件工具](#telemetry)
- [复现、定位根因与回放](#debugging)

<a id="tracing"></a>

### 以分布式追踪还原调用链

- [在代理、检索与工具之间传递 Trace Context](distributed-tracing-for-agentic-workflows-with-opentelemetry.md) · 中文笔记
- [把 Temporal 的执行历史和 Braintrust 的模型追踪关联](building-observable-ai-agents-temporal-now-integrates-with-braintrust.md) · 中文笔记
- [在 BigQuery 分析代理的交互和执行事件](introducing-bigquery-agent-analytics.md) · 中文笔记
- [OTel GenAI Semantic Conventions](https://opentelemetry.io/docs/specs/semconv/gen-ai/) · 已迁移规范。OpenTelemetry 将生成式 AI 的事件、指标及模型调用追踪约定迁移到独立仓库。 [新版入口](https://github.com/open-telemetry/semantic-conventions-genai)
- [OpenLLMetry](https://github.com/traceloop/openllmetry) · 仓库。Open-source observability for your GenAI or LLM application, based on OpenTelemetry
- [AgentSight / AgentPProf](https://github.com/eunomia-bpf/agentsight) · 仓库。lightweight system-level observability for AI Agents
  - [AgenticOS — companion paper](https://arxiv.org/abs/2609.20301) · 论文摘要。提出统一代理语义操作栈，将系统资源使用关联到执行轨迹。
- [agentacct](https://github.com/mikehasa/agentacct) · 仓库。See what your coding agents did and what it cost. Breaks each task down into work steps — tools used, files changed, tests run, time and tokens spent. Local-first dashboard for Claude Code,…
- [TraceMetis](https://github.com/Tencent/TraceMetis) · 仓库。TraceMetis is a framework for understanding what agents do from raw traces
- [mcpsnoop](https://github.com/kerlenton/mcpsnoop) · 仓库。Wireshark for MCP. A transparent proxy between your AI client and MCP server. Watch every call live in your terminal, fail CI on what it finds, export OpenTelemetry spans.

<a id="telemetry"></a>

### 观测平台、信号与事件工具

- [AEGIS](https://github.com/antropos17/Aegis) · 仓库。Monitor AI coding agents on Windows. See processes, file activity and network connections for Claude Code, Codex, Cursor and more. Local monitoring with no plugins or subscription.
- [Arize Phoenix](https://github.com/Arize-ai/phoenix) · 仓库。AI Observability & Evaluation
- [Opik](https://github.com/comet-ml/opik) · 仓库。Debug, evaluate, and monitor your LLM applications, RAG systems, and agentic workflows with comprehensive tracing, automated evaluations, and production-ready dashboards.
- [Langfuse](https://github.com/langfuse/langfuse) · 仓库。🪢 Open source AI engineering platform: AI Gateway, agent observability, evals, and prompt/skill management, built on OpenTelemetry. One open platform for every AI call and every agent.…
- [Weights & Biases Weave](https://github.com/wandb/weave) · 仓库。Weave is a toolkit for developing AI-powered applications, built by Weights & Biases.
- [Pydantic Logfire](https://github.com/pydantic/logfire) · 仓库。AI observability platform for production LLM and agent systems.
- [Helicone](https://github.com/Helicone/helicone) · 仓库。🧊 Open source LLM observability platform. One line of code to monitor, evaluate, and experiment. YC W23 🍓
- [OpenObserve: Unified Observability for LLM Agents](https://openobserve.ai/) · 项目入口。提供日志、指标及 traces 的集中收集与关联，可用于比较代理和基础设施侧的故障信号。
- [Braintrust](https://www.braintrust.dev) · 产品入口。将轨迹、多样本评估与发布前质量验证连在一起。
- [Future AGI](https://github.com/future-agi/future-agi) · 仓库。Open-source, end-to-end platform for evaluating, observing, and improving LLM and AI agent applications. Tracing · Evals · Simulations · Datasets · Gateway · Guardrails. Self-hostable. Apache 2.0.
- [AgentOps](https://github.com/AgentOps-AI/agentops) · 仓库。Python SDK for AI agent monitoring, LLM cost tracking, benchmarking, and more. Integrates with most LLMs and agent frameworks including CrewAI, Agno, OpenAI Agents SDK, Langchain, Autogen,…
- [claude-devtools](https://github.com/matt1398/claude-devtools) · 仓库。The missing DevTools for Claude Code — inspect session logs, tool calls, token usage, subagents, and context window in a visual UI. Free, open source.
- [AgentPrism](https://github.com/evilmartians/agent-prism) · 仓库。React components for visualizing traces from AI agents

<a id="debugging"></a>

### 复现、定位根因与回放

- [Claude Code 质量下降的三条因果链](an-update-on-recent-claude-code-quality-reports.md) · 中文笔记
- [从长轨迹定位第一处关键错误](agentrx-systematic-debugging-for-ai-agents.md) · 中文笔记
- [在 LangSmith 追踪复杂代理的失败](debugging-deep-agents-with-langsmith.md) · 中文笔记
- [从约四千条失败中区分提示冲突与难任务](why-ai-coding-agents-actually-fail-it-s-not-the-model.md) · 中文笔记
- [用 Claude Code 的命令参考定位环境问题](claude-code-doctor.md) · 中文笔记
- [在 Copilot 编码任务结束前后查看执行记录](more-visibility-into-copilot-coding-agent-sessions.md) · 中文笔记
- [Syncause/debug-skill](https://github.com/Syncause/debug-skill) · 仓库。Agent debugging skill. Stop AI debugging guesswork with runtime evidence.
- [AgentTrace: Causal Graph Tracing for Root Cause Analysis in Multi-Agent Systems](https://arxiv.org/abs/2603.14688) · 论文摘要。用因果图记录多代理轨迹，事后定位失败传播的起点。
- [TraceCoder: A Trace-Driven Multi-Agent Framework for Automated Debugging of LLM-Generated Code](https://arxiv.org/abs/2602.06875) · 论文摘要。通过观察、分析和修复角色，研究基于执行证据的自动调试。
- [Where LLM Agents Fail and How They Can Learn From Failures (AgentDebug)](https://arxiv.org/abs/2509.25370) · 论文摘要。建立涵盖记忆、规划、动作与反思的代理错误分类。
- [Characterizing Faults in Agentic AI](https://arxiv.org/abs/2603.06847) · 论文摘要。从公开项目的问题和 PR 归纳代理系统的症状与根因。
- [AgentStepper: Interactive Debugging of Software Development Agents](https://arxiv.org/abs/2602.06593) · 论文摘要。提供可断点和检查状态的交互式编码代理调试方法。
- [mindwalk](https://github.com/cosmtrek/mindwalk) · 仓库。A visualization tool that replays coding-agent sessions on a 3D map of your codebase.
- [Better Harness](https://github.com/QoderAI/better-harness) · 仓库。An open-source Harness Engineering platform for coding agents—define harnesses as code, run controlled experiments, inspect evidence, and compare outcomes. Turn task evidence into…
- [From Failed Trajectories to Reliable LLM Agents: Diagnosing and Repairing Harness Flaws](https://arxiv.org/abs/2606.06324) · 论文摘要。从失败轨迹诊断脚手架缺陷，并比较修复前后的任务表现。

[返回学习索引](../README.md)
