# 04 工具、Skills 与通信协议

[学习索引](../README.md) · [速记卡片](../cards.html)

能设计模型可用的工具契约，区分工具执行、按需过程知识和宿主间通信。

## 按顺序读

1. [把工具当作面向代理的交互接口](writing-effective-tools-for-agents.md)
2. [走通 OpenAI Function Calling 的五步协议](function-calling-openai-docs.md)
3. [理解 MCP 的宿主、客户端与服务器角色](model-context-protocol.md)
4. [组合技能、Shell 和压缩支持长程执行](shell-skills-compaction-tips-for-long-running-agents.md)
5. [按交互边界选择 Agent 协议](developer-s-guide-to-ai-agent-protocols.md)

## 练习与验收

给坏链检查工具定义结构化输入输出，区分网络请求异常、目标返回失效和检查成功。将操作流程写成短技能。

**验收**　模型能选对工具。调用者可区分业务发现与程序错误，并复现输出。

## 资源索引

- [工具名称、输入输出和错误契约](#tool-contracts)
- [工具组合、检索和渐进披露](#tool-execution)
- [MCP 接入、传输和运行机制](#mcp-integration)
- [连接器和能力发现](#connectors)
- [跨代理、应用及交互协议](#interoperability)
- [用 Skills 交付可复用做法](#skill-authoring)

<a id="tool-contracts"></a>

### 工具名称、输入输出和错误契约

- [把工具当作面向代理的交互接口](writing-effective-tools-for-agents.md) · 中文笔记
- [分开记录工具执行失败和检查发现异常](a-failed-network-check-is-a-finding-not-a-tool-crash.md) · 中文笔记
- [理解 Claude 的客户端与服务器工具语义](tool-use-claude-api-docs.md) · 中文笔记
- [走通 OpenAI Function Calling 的五步协议](function-calling-openai-docs.md) · 中文笔记
- [outlines](https://github.com/dottxt-ai/outlines) · 仓库。Structured Outputs
- [instructor](https://python.useinstructor.com/) · 工具库。用 Pydantic schema 校验结构化输出，并可将校验失败反馈给模型重试。
- [The Devil Is in the Interface: Evaluating How Tool Architecture Shapes Coding Agent Behavior](https://arxiv.org/abs/2608.11386) · 论文摘要。以不同工具形状比较编码代理的行为和最终产物。
- [Idempotency Is Not Recovery: A Fault-Injection Study of Language-Model Agent Tool Actions](https://arxiv.org/abs/2611.23353) · 论文摘要。用故障注入区分请求重试、实际完成与未知副作用，衡量恢复能力。

<a id="tool-execution"></a>

### 工具组合、检索和渐进披露

- [让 Claude 按需发现和加载工具定义](tool-search-tool-claude-api-docs.md) · 中文笔记
- [在受限执行环境处理 MCP 的大批量数据](code-execution-with-mcp-building-more-efficient-agents.md) · 中文笔记
- [Scaling Parallel Tool Calling for Efficient Deep Research](https://arxiv.org/abs/2602.07359) · 论文摘要。控制并行工具次数，比较搜索广度、推理深度与结果质量。
- [EigentSearch-Q+](https://arxiv.org/abs/2604.07927) · 论文摘要。给搜索代理提供查询规划和证据加工工具，改善检索中的选择过程。
- [TopoCurate: Modeling Interaction Topology for Tool-Use Agent Training](https://arxiv.org/abs/2603.01714) · 论文摘要。把同一任务的多条执行轨迹组织为交互拓扑，用于工具使用训练。
- [tui-use](https://github.com/onesuper/tui-use) · 仓库。tui-use lets agents interact with programs that expect a human at the keyboard — REPLs, debuggers, TUI apps, and anything else bash can't reach.
- [CLI-Anything](https://github.com/HKUDS/CLI-Anything) · 仓库。"CLI-Anything: Making ALL Software Agent-Native" -- CLI-Hub: https://clianything.cc/
- [zerolang](https://github.com/vercel-labs/zerolang) · 仓库。The toolchain for agent-written machine code
- [CLI Printing Press](https://github.com/mvanhorn/cli-printing-press) · 仓库。Every API has a secret identity. This finds it, absorbs every feature from every competing tool, then builds the GOAT CLI — designed for AI agents first, with SQLite sync, offline search,…
- [Firecrawl](https://github.com/firecrawl/firecrawl-mcp-server) · 仓库。Official Firecrawl MCP server, the context API for AI agents: search, scrape, and interact with the web, plus parse, crawl, map, Agent and Monitor, from any MCP client.

<a id="mcp-integration"></a>

### MCP 接入、传输和运行机制

- [理解 MCP 的宿主、客户端与服务器角色](model-context-protocol.md) · 中文笔记
- [modelcontextprotocol/servers](https://github.com/modelcontextprotocol/servers) · 仓库。Model Context Protocol Reference Servers
- [microsoft/playwright-mcp](https://github.com/microsoft/playwright-mcp) · 仓库。Playwright MCP server
- [Chrome DevTools MCP](https://github.com/ChromeDevTools/chrome-devtools-mcp) · 仓库。Chrome DevTools for coding agents
- [agent-device](https://github.com/callstackincubator/agent-device) · 仓库。Open source device layer for AI coding agents: a CLI, MCP server, and typed Node.js API to control mobile, web, TV, wearables, and desktop apps on devices and simulators, locally or in the cloud.
- [MCP Inspector](https://github.com/modelcontextprotocol/inspector) · 仓库。Deterministic testing tools for MCP servers
- [核对旧版 MCP 的 Streamable HTTP 传输约定](mcp-streamable-http-transport.md) · 历史资料，2025-11-25 版传输规范
- [了解 MCP 2026 路线图的优先事项](the-2026-mcp-roadmap.md) · 历史资料，阶段性路线图
- [追踪 MCP 2026-07-28 候选版的接口变迁](the-2026-07-28-mcp-specification-release-candidate.md) · 历史资料，候选版发布记录
- [给 Google 服务接入官方 MCP 接口](announcing-official-mcp-support-for-google-services.md) · 中文笔记
- [mcp-agent](https://github.com/lastmile-ai/mcp-agent) · 仓库。Build effective agents using Model Context Protocol and simple workflow patterns
- [vurb.ts](https://github.com/vinkius-labs/vurb.ts) · 仓库。MCP Fusion - The TypeScript framework for secure MCP servers.
- [agentgateway](https://github.com/agentgateway/agentgateway) · 仓库。Next Generation Agentic Proxy for AI Agents and MCP servers
- [拆开测量 MCP 初始化和调用延迟](mcp-servers-over-stdio-startup-time-call-latency-and-failures.md) · 中文笔记

<a id="connectors"></a>

### 连接器和能力发现

- [通过 Agentic Resource Discovery 发现外部能力](announcing-the-agentic-resource-discovery-specification.md) · 中文笔记
- [把 ADK 连接器按能力选择](supercharge-your-ai-agents-the-new-adk-integrations-ecosystem.md) · 中文笔记
- [Composio](https://github.com/ComposioHQ/composio) · 仓库。Composio powers 1000+ toolkits, tool search, context management, authentication, and a sandboxed workbench to help you build AI agents that turn intent into action.
- [oomol-lab/open-connector](https://github.com/oomol-lab/open-connector) · 仓库。Open-source auth gateway connecting 1700+ SaaS providers to AI agents through SDK, CLI, MCP, HTTP, and OpenAPI.
- [Agent Toolkit for AWS](https://github.com/aws/agent-toolkit-for-aws) · 仓库。Official, AWS-supported MCP servers, skills, and plugins to help AI agents build on AWS
- [agentic-stack](https://github.com/codejunkie99/agentic-stack) · 仓库。One brain, many harnesses. Portable .agent/ folder (memory + skills + protocols) that plugs into Claude Code, Cursor, Windsurf, OpenCode, OpenClaw, Hermes, or DIY Python — and keeps its…
- [agy-fast](https://github.com/INK-Q/agy-fast) · 仓库。Non-invasive MCP accelerator plugin for Google Antigravity (CLI/Desktop/IDE): cuts LLM turns (-34%), token quota (-31%), and upload traffic (-40%) without affecting native UI or diffs.
- [Argo](https://github.com/taxueseek/argo) · 仓库。Multi-engine search and deep research for AI agents across 300+ sources, 18 languages, and MCP / CLI.
- [Prosode](https://github.com/jordan-gibbs/prosode) · 仓库。Open-source AI humanizer and writing-style LoRA trainer (pre-RLHF Qwen3.5-9B-Base, 8GB GPU llama.cpp + MCP) for Claude, ChatGPT & Codex. Passes Pangram 4.1.
- [awesome-mcp-servers](https://github.com/appcypher/awesome-mcp-servers) · 仓库。Awesome MCP Servers - A curated list of Model Context Protocol servers

<a id="interoperability"></a>

### 跨代理、应用及交互协议

- [按交互边界选择 Agent 协议](developer-s-guide-to-ai-agent-protocols.md) · 中文笔记
- [A2A Protocol](https://github.com/a2aproject/A2A) · 仓库。Agent2Agent (A2A) is an open protocol enabling communication and interoperability between opaque agentic applications.
- [AG-UI](https://github.com/ag-ui-protocol/ag-ui) · 仓库。AG-UI: the Agent-User Interaction Protocol. Bring Agents into Frontend Applications.
- [Agent Client Protocol (ACP)](https://github.com/agentclientprotocol/agent-client-protocol) · 仓库。A protocol for connecting any editor to any agent
- [Design Patterns for Deploying AI Agents with Model Context Protocol](https://arxiv.org/abs/2603.13417) · 论文摘要。研究生产级 MCP 接入的代理调用、身份与授权机制。
- [使用 Claude Code Mods 扩展用户界面和工具规则](mods-overview-claude-code-docs.md) · 中文笔记

<a id="skill-authoring"></a>

### 用 Skills 交付可复用做法

- [组合技能、Shell 和压缩支持长程执行](shell-skills-compaction-tips-for-long-running-agents.md) · 中文笔记
- [用按需加载的技能更新工具知识](google-developers-closing-the-knowledge-gap-with-agent-skills.md) · 中文笔记
- [将 Dataverse 领域操作写成可复用技能](dataverse-skills-your-coding-agent-now-speaks-dataverse.md) · 中文笔记
- [用工具与验证影响代理的 Stripe 集成习惯](you-can-t-whisper-at-an-ai-agent.md) · 中文笔记
- [Microsoft Skills Framework](https://github.com/microsoft/skills) · 仓库。Skills, MCP servers, Custom Agents, Agents.md for SDKs to ground Coding Agents
- [SkillNet & SkillsBench: Infrastructure for AI Agent Skills at Scale](https://github.com/skillmatic-ai/awesome-agent-skills) · 仓库。The definitive resource for Agent Skills - modular capabilities revolutionizing AI agent architecture
- [Comet](https://github.com/rpamis/comet) · 仓库。Comet: agent skill harness for turning ideas into evaluated workflows
- [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills) · 仓库。Production-grade engineering skills for AI coding agents.
- [superpowers](https://github.com/obra/superpowers) · 仓库。An agentic skills framework & software development methodology that works.
  - [Superpowers Evals](https://github.com/prime-radiant-inc/superpowers-evals) · 仓库。Behavioral eval lab (Quorum) for the superpowers project that drives real coding-agent CLIs (Claude, Codex, Gemini, Kimi, and more) through a QA agent and grades them on workflow compliance…
- [Antigravity Awesome Skills](https://github.com/sickn33/antigravity-awesome-skills) · 仓库。3,823+ reusable AI agent skills for Claude Code, Codex, Cursor and Gemini CLI. AAS Core adds local catalog discovery, agent-owned selection and plan preview. CLI, MCP and plugins.
- [Scientific Agent Skills](https://github.com/K-Dense-AI/scientific-agent-skills) · 仓库。Turn any AI agent into an AI Scientist. The #1 Agent Skills library for science, used by 250,000+ scientists worldwide. 177 ready-to-use validated skills plus 100+ scientific databases…
- [Ponytail](https://github.com/DietrichGebert/ponytail) · 仓库。Makes your AI agent think like the laziest senior dev in the room. The best code is the code you never wrote.
- [wshobson/agents](https://github.com/wshobson/agents) · 仓库。Plugins, agents, skills, and commands for Claude Code, Codex CLI, Cursor, OpenCode, Antigravity CLI, GitHub Copilot, and Pi, written once in Markdown and adapted to each tool by generators…
- [Qwen-MM-Plugins](https://github.com/QwenLM/Qwen-MM-Plugins) · 仓库。Make any agent harness multimodal-native
- [Agent-Loop-Skills](https://github.com/gaasher/agent-loop-skills) · 仓库。Loop until it's better — drop-in agentic loops (autoresearch, scientific writing, data analysis, code/SQL/prompt optimization, red-teaming) as open-standard Agent Skills.…
- [Oh My Android](https://github.com/ateymoori/oh-my-android) · 仓库。Free ADB GUI and Android Emulator control panel for macOS. One click for dark mode, font scale, RTL and pseudo-locales, TalkBack, layout bounds, network speed and GPS: no adb commands.…
- [Agent Reliability Skills](https://github.com/trustabl/agent-reliability-skills) · 仓库。Forge Claude Code skills generate more reliable agents
- [everything-claude-code](https://github.com/affaan-m/everything-claude-code) · 仓库。The agent harness performance optimization system. Skills, instincts, memory, security, and research-first development for Claude Code, Codex, Opencode, Cursor and beyond.
- [ECC](https://github.com/affaan-m/ECC) · 仓库。The agent harness performance optimization system. Skills, instincts, memory, security, and research-first development for Claude Code, Codex, Opencode, Cursor and beyond.

[返回学习索引](../README.md)
