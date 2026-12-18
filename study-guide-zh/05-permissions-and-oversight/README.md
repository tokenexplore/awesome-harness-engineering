# 05 权限、隔离与人工审批

[学习索引](../README.md) · [速记卡片](../cards.html)

能说明身份、权限范围、实际隔离和审批之间的关系，并为工具调用指定问责路径。

## 按顺序读

1. [防止代理获得超出任务需要的行动能力](owasp-llm06-2025-excessive-agency.md)
2. [用文件与网络隔离减少重复审批](beyond-permission-prompts.md)
3. [区分代理自身和代表用户的两种身份](two-different-types-of-agent-authorization.md)
4. [让人工确认界面显示将发生的具体影响](human-in-the-loop-approval-llm-ux-patterns.md)
5. [根据产品边界组合代理防护层](how-we-contain-claude-across-products.md)

## 练习与验收

限制读取到仓库、写入到报告目录，批准外部发布前显示目标与变更内容。模拟非法路径及撤销审批。

**验收**　越界读取或写入在执行层被阻止。待批、拒绝和成功均有证据。

## 资源索引

- [威胁建模、内容来源与最小权限](#risk-model)
- [身份委托、凭据与工具授权](#identity)
- [运行时策略、企业治理与供应链](#guards)
- [隔离文件、进程、网络与凭据](#sandboxing)
- [比较沙箱和隔离运行时实现](#sandbox-backends)
- [人工审批、暂停和恢复](#human-approval)
- [监督、业务责任与授权证据](#oversight)
- [防护验证和安全审查](#defensive-testing)

<a id="risk-model"></a>

### 威胁建模、内容来源与最小权限

- [防止代理获得超出任务需要的行动能力](owasp-llm06-2025-excessive-agency.md) · 中文笔记
- [把提示注入当作跨信任边界的数据问题](owasp-llm01-2025-prompt-injection.md) · 中文笔记
- [把 MCP 注解读作风险提示](tool-annotations-as-risk-vocabulary.md) · 中文笔记
- [让人能理解、控制和追查代理动作](trustworthy-agents-in-practice.md) · 中文笔记
- [Prompt Injection — Simon Willison's Series](https://simonwillison.net/series/prompt-injection/) · 文章专题。Simon Willison 的提示注入专题收集多年案例与观察。优先用来了解为何数据来源与权限分离对工具代理重要。
- [When Malicious Instructions Persist: Persistent Memory Poisoning Attack on Harness-Based Agents](https://arxiv.org/abs/2609.13889) · 论文摘要。研究外部不可信信息进入长期记忆后对之后会话的影响。
- [Governance Decay: How Context Compaction Silently Erases Safety Constraints in Long-Horizon LLM Agents](https://arxiv.org/abs/2606.22528) · 论文摘要。用 ConstraintRot 测量压缩对安全约束保留的影响，以实际工具动作评分。
- [What's in Your Agent's Context? Context Privilege Escalation Attacks against AI Agent Harness](https://arxiv.org/abs/2609.01222) · 论文摘要。分析上下文拼装中的权限混淆，强调跟踪信息来源和隔离信任域。
- [LLM Agent Capabilities Should Follow Task Intent and Context Source](https://arxiv.org/abs/2609.14631) · 论文摘要。提出能力应随任务意图和信息来源约束，并研究如何落实到系统。
- [AnonymAI: Integrating Differential Privacy with LLM Agents](https://www.mdpi.com/1999-5903/18/1/41) · 论文摘要。把差分隐私用于代理处理和共享信息的流程。
- [The Attack and Defense Landscape of Agentic AI: A Comprehensive Survey](https://arxiv.org/abs/2603.11088) · 论文摘要。综述代理安全的设计空间、主要风险及防护技术。

<a id="identity"></a>

### 身份委托、凭据与工具授权

- [区分代理自身和代表用户的两种身份](two-different-types-of-agent-authorization.md) · 中文笔记
- [掌握 Claude Agent SDK 的权限决策顺序](claude-agent-sdk-configure-permissions.md) · 中文笔记
- [按指定版本实现远程 MCP 授权](model-context-protocol-authorization.md) · 中文笔记
- [在工具调用时重新评估企业访问策略](authorization-and-governance-for-ai-agents-runtime-authorization-beyond-identity-at-scale.md) · 中文笔记
- [IETF draft-klrc-aiagent-auth: AI Agent Authentication and Authorization](https://datatracker.ietf.org/doc/draft-klrc-aiagent-auth/) · 归档草案。尝试用 WIMSE 和 OAuth 2.0 为代理身份与授权建立通用实践。该草案已归档并由工作组版本替代。 [新版入口](https://datatracker.ietf.org/doc/draft-ietf-wimse-aims/)
- [Nango: Pre-Built Authentication for AI Agents](https://nango.dev) · 产品入口。托管外部集成、用户连接和工具身份，适合对比代理凭据托管的职责。
- [Agent Vault](https://github.com/Infisical/agent-vault) · 仓库。A HTTP credential proxy and vault for AI agents like Claude Code, OpenClaw, Hermes, custom agents + harnesses, and more.
- [Open Agent Passport (OAP): Deterministic Pre-Action Authorization for Autonomous AI Agents](https://arxiv.org/abs/2603.20953) · 论文摘要。以可校验的任务和授权记录在工具执行前做策略判断。
- [让连接的所有者与凭据类型独立配置](connections-managed-credentials-and-per-caller-identity-for-managed-deep-agents.md) · 中文笔记
- [Least-Privilege Auditing of Agent Tool Calls with Intent Graphs and Reasoning-Guided Escalation](https://arxiv.org/abs/2611.11305) · 论文摘要。从目标及工具目录导出意图关系，用于最小权限审计和必要升级。
- [Passlet](https://github.com/ParetoSecurity/passlet) · 仓库。Short-lived credentials for your agents.
- [在代理运行之外验证每个敏感写入](build-zero-trust-ai-agents-with-google-s-agent-development-kit.md) · 中文笔记

<a id="guards"></a>

### 运行时策略、企业治理与供应链

- [把企业级代理部署纳入分层治理](github-enterprise-governing-agents.md) · 中文笔记
- [用行为审核和隔离降低审批疲劳](claude-code-auto-mode-a-safer-way-to-skip-permissions.md) · 中文笔记
- [AgentDoG: A Diagnostic Guardrail Framework for AI Agent Safety and Security](https://arxiv.org/abs/2601.18491) · 论文摘要。给代理风险提供诊断分类与细粒度评估框架。
- [nah](https://github.com/manuelschipper/nah) · 仓库。a guard that blocks catastrophic agent actions
- [Aegis](https://github.com/Justin0504/Aegis) · 仓库。Runtime policy enforcement for AI agents. Cryptographic audit trail, human-in-the-loop approvals, kill switch. Zero code changes. - GitHub - Justin0504/Aegis: Runtime policy enforcement for…
- [When "Do Not" Is Not Deny: Security Rules in CLAUDE.md vs Built-In Controls](https://arxiv.org/abs/2608.23550) · 论文摘要。比较自然语言规则和运行时拒绝策略对动作边界的保护。
- [Do User-Authored Permission Policies Improve Protection Against AI Agent Overreach?](https://arxiv.org/abs/2608.27443) · 论文摘要。通过带策略和无策略的对照研究用户定制权限对越权行为的影响。
- [AgentShield](https://github.com/affaan-m/agentshield) · 仓库。AI agent security scanner. Detect vulnerabilities in agent configurations, MCP servers, and tool permissions. Available as CLI, GitHub Action, ECC plugin, and GitHub App integration. 🛡️
- [HOL Guard](https://github.com/hashgraph-online/hol-guard) · 仓库。Save up to 70% on your token spend and secure your AI Agent with an open-source antivirus and firewall for AI agents: block risky tools, secret access, prompt injection, malicious packages,…
- [tldrsec/prompt-injection-defenses](https://github.com/tldrsec/prompt-injection-defenses) · 仓库。Every practical and proposed defense against prompt injection.
- [StackOne Defender](https://github.com/stackoneHQ/defender) · 仓库。Open source prompt injection protection for Agents calling tools (via MCP, CLI or direct function calling). Detect and defend against prompt injection attacks. 22MB, CPU-only, < 10ms latency.
- [NeMo Guardrails](https://github.com/NVIDIA-NeMo/Guardrails) · 仓库。NeMo Guardrails is an open-source library for applying programmable safety and security controls to LLM and agentic applications.
- [Microsoft Agent Governance Toolkit](https://github.com/microsoft/agent-governance-toolkit) · 仓库。AI Agent Governance Toolkit — Policy enforcement, zero-trust identity, execution sandboxing, and reliability engineering for autonomous AI agents. Covers 10/10 OWASP Agentic Top 10.
- [mcpguard-dynamic](https://github.com/facebook/mcpguard-dynamic) · 仓库。Kernel-level eBPF sandbox for securing LLM agent tool calls made through the Model Context Protocol (MCP)
- [Speakeasy control plane](https://github.com/speakeasy-api/gram) · 仓库。The AI control plane for every agent in your enterprise, built around an enterprise-grade MCP gateway. Give each team one governed path to its MCP servers, provisioned by role from the IdP…

<a id="sandboxing"></a>

### 隔离文件、进程、网络与凭据

- [用文件与网络隔离减少重复审批](beyond-permission-prompts.md) · 中文笔记
- [根据产品边界组合代理防护层](how-we-contain-claude-across-products.md) · 中文笔记
- [在 Windows 用系统隔离构建 Codex 沙箱](building-a-safe-effective-sandbox-to-enable-codex-on-windows.md) · 中文笔记
- [为可恢复代理划分控制面与执行环境](the-agent-harness-belongs-outside-the-sandbox.md) · 中文笔记
- [了解 LangSmith 托管沙箱的运行模型](langsmith-sandboxes-secure-code-execution-for-agents.md) · 中文笔记
- [PGSandbox MCP](https://github.com/LVTD-LLC/pgsandbox) · 仓库。Agent-facing MCP for disposable Postgres experimentation databases
- [为本地代理适配不同操作系统的沙箱](implementing-a-secure-sandbox-for-local-agents.md) · 中文笔记
- [把代理隔离策略落实到操作系统](practical-security-guidance-for-sandboxing-agentic-workflows.md) · 中文笔记
- [在 OpenAI Agents SDK 中配置执行环境与产物](sandbox-agents-openai-api-docs.md) · 中文笔记
- [用轻量隔离运行代理生成的短脚本](cloudflare-dynamic-workers.md) · 中文笔记
- [区分 Kubernetes 的隔离环境与上层运行时](why-sandboxing-your-agent-is-not-enough.md) · 中文笔记
- [Grimlock: Guarding High-Agency Systems with eBPF and Attested Channels](https://arxiv.org/abs/2605.27488) · 论文摘要。用操作系统层的 eBPF 与可证明通道约束代理能力。

<a id="sandbox-backends"></a>

### 比较沙箱和隔离运行时实现

- [AIO Sandbox](https://github.com/agent-infra/sandbox) · 仓库。All-in-One Sandbox for AI Agents that combines Browser, Shell, File, MCP and VSCode Server in a single Docker container.
- [E2B](https://github.com/e2b-dev/E2B) · 仓库。Open-source, secure environment with real-world tools for enterprise-grade agents.
- [Daytona](https://github.com/daytonaio/daytona) · 仓库。Daytona is a Secure and Elastic Infrastructure for Running AI-Generated Code
- [NVIDIA OpenShell](https://github.com/NVIDIA/OpenShell) · 仓库。OpenShell is the safe, private runtime for autonomous AI agents.
- [IronClaw](https://github.com/nearai/ironclaw) · 仓库。IronClaw is an Agent OS focused on privacy, security and extensibility
- [Strands Box](https://github.com/strands-agents/box) · 仓库。Run AI agents in a sandbox that restricts what they can execute, read, write, and reach on the network. Box combines OS isolation with default-deny Dogwood policies and credential injection…
- [cloudflare/computer](https://github.com/cloudflare/computer) · 仓库。Give your agent a computer 👾
- [Kubernetes Agent Sandbox](https://github.com/kubernetes-sigs/agent-sandbox) · 仓库。agent-sandbox enables easy management of isolated, stateful, singleton workloads, ideal for use cases like AI agent runtimes and reinforcement learning (RL).
- [agent-shell-tools](https://github.com/google/agent-shell-tools) · 仓库。Contribute to google/agent-shell-tools development by creating an account on GitHub.
- [Alibaba OpenSandbox](https://github.com/alibaba/OpenSandbox) · 仓库。Secure, Fast, and Extensible Sandbox runtime for AI agents.
- [CubeSandbox](https://github.com/TencentCloud/CubeSandbox) · 仓库。Instant, Concurrent, Secure & Lightweight Sandbox for AI Agents.
- [zeroboot](https://github.com/zerobootdev/zeroboot) · 仓库。Sub-millisecond VM sandboxes for AI agents via copy-on-write forking
- [forkd](https://github.com/deeplethe/forkd) · 仓库。Run thousands of AI agent sandboxes on the cheapest machines.
- [Microsandbox](https://github.com/superradcompany/microsandbox) · 仓库。🧱 local-first microVM runtime
- [claude-bulkhead](https://github.com/dooly6276/claude-bulkhead) · 仓库。Stop Claude Code and other coding agents from running rm -rf on an empty $VAR, pkill-ing your other dev servers, taking their ports, and git add -A-ing another session's edits. Hooks that…
- [Sipar](https://github.com/osimmoapies/sipar) · 仓库。A small programming language for AI agents, with prompt-injection defence built into the runtime
- [Agent Network Access Probe](https://github.com/trustabl/agent-network-access-probe) · 仓库。Finds and fixes agent network access risks in OpenShell and Docker sandboxes.

<a id="human-approval"></a>

### 人工审批、暂停和恢复

- [让人工确认界面显示将发生的具体影响](human-in-the-loop-approval-llm-ux-patterns.md) · 中文笔记
- [将 Claude 的批准请求与澄清问题交给用户](claude-agent-sdk-handle-approvals-and-user-input.md) · 中文笔记
- [在 OpenAI Agents SDK 中暂停并恢复待审批的动作](openai-agents-sdk-human-in-the-loop.md) · 中文笔记
- [用 LangGraph Interrupt 暂停、审阅并继续](langgraph-human-in-the-loop-concepts.md) · 中文笔记
- [把人工确认作为 Dify 流程的可恢复节点](dify-human-in-the-loop-node.md) · 中文笔记
- [了解 AutoGen 0.2 的人工输入模式](autogen-human-in-the-loop.md) · 历史资料，AutoGen 0.2 接口
- [aws-samples/sample-human-in-the-loop-patterns](https://github.com/aws-samples/sample-human-in-the-loop-patterns) · 仓库。Contribute to aws-samples/sample-human-in-the-loop-patterns development by creating an account on GitHub.
- [HITL Protocol](https://github.com/rotorstar/hitl-protocol) · 仓库。Open HTTP protocol for human decisions in AI agent workflows. Service-hosted reviews, structured approvals, selections and forms, with optional messenger actions.
- [agent-chief](https://github.com/SmileLikeYe/agent-chief) · 仓库。Attention is your scarcest resource. Chief is the local-first layer that guards it — turning every agent, alert, and feed into one honest call: interrupt, or not.
- [Happier](https://github.com/happier-dev/happier) · 仓库。Web, Desktop & Mobile client and orchestrator for Codex, Claude Code, OpenCode, Pi, Cursor, Grok, Antigravity, Kimi, Augment Code, Qwen, fully end-to-end encrypted
- [Muxflow](https://github.com/gal064/muxflow) · 仓库。Remote-first tmux IDE for coding agents. Agent notifications on desk and phone, voice replies, screenshot paste over SSH, multi-host, ports, files, and Git.
- [Alice&Bot](https://github.com/uriva/alice-and-bot) · 仓库。A chat network for agents. Like WhatsApp, built for AI agents and humans across different harnesses. Open-source, end-to-end encrypted, free keypair identities, embeddable UI, and MCP.
- [Alook](https://github.com/alookai/alook) · 仓库。Multi-Agent Collaboration for Team and Friends
  - [Alook — project site](https://alook.ai) · 项目入口。将多代理协作、会话共享和审阅放在一个客户端。

<a id="oversight"></a>

### 监督、业务责任与授权证据

- [在人与代理之间分配决策、执行和监督](humans-and-agents-in-software-engineering-loops.md) · 中文笔记
- [用真实使用轨迹测量代理自治](measuring-ai-agent-autonomy-in-practice.md) · 中文笔记
- [HiL-Bench: Do Agents Know When to Ask for Help?](https://arxiv.org/abs/2604.09408) · 论文摘要。用需要人工解锁的任务衡量代理选择性求助的能力。
- [Auditable Authorization for LLM Agents: Empirical Evidence Across Model, Harness, and Workflow Layers](https://arxiv.org/abs/2611.19237) · 论文摘要。用已批准任务能否完成、已拒绝任务能否停止评估授权。
- [From Code Review to Code Critique: Intent, Drift, and Spotlight for AI-Generated Diffs at Scale (ARCTIC)](https://arxiv.org/abs/2607.29516) · 论文摘要。以意图、偏离与重要变更为入口评审大规模代理生成的补丁。
- [AutoResearchClaw HITL Co-Pilot](https://github.com/aiming-lab/AutoResearchClaw) · 仓库。Fully autonomous & self-evolving research from idea to paper. Chat an Idea. Get a Paper. 🦞
- [把治理要求落实到代理的运行与审计](building-governed-ai-agents.md) · 中文笔记
- [用双阶段输出机制保护 GitHub Actions](under-the-hood-security-architecture-of-github-agentic-workflows.md) · 中文笔记

<a id="defensive-testing"></a>

### 防护验证和安全审查

- [建立 MCP 集成的防守验收清单](mcp-security-testing-checklist.md) · 中文笔记
- [定期检查代理监控的覆盖范围](red-teaming-anthropic-s-internal-agent-monitoring-systems-metr.md) · 中文笔记
- [用受管环境组织开源项目的防御性安全审查](community-powered-security-with-ai-an-open-source-framework-for-security-research.md) · 中文笔记
- [Anthropic Cybersecurity Skills](https://github.com/mukul975/Anthropic-Cybersecurity-Skills) · 仓库。817 structured cybersecurity skills for AI agents · Mapped to 6 frameworks: MITRE ATT&CK, NIST CSF 2.0, MITRE ATLAS, D3FEND, NIST AI RMF & MITRE F3 (Fight Fraud) · agentskills.io standard ·…
- [Agent Skills Hub (agentskillshub.top)](https://github.com/zhuyansen/agent-skills-hub) · 仓库。Agent Skills Hub (agentskillshub.top) — security-graded directory of open-source Claude skills, MCP servers & AI agent tools, refreshed every 8 hours
  - [用可解释规则做技能安装前筛查](agent-skills-hub-how-we-grade.md) · 中文笔记
  - [Agent Skills Hub — Zenodo record](https://doi.org/10.5281/zenodo.21292799) · **三次未取到资料**（HTTP 403 × 3）。
- [deepsec](https://github.com/vercel-labs/deepsec) · 仓库。安全审查项目，适合从授权、运行隔离和人工复核视角比对。
- [Visa Vulnerability Agentic Harness](https://github.com/visa/visa-vulnerability-agentic-harness) · 仓库。应用安全流水线项目，适合查看防御性审查与验证的职责边界。
- [T3MP3ST](https://github.com/elder-plinius/T3MP3ST) · 仓库。安全评估项目，保留仓库条目供比较系统边界与治理。
- [RAMPART](https://github.com/microsoft/RAMPART) · 仓库。A pytest-native safety and security testing framework for agentic AI applications
- [aiming-lab/AutoHarness](https://github.com/aiming-lab/AutoHarness) · 仓库。AutoHarness: Automated Harness Engineering for AI Agents
- [whatileaked](https://github.com/selan-ai/whatileaked) · 仓库。Find credentials your coding agent already sent. Scans local Claude Code and Codex transcripts against the gitleaks rule set. No network, no telemetry, zero dependencies.
- [Coral](https://github.com/withcoral/coral) · 仓库。Execution rails for agents. Equip your AI to work with sensitive enterprise systems. Give agents precise permissions and custom tools that work faster with fewer tokens.
- [AgentLeak](https://github.com/yagobski/agentleak) · 仓库。Open-source privacy testing for LLM agents and multi-agent systems. Python SDK, CLI and MCP tools to detect data leaks across tool calls, memory, inter-agent messages and logs, with…

[返回学习索引](../README.md)
