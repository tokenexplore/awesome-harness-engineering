# 03 上下文、压缩与持久记忆

[学习索引](../README.md) · [速记卡片](../cards.html)

知道信息何时进入当前窗口、何时留在外部，以及怎样识别缓存命中、压缩丢失和记忆陈旧。

## 按顺序读

1. [把上下文当作有限的工作记忆](effective-context-engineering-for-ai-agents.md)
2. [用文件、截断和子代理管理上下文增长](context-management-in-agent-harnesses-memory-files-and-subagents.md)
3. [用代码证据验证跨代理记忆](building-an-agentic-memory-system-for-github-copilot.md)
4. [用实际教学任务比较缓存和压缩](context-engineering-in-2026-why-we-stopped-compacting-our-agent-s-context.md)

## 练习与验收

模拟一段很长的工具输出，将完整结果存文件，只回传摘要和路径。添加一条有来源的项目记忆后修改源文件。

**验收**　压缩后仍保留关键约束，并能验证记忆是否过期。

## 资源索引

- [信息选择、按需交付与检索](#context-delivery)
- [有损压缩、清理和保留质量](#compaction)
- [缓存与输入成本](#caching)
- [子代理上下文、代码索引和文件访问](#isolation)
- [会话之外的记忆与证据](#persistent-memory)
- [记忆建模、提取与多模态](#memory-retrieval)
- [记忆修订、有效期和团队共享](#memory-revision)

<a id="context-delivery"></a>

### 信息选择、按需交付与检索

- [把上下文当作有限的工作记忆](effective-context-engineering-for-ai-agents.md) · 中文笔记
- [从一百多个工具回到少量通用工具](context-engineering-for-reliable-ai-agents-lessons-from-building-azure-sre-agent.md) · 中文笔记
- [用 HTTP 内容协商给代理交付正文](making-agent-friendly-pages-with-content-negotiation.md) · 中文笔记
- [A-RAG: Scaling Agentic Retrieval-Augmented Generation via Hierarchical Retrieval Interfaces](https://arxiv.org/abs/2602.03442) · 论文摘要。给搜索代理提供分层检索接口，使其能选按词、按语义或读取细节。
- [Trellis](https://github.com/mindfold-ai/Trellis) · 仓库。The best agent harness
- [DESIGN.md](https://github.com/google-labs-code/design.md) · 仓库。A format specification for describing a visual identity to coding agents. DESIGN.md gives agents a persistent, structured understanding of a design system.
- [MinishLab/semble](https://github.com/MinishLab/semble) · 仓库。Fast and Accurate Code Search for Agents. Uses 99% fewer tokens than grep+read
- [Context7](https://github.com/upstash/context7) · 仓库。Context7 Platform -- Up-to-date docs for AI agents
- [ktx](https://github.com/Kaelio/ktx) · 仓库。ktx is an executable context layer for data and analytics agents 🐙 Allow Claude Code, Codex, or other AI agents to query analytical databases accurately and with full context of your company
- [验证编码代理实际读取什么规则文件](agents-md-vs-claude-md-which-file-each-harness-reads.md) · 中文笔记
- [Context as an Environment: Programmatic Context Management for Long-Horizon Agents](https://arxiv.org/abs/2608.21690) · 论文摘要。将会话当作可编程的外部环境，让代理按需操作其上下文。
- [AutoRAG](https://github.com/Marker-Inc-Korea/AutoRAG) · 仓库。Open-source (Apache-2.0) local-first, no-Docker Personal Librarian agent, CLI & MCP server for local semantic file search across PDFs, Office docs, email, chats, and coding sessions. Powers…

<a id="compaction"></a>

### 有损压缩、清理和保留质量

- [选择 Claude 压缩触发与实施方式](compaction-claude-api-docs.md) · 中文笔记
- [让模型在合适的阶段主动压缩上下文](autonomous-context-compression.md) · 中文笔记
- [理解 Claude Code 压缩后还留下什么](claude-code-compaction-how-context-compression-works.md) · 中文笔记
- [让模型折叠已完成的步骤并保留底层记录](vis-the-model-folds-its-own-context.md) · 中文笔记
- [LLMLingua](https://github.com/microsoft/LLMLingua) · 仓库。\[EMNLP'23, ACL'24\] To speed up LLMs' inference and enhance LLM's perceive of key information, compress the prompt and KV-Cache, which achieves up to 20x compression with minimal performance…
- [Active Context Compression: Autonomous Memory Management in LLM Agents](https://arxiv.org/abs/2601.07190) · 论文摘要。在长程编码中主动管理已有上下文，研究缓解历史信息膨胀的方法。
- [Context Pruning for Coding Agents via Multi-Rubric Latent Reasoning](https://arxiv.org/abs/2605.15315) · 论文摘要。用多项相关性判据裁剪编码上下文，并比较保留质量与 token。
- [SoL-Pi](https://github.com/NVlabs/SoL-Pi) · 仓库。SoL-Pi: Scaling Auto-Research Loops for Efficient Agent Harnesses
- [AutoCompact: Learning When to Compact Context in Long-Horizon Coding Agents](https://arxiv.org/abs/2610.02163) · 论文摘要。将选择压缩时机写入编码代理策略，用收集的轨迹训练该决定。
- [Context Compaction Theory](https://arxiv.org/abs/2608.01326) · 论文摘要。在集合成员查询上检验有损压缩，探查哪些信息仍可访问。
- [The Compaction Cliff in Long-Running AI Agent Memory](https://arxiv.org/abs/2608.22752) · 论文摘要。研究安全约束与经历共用 token 预算时达到压缩临界点的表现。
- [Diagnosing and Mitigating Context Rot in Long-horizon Search](https://arxiv.org/abs/2606.29718) · 论文摘要。从行为轨迹诊断长程搜索的上下文退化，研究有针对性的过滤。
- [Slipstream: Trajectory-Grounded Compaction Validation for Long-Horizon Agents](https://arxiv.org/abs/2605.08580) · 论文摘要。用原始轨迹与摘要后的任务连续性检验压缩质量。
- [SpecCompact: Accelerating LLM Agent Context Compaction with Slot-Parallel Semantic Speculative Verification](https://arxiv.org/abs/2611.06876) · 论文摘要。通过槽位并行与语义验证研究压缩提速及保真。

<a id="caching"></a>

### 缓存与输入成本

- [用稳定提示前缀节省重复输入成本](prompt-caching-claude-api-docs.md) · 中文笔记
- [用实际教学任务比较缓存和压缩](context-engineering-in-2026-why-we-stopped-compacting-our-agent-s-context.md) · 中文笔记
- [context-mode](https://github.com/mksglu/context-mode) · 仓库。Free, local plugin that keeps tool output out of your coding agent's context window. Sandbox and SQLite FTS5 search, 99% fewer bytes in context. Works with Claude Code, Codex, Pi, OMP,…
- [Token Savior](https://github.com/Mibayy/token-savior) · 仓库。MCP server that gets Claude to 97.9% (188/192) on a real coding benchmark at -80% active tokens and -83% wall time, vs 78.3% plain. Structural code navigation + persistent memory engine.…
- [harness-experimental](https://github.com/hoangnb24/harness-experimental) · 仓库。Turn any repo into an agent-ready workspace for Claude Code, Codex, Cursor, and other coding agents.
- [headroom](https://github.com/chopratejas/headroom) · 仓库。Compress tool outputs, logs, files, and RAG chunks before they reach the LLM. 20% fewer tokens for coding agents, 60-95% fewer tokens for JSON, same answers. Library, proxy, MCP server.

<a id="isolation"></a>

### 子代理上下文、代码索引和文件访问

- [按任务选择隔离或分叉的子代理上下文](organizing-context-in-a-multi-agent-harness.md) · 中文笔记
- [用文件、截断和子代理管理上下文增长](context-management-in-agent-harnesses-memory-files-and-subagents.md) · 中文笔记
- [OpenViking](https://github.com/volcengine/OpenViking) · 仓库。Self-evolving Context Database for AI Agents. Unify Agent Memory, Knowledge RAG and Skills.
- [codebase-memory-mcp](https://github.com/DeusData/codebase-memory-mcp) · 仓库。Local code intelligence for developers and AI agents. Connect code, docs and infrastructure in a persistent graph, with CBM Lens, MCP tools, agent integrations and change-aware test selection.
- [Mirage](https://github.com/strukto-ai/mirage) · 仓库。A virtual terminal and virtual filesystem for AI agents. Mount S3, Google Drive, Slack, Gmail, GitHub and databases as files and run bash over them, in Python or TypeScript.
- [dirac](https://github.com/dirac-run/dirac) · 仓库。Coding Agent singularly focused efficiency and context curation. Reduces API costs by 50-80% vs other agent AND improves the code quality at the same time. Uses Hash Anchored edits,…
- [Graft](https://github.com/NanoNets/Graft) · 仓库。One shared memory for every coding agent on your team. Claude Code, Cursor and Codex get a map of your code and your team's past decisions, so they pick up where you left off.
- [Codified Context: Infrastructure for AI Agents in a Complex Codebase](https://arxiv.org/abs/2602.20478) · 论文摘要。从一个大型 C# 系统的开发过程拆解仓库内显式上下文。
- [Awesome Context Engineering](https://github.com/Meirtz/Awesome-Context-Engineering) · 仓库。🔥 Comprehensive survey on Context Engineering: from prompt engineering to production-grade AI systems. hundreds of papers, frameworks, and implementation guides for LLMs and AI agents.

<a id="persistent-memory"></a>

### 会话之外的记忆与证据

- [用文件呈现和编辑长期记忆](how-we-built-agent-builder-s-memory-system.md) · 中文笔记
- [用代码证据验证跨代理记忆](building-an-agentic-memory-system-for-github-copilot.md) · 中文笔记
- [Letta (MemGPT)](https://github.com/letta-ai/letta) · 仓库。Platform for stateful agents: AI with advanced memory that can learn and self-improve over time.
  - [Letta V1 agent loop](https://www.letta.com/blog/letta-v1-agent) · **三次未取到资料**（HTTP 403 × 3）。
- [mem0](https://github.com/mem0ai/mem0) · 仓库。The Memory Layer for AI Agents - Drop-in memory infrastructure for AI agents and apps. Context that persists. Built for production.
- [Stash](https://github.com/alash3al/stash) · 仓库。Stash — persistent memory layer for AI agents. Episodes, facts, and working context stored in Postgres. MCP server included. Self-hosted, single binary, no cloud required.
- [TencentDB-Agent-Memory](https://github.com/Tencent/TencentDB-Agent-Memory) · 仓库。TencentDB Agent Memory is a team-level memory hub for AI Agents — turning conversations, docs, and code into four reusable memory assets (Chat Memory, Skill, LLM-Wiki, Code-Graph) that are…
- [Zep](https://github.com/getzep/zep) · 仓库。Zep \| Examples, Integrations, & More
- [engram](https://github.com/Gentleman-Programming/engram) · 仓库。Persistent memory system for AI coding agents. Agent-agnostic Go binary with SQLite + FTS5, MCP server, HTTP API, CLI, and TUI.
- [MemPalace](https://github.com/MemPalace/mempalace) · 仓库。The best-benchmarked open-source AI memory system. And it's free.
- [agentmemory](https://github.com/rohitg00/agentmemory) · 仓库。#1 Persistent memory for AI coding agents based on real-world benchmarks
- [claude-memory-compiler](https://github.com/coleam00/claude-memory-compiler) · 仓库。Give Claude Code a memory that evolves with your codebase. Hooks automatically capture sessions, the Claude Agent SDK extracts key decisions and lessons, and an LLM compiler organizes…
- [mex](https://github.com/mex-memory/mex) · 仓库。Team memory for engineers and their AI agents. Lives in your repo. Shared through Git.
- [ByteRover: Agent-Native Memory Through LLM-Curated Hierarchical Context](https://arxiv.org/abs/2604.01599) · 论文摘要。由处理任务的模型自行整理层级记忆，使记忆写入贴近任务推理。
- [deja-vu](https://github.com/vshulcz/deja-vu) · 仓库。Zero-cloud local memory for Claude Code, Codex, Cursor, OpenCode, Gemini CLI (+50 more). Indexes session logs on disk, local MCP server, sub-ms search.
- [Brain4Agent](https://github.com/SparkofSpike/Brain4Agent) · 仓库。Committed to building the world’s most cutting-edge, CJK-first memory module for all mainstream agents. Any issues and PRs are welcome.
- [trajectory](https://github.com/letta-ai/trajectory) · 仓库。Convert sessions across harnesses to a unified trajectory format - designed to be consumed by agents (e.g. for memory formation, dreaming, search)

<a id="memory-retrieval"></a>

### 记忆建模、提取与多模态

- [MAGMA: Multi-Graph Agentic Memory Architecture](https://arxiv.org/abs/2601.03236) · 论文摘要。将记忆表示为语义、时间、因果等多种关系图。
- [GAAMA: Graph Augmented Associative Memory for Agents](https://arxiv.org/abs/2603.27910) · 论文摘要。以主题与联想关系组织对话记忆，同时保留原始事件。
- [Graph-Native Cognitive Memory for AI Agents: Formal Belief Revision Semantics for Versioned Memory Architectures](https://arxiv.org/abs/2603.17244) · 论文摘要。将信念修订语义写入图结构和版本关系，维护冲突事实。
- [cognee](https://github.com/topoteretes/cognee) · 仓库。Cognee is the open-source agent memory SDK. Give your AI agents persistent long-term for free
- [Hindsight](https://github.com/vectorize-io/hindsight) · 仓库。Hindsight: Agent Memory That Learns
- [ClawVM: Harness-Managed Virtual Memory for Stateful Tool-Using LLM Agents](https://arxiv.org/abs/2604.10352) · 论文摘要。以带类型的虚拟页管理代理状态，并定义不同状态的最低保真要求。
- [MAGE: Memory as Agent-Guided Exploration](https://arxiv.org/abs/2606.06090) · 论文摘要。用分层状态管理代理的探索和执行轨迹，按需返回相关经历。
- [Harness the Memory: A Holistic Evaluation of Memory Substrates in Memory Agents](https://arxiv.org/abs/2608.15008) · 论文摘要。把记忆的写、读和维护开销纳入对多个记忆系统的统一评估。
- [Who Remembers What? Multi-Granularity Memory Extraction for Multi-User, Multi-Agent Interaction](https://arxiv.org/abs/2611.10439) · 论文摘要。从多个用户及代理的运行中提取不同粒度的经验，并确定共享边界。
- [Mnemoverse](https://github.com/mnemoverse/mcp-memory-server) · 仓库。Hosted persistent memory for AI agents over MCP. Tell it a recalled memory helped or misled, and it re-ranks what comes back next. Shared rooms for multi-agent work. One key or OAuth across…
- [QuoteMem](https://github.com/QuoteMem/QuoteMem) · 仓库。QuoteMem: open-source long-term memory for AI agents, as a local MCP server. Every memory keeps the exact quote it came from, updates keep the old version, and a forget stays forgotten.…
- [Evolving Profile](https://github.com/ccygod/evolving-profile) · 仓库。Local-First AI Memory OS built for hard battles — 7 combos: Master Router, 5D Conditional Preferences, 3-Layer Scenario Summaries, Entity Graph, Tiered Recall/Research, Agent Process Memory…
- [Programmatic Multimodal Memory (PMM)](https://github.com/Shadow-Weave/PMM) · 仓库。Programmatic Multimodal Memory: Learning to Read Long Videos with Code
  - [Programmatic Multimodal Memory — companion paper](https://arxiv.org/abs/2611.41408) · 论文摘要。面向超长视频管理多模态记忆，使代理按需检索并验证片段。

<a id="memory-revision"></a>

### 记忆修订、有效期和团队共享

- [给长期记忆增添主张与证据的更新机制](building-self-correcting-memory-in-openwiki.md) · 中文笔记
- [用人工审核的知识库给多个代理共享记忆](one-brain-many-agents.md) · 中文笔记
- [OpenWiki](https://github.com/langchain-ai/openwiki) · 仓库。OpenWiki is a CLI that writes and maintains agent documentation for your codebase.
- [MemArchitect: A Policy-Driven Memory Governance Layer](https://arxiv.org/abs/2603.18330) · 论文摘要。在模型权重之外对记忆的写入、读取、更新和淘汰实施治理。
- [Facts as First Class Objects: Knowledge Objects for Persistent LLM Memory](https://arxiv.org/abs/2603.17781) · 论文摘要。把事实存为可引用知识对象，并研究如何按证据密度切换检索方式。
- [Senrelay (ContextCore)](https://github.com/qingsongcui/ContextCore) · 仓库。Senrelay · 续境 — Local-first macOS multi-Agent conversation relay, source-linked persistent memory, and unified host configuration workbench.
  - [核对 MCP 与技能配置在各宿主中的位置](senrelay-agent-host-reference.md) · 中文笔记
- [Knovum](https://github.com/madebyzan/knovum) · 仓库。A local-first AI knowledge workspace that turns scattered notes, PDFs and recordings into connected knowledge, cited answers and finished work.
- [premise-guard](https://github.com/ValorBrain/premise-guard) · 仓库。Claude Code hook: memory notes reach a subagent as labelled premises, not as facts (anthropics/claude-code#114523)
  - [Claude Code issue #114523](https://github.com/anthropics/claude-code/issues/114523) · 缺陷记录。用户报告代理在向子代理交接时把未验证的会话记忆当成通用事实。适合补充记忆来源与再验证的讨论。
- [ClickHouse Loom](https://github.com/ClickHouse/loom) · 仓库。The context plane for coding agents: memory, code and docs linked on one self-hosted server. Lessons follow your code and get flagged when it changes.
- [ICLR 2026 MemAgents Workshop](https://sites.google.com/view/memagent-iclr26/) · 活动归档。ICLR 2026 的代理记忆工作坊，活动页提供议程和讲者信息。

[返回学习索引](../README.md)
