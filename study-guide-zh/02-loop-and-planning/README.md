# 02 循环、停止条件与任务规划

[学习索引](../README.md) · [速记卡片](../cards.html)

理解一次工具调用如何回到模型，学会用计划、里程碑和外部产物让代理接着工作。

## 按顺序读

1. [用 Codex 看清一次 Agent 循环](unrolling-the-codex-agent-loop.md)
2. [通过里程碑文件支撑长任务](run-long-horizon-tasks-with-codex.md)
3. [先画仓库影响图，再让代理实施](harness-engineering-structured-workflows-for-ai-assisted-development.md)
4. [通过初始化器和进度产物保持跨会话开发](effective-harnesses-for-long-running-agents.md)

## 练习与验收

给坏链任务写计划，包含范围、每段验收、失败重试和停止条件。中断一次，交给新会话读取文件继续。

**验收**　新会话能用计划和进度判断已结束的步骤，报告包含可检查的证据。

## 资源索引

- [循环、推理预算与停止条件](#agent-loop)
- [生命周期事件和客户端接口](#lifecycle)
- [计划、规格与任务验收](#planning)
- [长程任务的跨会话交接](#long-running)

<a id="agent-loop"></a>

### 循环、推理预算与停止条件

- [用 Codex 看清一次 Agent 循环](unrolling-the-codex-agent-loop.md) · 中文笔记
- [给 turn、目标、定时和主动循环配停止条件](getting-started-with-loops.md) · 中文笔记
- [把四种循环放在各自的时间尺度上](the-art-of-loop-engineering.md) · 中文笔记
- [Loop Engineering](https://github.com/cobusgreyling/loop-engineering) · 仓库。Practical patterns, starters & CLI tools for loop engineering with AI coding agents. Design systems that prompt and orchestrate agents (inspired by Addy Osmani and Boris Cherny). Includes…
- [Life-Harness](https://github.com/Tianshi-Xu/Life-Harness) · 仓库。Offical implementation of "Life-Harness"
- [在 Claude 请求里配置和保留扩展思考](extended-thinking-claude-api-docs.md) · 中文笔记
- [Agents Learn Their Runtime: Interpreter Persistence as Training-Time Semantics](https://arxiv.org/abs/2603.01209) · 论文摘要。对照代码执行环境是否跨步保留变量，研究训练行为与运行时语义的关系。
- [Real-Time Deadlines Reveal Temporal Awareness Failures in LLM Strategic Reasoning](https://arxiv.org/abs/2601.13206) · 论文摘要。用真实时间限制研究模型对时限的适应，表现对模型与提示方式敏感。
- [A Scheduler-Theoretic Framework for LLM Agent Execution](https://arxiv.org/abs/2604.11378) · 论文摘要。将隐含的控制流提升为显式任务图，分析调度、重试与依赖。
- [TomasuLLM: Out-of-Order Speculative Execution for LLM Agents](https://arxiv.org/abs/2609.38201) · 论文摘要。在依赖与正确性约束下，研究将工具调用做乱序推测执行的运行时。

<a id="lifecycle"></a>

### 生命周期事件和客户端接口

- [用节点、状态和边表达 LangGraph 工作流](langgraph-low-level-concepts.md) · 中文笔记
- [把 Codex 的运行时和客户端解耦](unlocking-the-codex-harness-how-we-built-the-app-server.md) · 中文笔记
- [通过 Codex Hooks 执行生命周期规则](hooks-codex.md) · 中文笔记
- [在循环中间件统一插入可复用行为](how-middleware-lets-you-customize-your-agent-harness.md) · 中文笔记
- [把 Copilot 的产品行为作为可持续评估的编辑面](the-coding-harness-behind-github-copilot-in-vs-code.md) · 中文笔记
- [Confucius Code Agent (CCA)](https://github.com/facebookresearch/cca-swebench) · 仓库。swebench repro script for running confucius-code-agent (CCA)
- [deepclaude](https://github.com/aattaran/deepclaude) · 仓库。Use Claude Code's autonomous agent loop with DeepSeek V4 Pro, OpenRouter, or any Anthropic-compatible backend. Same UX, 17x cheaper.
- [statewright](https://github.com/statewright/statewright) · 仓库。State machine guardrails for AI agents
- [AgentSPEX](https://github.com/ScaleML/AgentSPEX) · 仓库。This is the official implementation for AgentSPEX: An Agent SPecification and EXecution Language

<a id="planning"></a>

### 计划、规格与任务验收

- [通过里程碑文件支撑长任务](run-long-horizon-tasks-with-codex.md) · 中文笔记
- [先画仓库影响图，再让代理实施](harness-engineering-structured-workflows-for-ai-assisted-development.md) · 中文笔记
- [把高层规划与逐步执行拆开](plan-and-execute-agents.md) · 历史资料，早期 LangChain API 示例
- [microsoft/TaskWeaver](https://github.com/microsoft/TaskWeaver) · 仓库。The first "code-first" agent framework for seamlessly planning and executing data analytics tasks. - GitHub - microsoft/TaskWeaver: The first "code-first" agent framework for seamlessly…
- [LATS: Language Agent Tree Search](https://arxiv.org/abs/2310.04406) · 论文摘要。在模型的推理、动作和观察之上加入树搜索及分支评价。
- [Plan-and-Act: Improving Planning of Agents for Long-Horizon Tasks](https://arxiv.org/abs/2503.09572) · 论文摘要。将计划与动作拆分，研究可扩展的显式计划如何帮助长任务。
- [GitHub Spec Kit](https://github.com/github/spec-kit) · 仓库。💫 Toolkit to help you get started with SDD or any other process!
- [Task-Decoupled Planning for Long-Horizon Agents (TDP)](https://arxiv.org/abs/2601.07577) · 论文摘要。将长任务拆成相对独立的规划单元，减少纠缠在一起的推理。
- [Fresh Memory, Stale Plans: Derivation Currency for Distributed LLM-Agent Memory](https://arxiv.org/abs/2609.03340) · 论文摘要。说明记忆已更新但派生计划仍过时的故障，关注计划与前提的来源关系。
- [Diagrams](https://github.com/mingrammer/diagrams) · 仓库。:art: Diagram as Code for prototyping cloud system architectures
- [The EPIC Framework for Spec-Driven Development](https://arxiv.org/abs/2610.07534) · 论文摘要。通过实践观察组织如何撰写、检查和执行供编码代理消费的规格。
- [How Much Heavy Lifting Can an Agent Harness Do? Measuring the LLM's Residual Role in a Planning Agent](https://arxiv.org/abs/2604.07236) · 论文摘要。研究规划任务中程序承担多少工作后，语言模型还应作哪些判断。

<a id="long-running"></a>

### 长程任务的跨会话交接

- [通过初始化器和进度产物保持跨会话开发](effective-harnesses-for-long-running-agents.md) · 中文笔记
- [给长时间应用开发分配规划、实现和评审角色](harness-design-for-long-running-application-development.md) · 中文笔记
- [PRO-LONG](https://github.com/alexisfox7/PRO-LONG) · 仓库。Programmatic memory for long-horizon LLM agents: the harness appends everything to one log, and the agent searches it with code. 97.4% on ARC-AGI-3 (arXiv:2607.20064)
- [AMAP-ML/LongHorizon-Harness](https://github.com/AMAP-ML/LongHorizon-Harness) · 仓库。The long-horizon computer-use harness. Run AI agents across desktop apps and the CLI for extended periods while preserving task state and making reliable progress on complex workflows.…

[返回学习索引](../README.md)
