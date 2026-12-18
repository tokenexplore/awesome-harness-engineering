# 01 认识 Agent 与 Harness

[学习索引](../README.md) · [速记卡片](../cards.html)

知道模型、工具、运行时和反馈各做什么。能判断一项任务适合固定工作流还是自己决定下一步的 Agent。

## 按顺序读

1. [认识 AI Agent 的输入、决策和行动](what-is-an-ai-agent.md)
2. [从增强模型到工作流和自主代理](building-effective-agents.md)
3. [从代理能力反推 Harness 原语](the-anatomy-of-an-agent-harness.md)
4. [把仓库建成 Codex 能理解并验证的工作环境](harness-engineering.md)
5. [用前馈和反馈塑造编码代理的行为](harness-engineering-for-coding-agent-users.md)

## 练习与验收

画出一个会检查 Markdown 坏链并写报告的系统。标出代理读到的内容、只读工具、允许写入的位置和谁验证报告。

**验收**　能指出哪一步必须用模型，哪一步可由程序可靠地执行。

## 资源索引

- [从模型到 Agent](#what-is-an-agent)
- [把失败变成可验证的工程约束](#harness-engineering)
- [架构定义、调研与术语](#architecture-surveys)
- [课程、架构拆解与学习资料](#courses)
- [可继续追踪的资料库](#collections)

<a id="what-is-an-agent"></a>

### 从模型到 Agent

- [认识 AI Agent 的输入、决策和行动](what-is-an-ai-agent.md) · 中文笔记
- [通过交互式指南串起从模型到代理](ai-agent-guide-xyutil.md) · 中文笔记
  - [AI Agent Guide — Chinese edition](https://www.xyutil.com/ai-agent-guide/zh/) · 同一指南的中文原文。[中文笔记](ai-agent-guide-xyutil.md)
- [从增强模型到工作流和自主代理](building-effective-agents.md) · 中文笔记
- [ReAct: Synergizing Reasoning and Acting in Language Models](https://arxiv.org/abs/2210.03629) · 论文摘要。将推理、动作和环境观察交替纳入同一链条，作为早期代理循环的实验范式。
- [从代理能力反推 Harness 原语](the-anatomy-of-an-agent-harness.md) · 中文笔记
- [What makes a harness a harness: necessary and sufficient conditions for an agent harness](https://arxiv.org/abs/2606.10106) · 论文摘要。提出循环、工具、上下文管理和控制机制四项构成条件，并用多个公开代理检验。
- [AI Harness Engineering: A Runtime Substrate for Foundation-Model Software Agents](https://arxiv.org/abs/2605.13357) · 论文摘要。把模型、运行时与环境作为联合单位，给出成熟度层级与可追溯运行记录。

<a id="harness-engineering"></a>

### 把失败变成可验证的工程约束

- [从聊天窗口走向可执行代理](my-ai-adoption-journey.md) · 中文笔记
- [把仓库建成 Codex 能理解并验证的工作环境](harness-engineering.md) · 中文笔记
- [用前馈和反馈塑造编码代理的行为](harness-engineering-for-coding-agent-users.md) · 中文笔记
- [Harness Engineering](https://martinfowler.com/articles/exploring-gen-ai/harness-engineering.html) · 原条目链接和同组条目指向同一篇文章。[中文笔记](harness-engineering-for-coding-agent-users.md)
- [把重复错误沉淀成可维护的约束](agent-harness-engineering.md) · 中文笔记
- [用证据决定保留和删减哪些脚手架](agent-harness-design-3-patterns-for-harnessing-claude-s-intelligence.md) · 中文笔记
- [以指令、工具、编排和护栏构建首个代理](a-practical-guide-to-building-ai-agents.md) · 中文笔记
- [给代理故障做分层归因](harness-engineering-how-to-build-reliable-ai-agents-by-engineering-the-system-not.md) · 中文笔记
- [按任务维护代理说明、技能、工具和验证](skill-issue-harness-engineering-for-coding-agents.md) · 中文笔记
- [lopopolo/harness-engineering](https://github.com/lopopolo/harness-engineering) · 仓库。🐎 Ryan Lopopolo’s anthology, field guide, and agent context bundle for harness engineering

<a id="architecture-surveys"></a>

### 架构定义、调研与术语

- [Building AI Coding Agents for the Terminal: Scaffolding, Harness, Context Engineering, and Lessons Learned](https://arxiv.org/abs/2603.05344) · 论文摘要。以 Rust 终端编码代理 OpenDev 为案例，描述启动时搭建组件、分工和运行时安全边界。
- [Natural-Language Agent Harnesses](https://arxiv.org/abs/2603.25723) · 论文摘要。把运行策略外置为可编辑的自然语言文档，由共用运行时解释和执行。
- [Code as Agent Harness](https://arxiv.org/abs/2605.18747) · 论文摘要。从代码连接工具、控制流程和扩大协作范围三个方面综述代码化 Harness。
- [Architectural Design Decisions in AI Agent Harnesses](https://arxiv.org/abs/2604.18071) · 论文摘要。实证比较 70 个公开项目的子代理、上下文、工具、安全和编排选择。
- [Harness Engineering: Anatomy, Architecture, and Evolution of Coding Agents](https://arxiv.org/abs/2609.00006) · 论文摘要。对照现代编码代理的组件，梳理 Harness 的结构与演进方向。
- [From Question Answering to Task Completion: A Survey on Agent System and Harness Design](https://arxiv.org/abs/2606.20683) · 论文摘要。综述从任务感知与调用工具到规划、执行及记忆的系统设计。
  - [Awesome Agent Engineering](https://github.com/ggjy/Awesome-Agent-Engineering) · 仓库。Contribute to ggjy/Awesome-Agent-Engineering development by creating an account on GitHub.
- [The Design Space of Today's and Future AI Agent Systems](https://arxiv.org/abs/2604.14228) · 论文摘要。从 Claude Code 等系统观察代理架构的设计维度和可研究的取舍。
- [The 2025 AI Agent Index: Documenting Technical and Safety Features of Deployed Agentic AI Systems](https://arxiv.org/abs/2602.17753) · 论文摘要。记录部署系统的起源、能力、技术与安全披露，便于比较。

<a id="courses"></a>

### 课程、架构拆解与学习资料

- [按实作项目学习编码代理 Harness](learn-harness-engineering.md) · 中文笔记
- [御舆：解码 Agent Harness (Decoding the Agent Harness)](https://github.com/lintsinghua/claude-code-book) · 仓库。《御舆：解码 Agent Harness》42万字拆解 AI Agent 的Harness骨架与神经 —— Claude Code 架构深度剖析，15 章从对话循环到构建你自己的 Agent Harness。在线阅读网站：
- [Harness Books](https://github.com/wquguru/harness-books) · 仓库。Harness engineering in two books: constraints, query loops, context governance and multi-agent verification in Claude Code and Codex. harness-books.agentway.dev
- [ML6 x AISO Agent Workshop](https://github.com/ml6team/AISO-workshop) · 仓库。ML6 x AISO Agent Workshop (March 2026)
- [mastra-ai/workshop-mastracode](https://github.com/mastra-ai/workshop-mastracode) · 仓库。Build your own coding agent workshop - Feb 19th 2026
- [Engineering Trustworthy Multi-Agent Systems](https://www.ieeesmc.org/cai-2026/tutorial-3-engineering-trustworthy-multi-agent-systems/) · 活动摘要。IEEE CAI 2026 教程涵盖可信多代理系统的研究与工程实践。活动页提供议程和讲者介绍。
- [Harness Engineering Study Archive (驭缰工程)](https://github.com/deusyu/harness-engineering) · 仓库。Harness Engineering（驭缰工程）中文学习档案：概念笔记、一手翻译与实践记录 · Chinese study archive

<a id="collections"></a>

### 可继续追踪的资料库

- [RUCAIBox/awesome-agent-harness](https://github.com/RUCAIBox/awesome-agent-harness) · 仓库。The official GitHub page for the paper "Agent Systems with Harness Engineering"
- [AutoJunjie/awesome-agent-harness](https://github.com/AutoJunjie/awesome-agent-harness) · 仓库。Contribute to AutoJunjie/awesome-agent-harness development by creating an account on GitHub.
- [Picrew/awesome-agent-harness](https://github.com/Picrew/awesome-agent-harness) · 仓库。An awesome list of Agent Harness engineering resources, including GitHub projects, tools, benchmarks, and practical guides.
- [jiji262/awesome-harness-engineering](https://github.com/jiji262/awesome-harness-engineering) · 仓库。Awesome lists of Harness Engineering and AI Native Engineering resources.
- [VoltAgent/awesome-ai-agent-papers](https://github.com/VoltAgent/awesome-ai-agent-papers) · 仓库。A curated collection of AI agent research papers released in 2026, covering agent engineering, memory, evaluation, workflows, and autonomous systems.
- [danielrosehill/AI-Harnesses](https://github.com/danielrosehill/AI-Harnesses) · 仓库。Point-in-time snapshot of projects describing themselves as AI agent harnesses (April 2026)
- [RyanAlberts/best-of-Agent-Harnesses](https://github.com/RyanAlberts/best-of-Agent-Harnesses) · 仓库。🏆 Ranked list of 187 AI agent harnesses, plus templates, playbooks, MCP, and learning resources. Rescored weekly.
- [awesome-ai-agents](https://github.com/e2b-dev/awesome-ai-agents) · 仓库。A list of AI autonomous agents
- [awesome-llm-apps](https://github.com/Shubhamsaboo/awesome-llm-apps) · 仓库。100+ AI Agents, Agent Skills and RAG Apps - Free and Open Source.
- [Awesome Code as Agent Harness Papers](https://github.com/YennNing/Awesome-Code-as-Agent-Harness-Papers) · 仓库。A curated list of papers and resources based on the survey "Code as Agent Harness"
- [DEEP-JLU/Awesome-Graph-Engineering](https://github.com/DEEP-JLU/Awesome-Graph-Engineering) · 仓库。A Survey on Ontology Engineering, Graph Engineering, Loop Engineering, Harness Engineering, Context Engineering and Prompt Engineering

[返回学习索引](../README.md)
