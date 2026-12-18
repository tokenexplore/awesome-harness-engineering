# 10 生产落地、运营与成本

[学习索引](../README.md) · [速记卡片](../cards.html)

能衡量任务交付、可恢复性、隔离、预算与上线后质量，理解新一代托管 Harness 的运行边界。

## 按顺序读

1. [把会话、推理循环与沙箱拆成独立服务](scaling-managed-agents-decoupling-the-brain-from-the-hands.md)
2. [用 Stripe Minions 看稳定的大规模后台编码](minions-stripe-s-one-shot-end-to-end-coding-agents-part-2.md)
3. [用事件处置串起 Azure SRE Agent](how-we-build-azure-sre-agent-with-agentic-workflows.md)
4. [把调用预算映射到每次成功交付的成本](finops-for-agents-loop-limits-tool-call-caps-and-the-new-unit-economics.md)
5. [让版本控制能承载高并行的代理工作区](redesigning-source-control-at-anthropic.md)

## 练习与验收

将坏链检查改为定时执行，配置并发、预算、超时、警报和明确的停用方式。回放一次过去的失败。

**验收**　可说明每次成功成本、维护人、故障恢复方式，以及出现质量或权限异常时何时暂停。

## 资源索引

- [实际交付、运维与质量反馈](#production-case-studies)
- [部署边界、控制面与治理](#deployment)
- [成本、延迟和容量边界](#economics)
- [大规模工作区、源代码与版本](#workspaces-at-scale)
- [行业报告与实践趋势](#reports)

<a id="production-case-studies"></a>

### 实际交付、运维与质量反馈

- [用事件处置串起 Azure SRE Agent](how-we-build-azure-sre-agent-with-agentic-workflows.md) · 中文笔记
- [让多日 ML 实验可以休眠和恢复](ranking-engineer-agent-rea-meta-s-autonomous-ai-system-for-ads-ranking.md) · 中文笔记
- [拆解企业内部编码代理 Open SWE](open-swe-an-open-source-framework-for-internal-coding-agents.md) · 中文笔记
- [用 Stripe Minions 看稳定的大规模后台编码](minions-stripe-s-one-shot-end-to-end-coding-agents-part-2.md) · 中文笔记
- [用有证据的搜索流程优化 GPU 程序](kernelevolve-how-meta-s-ranking-engineer-agent-optimizes-ai-infrastructure.md) · 中文笔记
- [从部署后的异常触发诊断和修复提议](how-my-agents-self-heal-in-production.md) · 中文笔记
- [让代码安全审查的证据跨模型复用](building-an-agentic-harness-that-outlasts-the-model.md) · 中文笔记
- [用历史事件回放测试生产可靠性](backtesting-ai-agents-how-sre-teams-prove-reliability-before-production.md) · 中文笔记

<a id="deployment"></a>

### 部署边界、控制面与治理

- [把会话、推理循环与沙箱拆成独立服务](scaling-managed-agents-decoupling-the-brain-from-the-hands.md) · 中文笔记
- [把 Claude Managed Agents 的工具执行留在自有环境](claude-managed-agents-self-hosted-sandboxes-and-mcp-tunnels.md) · 中文笔记
  - [用 MCP 隧道连接私网工具服务](claude-platform-mcp-tunnels.md) · 中文笔记
- [为生产试点定义业务和运行验收](ai-agent-scaling-gap-pilot-to-production-march-2026.md) · 中文笔记
- [5 Production Scaling Challenges for Agentic AI in 2026](https://machinelearningmastery.com/5-production-scaling-challenges-for-agentic-ai-in-2026/) · **三次未取到资料**（HTTP 403 × 3）。
- [为不同编码代理模式准备执行基础设施](agentic-development-what-it-means-for-engineering-infrastructure-in-2026.md) · 中文笔记
- [Amazon Bedrock AgentCore](https://aws.amazon.com/bedrock/agentcore/) · 产品入口。AWS 托管代理平台，范围含执行、工具集成、身份、观测和持续质量。
- [通过私有目录发布和发现可用代理能力](aws-agent-registry-for-centralized-agent-discovery-and-governance.md) · 中文笔记
- [按生产生命周期组织代理设计](a-dev-s-guide-to-production-ready-ai-agents.md) · 中文笔记
- [把工具身份和访问策略纳入统一平台](enhanced-tool-governance-in-vertex-ai-agent-builder.md) · 中文笔记
- [从治理视角拆解 Managed Agent 的控制面](what-is-an-agent-harness-running-governed-managed-agents-in-production.md) · 中文笔记
- [truefoundry/trueforge](https://github.com/truefoundry/trueforge) · 仓库。The open-source agent harness - the runtime layer that turns an LLM into a working agent.
- [为每次模型、工具和代理调用落实企业治理](building-governed-agents-a-framework-for-cost-control-and-compliance.md) · 中文笔记
- [AgentScope Runtime](https://github.com/agentscope-ai/agentscope-runtime) · 仓库。A production-ready runtime framework for agent apps with secure tool sandboxing, Agent-as-a-Service APIs, scalable deployment, full-stack observability, and broad framework compatibility.
- [kvcache-ai/AgentENV](https://github.com/kvcache-ai/AgentENV) · 仓库。AgentENV (AENV) is a distributed platform for running agent environments at scale.

<a id="economics"></a>

### 成本、延迟和容量边界

- [把调用预算映射到每次成功交付的成本](finops-for-agents-loop-limits-tool-call-caps-and-the-new-unit-economics.md) · 中文笔记
- [从成本拆分识别代理运行中的浪费](ai-agent-cost-optimization-guide-2026-reduce-spend-by-60-80.md) · 中文笔记
- [Harnessing LLMs as Agents: What Does It Cost?](https://arxiv.org/abs/2610.02488) · 论文摘要。用资源受限的 LAM 抽象分开比较模型与执行策略的成本。
- [The Harness Effect: How Orchestration Design Sets the Token Economics of Enterprise Agentic AI](https://arxiv.org/abs/2607.06906) · 论文摘要。讨论编排方式在不同工作流中如何决定 token 消耗和单位经济性。
- [System Optimizations for Cost-Efficient Agent Harnesses](https://arxiv.org/abs/2611.12122) · 论文摘要。关注 Harness 的系统开销，比较降低任务总体成本的运行时措施。
- [AgentCgroup: Understanding and Controlling OS Resources of AI Agents](https://arxiv.org/abs/2602.09345) · 论文摘要。研究沙箱中进程、内存等系统资源的使用及其对容量管理的影响。
- [getagentseal/codeburn](https://github.com/getagentseal/codeburn) · 仓库。Free, local tool to track AI coding token usage and cost across 37 tools and agents (Claude Code, Cursor, Codex, Gemini and more), by model, project, and task. npx codeburn
- [LiteLLM](https://github.com/BerriAI/litellm) · 仓库。The fastest, litest AI Gateway. Rust core with Python SDK. Call 100+ LLM APIs in OpenAI (or native) format with cost tracking, guardrails, load balancing, and logging \[Bedrock, Azure,…
- [OmniRoute: Multi-Provider LLM Gateway](https://github.com/diegosouzapw/OmniRoute) · 仓库。~11.8B free tokens a month. 516 providers, 78 with free access. 304 free models. One OpenAI-compatible endpoint. Smart routing, quota-aware fallback, caching, token compression, encrypted…
- [OpenSquilla](https://github.com/opensquilla/opensquilla) · 仓库。OpenSquilla — Token-Efficient AI Agent with same budget, higher intelligence density
- [HarnessRouter](https://github.com/HarnessRouter/harnessrouter) · 仓库。HarnessRouter Community Edition: the self-hosted, Apache-2.0 edition of the unified interface for agent harnesses. Run Codex, Claude Code, Hermes, PI, DSH, and more through one API, with…
- [eve](https://github.com/vercel/eve) · 仓库。The Open Framework for Building Agents
- [Mingle](https://github.com/earayu/Mingle) · 仓库。Bring your agent companion into the chat apps you already use. Runs on your machine, no server.

<a id="workspaces-at-scale"></a>

### 大规模工作区、源代码与版本

- [让版本控制能承载高并行的代理工作区](redesigning-source-control-at-anthropic.md) · 中文笔记

<a id="reports"></a>

### 行业报告与实践趋势

- [2026 编码代理趋势报告](2026-agentic-coding-trends-report.md) · 中文笔记
- [用实验和维护纪律减少 Harness 漂移](the-state-of-ai-harness-engineering-2026.md) · 中文笔记
- [辨认年度调查入口的版本变化](state-of-agent-engineering-2026.md) · 历史资料，入口现已更新至 2027 版

[返回学习索引](../README.md)
