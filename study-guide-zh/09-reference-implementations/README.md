# 09 动手搭建与对照实现

[学习索引](../README.md) · [速记卡片](../cards.html)

把前八个模块的概念映射到可运行项目，读出实现里的循环、状态、工具、隔离和交付边界。

## 按顺序读

1. [通过交互式指南串起从模型到代理](../01-foundations/ai-agent-guide-xyutil.md)
2. [把 Copilot 的产品行为作为可持续评估的编辑面](../02-loop-and-planning/the-coding-harness-behind-github-copilot-in-vs-code.md)
3. [选择集成 Codex 的运行时接口](codex-as-a-platform-build-on-the-open-agent-harness.md)
4. [在新版 OpenAI Agents SDK 中运行受控的长任务](the-next-evolution-of-the-agents-sdk.md)

## 练习与验收

选 mini-coding-agent、Pi 或 Codex CLI 的一个入口，追一次任务到最终产物，与你的最小版本对照责任边界。

**验收**　能指到源码或文档中处理上下文、调用工具、记录反馈和退出的位置。

## 资源索引

- [读源码并做第一个可执行版本](#minimal-builds)
- [终端代理与编码环境的实现](#language-and-cli)
- [浏览器、屏幕、语音和多模态执行](#browser-and-voice)
- [面向工作场景的专用代理](#domain-harnesses)
- [将现成代理嵌入应用与工程习惯](#integration)

<a id="minimal-builds"></a>

### 读源码并做第一个可执行版本

- [anthropics/claude-cookbooks](https://github.com/anthropics/claude-cookbooks) · 仓库。A collection of notebooks/recipes showcasing some fun and effective ways of using Claude.
- [huggingface/smolagents](https://github.com/huggingface/smolagents) · 仓库。🤗 smolagents: a barebones library for agents that think in code.
- [rasbt/mini-coding-agent](https://github.com/rasbt/mini-coding-agent) · 仓库。Minimal and readable coding agent harness implementation in Python to explain the core components of coding agents.
- [shareAI-lab/learn-claude-code](https://github.com/shareAI-lab/learn-claude-code) · 仓库。Bash is all you need - A nano claude code–like 「agent harness」, built from 0 to 1
- [awslabs/agentcore-samples](https://github.com/awslabs/agentcore-samples) · 仓库。Amazon Bedrock Agentcore accelerates AI agents into production with the scale, reliability, and security, critical to real-world deployment.
- [agents-best-practices](https://github.com/DenisSergeevitch/agents-best-practices) · 仓库。Provider-neutral Agent Skill for Codex, Claude Code, and agentic harness design.
- [AgentForge](https://github.com/MohitGoyal09/AgentForge) · 仓库。Open-source terminal AI coding-agent harness for studying agent loops, tools, MCP, skills, safety, and persistence.
- [coleam00/your-claude-engineer](https://github.com/coleam00/your-claude-engineer) · 仓库。Demonstration of an agent harness with access to tools like Slack, GitHub, and Linear so it can act as your own complete software engineer.
- [Pi](https://github.com/earendil-works/pi) · 仓库。AI agent toolkit: unified LLM API, agent loop, TUI, coding agent CLI
- [FrontierAgent](https://github.com/ApodexAI/FrontierAgent) · 仓库。🧩 FrontierAgent, our agent framework, open-sourced alongside it — native command-line TUI, ReAct and Agent Team modes, one command on macOS and Linux, no preinstall, no hard Docker dependency.
- [mu](https://github.com/qybaihe/mu) · 仓库。mu (μ): most of what a coding agent decides isn't code. mu hands 40 kinds of yes/no calls to a small model: fewer wasted tokens, fewer approvals on autopilot, fewer runs that stop halfway.…
- [Bello](https://github.com/Makson179/Bello) · 仓库。3x more usage on your coding agent, same quality. Have a multi-agent setup in mind? Bello already supports it. Mix models, run agents in parallel, have them check each other’s work, and…

<a id="language-and-cli"></a>

### 终端代理与编码环境的实现

- [Codex CLI](https://github.com/openai/codex) · 仓库。Coding agent that runs in your terminal
- [OpenHands](https://github.com/OpenHands/OpenHands) · 仓库。🙌 OpenHands: AI-Driven Development
- [Goose](https://github.com/aaif-goose/goose) · 仓库。an open source, extensible AI agent that goes beyond code suggestions - install, execute, edit, and test with any LLM
- [SWE-agent](https://github.com/SWE-agent/SWE-agent) · 仓库。SWE-agent takes a GitHub issue and tries to automatically fix it, using your LM of choice. It can also be employed for offensive cybersecurity or competitive coding challenges. \[NeurIPS…
- [Aider](https://github.com/Aider-AI/aider) · 仓库。aider is AI pair programming in your terminal
- [OpenCode](https://github.com/anomalyco/opencode) · 仓库。The open source coding agent
- [DeepSeek-Reasonix](https://github.com/esengine/DeepSeek-Reasonix) · 仓库。A reliable coding agent for complex software engineering tasks.
- [dao-code](https://github.com/tigicion/dao-code) · 仓库。Open-source TypeScript terminal coding agent for DeepSeek-V4 — builds on DeepSeek's strong price-performance and ultra-cheap cache pricing, engineering byte-stable prefixes and…
- [SmallCode](https://github.com/Doorman11991/smallcode) · 仓库。AI coding agent optimized for small LLMs. 87% benchmark with 4B-active model.
- [grok-build](https://github.com/xai-org/grok-build) · 仓库。SpaceXAI's coding agent harness and TUI. Fullscreen, mouse interactive, extensible.
- [CodeWhale](https://github.com/Hmbown/CodeWhale) · 仓库。Open-source Rust coding agent for terminal, web, and desktop. Any model, multi-agent fleets, MCP & plugins, OS sandboxing, and session receipts.
- [DeepSeek Harness (dsh)](https://github.com/deepseek-ai/deepseek-harness) · 仓库。DeepSeek Harness: Everything is a Plugin
- [ZCode](https://github.com/zai-org/ZCode) · 仓库。Z.ai's coding agent harness. Powerful, intelligent, extensible.
- [Kimi Code CLI](https://github.com/MoonshotAI/kimi-code) · 仓库。Kimi Code CLI — The Starting Point for Next-Gen Agents
- [Mercury CLI](https://github.com/Whq02/MercuryCLI) · 仓库。An autonomous agent loyal to you
- [ZeroBurn](https://github.com/thoufeeque22/zeroburn) · 仓库。Zero-waste AI coding-agent orchestrator for Claude, Gemini, OpenAI & Cursor. Cut multi-file ticket tokens 31–46% via code-graph digests, 0-token AST checks, local Ollama diff audits &…

<a id="browser-and-voice"></a>

### 浏览器、屏幕、语音和多模态执行

- [Anthropic Computer Use Demo](https://github.com/anthropics/anthropic-quickstarts/tree/main/computer-use-demo) · 仓库。A collection of projects designed to help developers quickly get started with building deployable applications using the Claude API - claude-quickstarts/computer-use-demo at main ·…
- [browser-use](https://github.com/browser-use/browser-use) · 仓库。Stealth browser infrastructure for AI agents. 90.5% through bot walls on Stealth Bench V2, #1 of 7.
- [browser-harness](https://github.com/browser-use/browser-harness) · 仓库。Let Claude Code, Codex or Cursor use your real Chrome, logged in as you. One prompt to set up. Open source, MIT.
- [bux](https://github.com/browser-use/bux) · 仓库。Browser Use Box: a 24/7 Claude Code agent for Playwright-style browser automation with Browser Use Cloud, Telegram, and a real browser on any box you own.
- [Pipecat: Python Framework for Real-Time Voice Agent Pipelines](https://github.com/pipecat-ai/pipecat) · 仓库。Open Source framework for voice agents, multimodal apps, and realtime AI. Maintained by Daily and the community.
- [Qwen Audio Agent](https://github.com/QwenAudio/qwen-audio-agent) · 仓库。A realtime voice runtime that keeps Agents talking, working, and present. Real-time Voice Runtime for AI Agents
- [将多模态、语音和安全能力分配给不同组件](building-nvidia-nemotron-3-agents-for-reasoning-multimodal-rag-voice-and-safety.md) · 中文笔记
- [cua](https://github.com/trycua/cua) · 仓库。Scale computer-use 2.0 with open-source drivers, cross-OS sandboxes, and benchmarks for training, evaluation, and data generation.
- [ClawGUI](https://github.com/ZJU-REAL/ClawGUI) · 仓库。Build, Evaluate, and Deploy GUI Agents — online RL training, standardized benchmarks, and real-device deployment in one framework.
- [unreal-agent](https://github.com/unreallabsai/unreal-agent) · 仓库。Async-first agent harness
- [Spatial Harness](https://github.com/tmlr-group/Spatial-Harness) · 仓库。\[NeurIPS 2026\] "Spatial Harness: Grounding Spatial Reasoning in Executable World States with Physics Engines"
- [用 WebRTC 支撑语音代理的双向流](aws-bedrock-agentcore-with-webrtc-support.md) · 中文笔记
- [让 Hermes 用户在运行中看见反馈](hermes-agent-unified-streaming-for-real-time-agent-workflows.md) · 中文笔记

<a id="domain-harnesses"></a>

### 面向工作场景的专用代理

- [了解 Copilot 在后台编码任务里的质量措施](what-s-new-with-github-copilot-coding-agent.md) · 中文笔记
- [OpenSRE](https://github.com/Tracer-Cloud/opensre) · 仓库。The open-source agent for CI/CD reliability
- [The Virtual Biotech: Multi-Agent AI Framework for Drug Discovery](https://www.biorxiv.org/content/10.64898/2026.02.23.707551v1) · **三次未取到论文摘要**（HTTP 403 × 3）。
- [在 GitHub Actions 中用受约束的代理工作流](github-agentic-workflows.md) · 历史资料，技术预览期公告
- [langchain-ai/deepagents](https://github.com/langchain-ai/deepagents) · 仓库。The batteries-included agent harness
- [HKUDS/OpenHarness](https://github.com/HKUDS/OpenHarness) · 仓库。"OpenHarness: Open Agent Harness with a Built-in Personal Agent--Ohmo!"
- [nanobot](https://github.com/HKUDS/nanobot) · 仓库。Your lightweight open-source personal agent
- [qm](https://github.com/yc-software/qm) · 仓库。Multiplayer agent harness for teams
- [Squad](https://github.com/bradygaster/squad) · 仓库。Squad: AI agent teams for any project
- [AOHP](https://github.com/aohp-os/aohp) · 仓库。An OS-level agent harness for personalized, efficient and secure interaction
- [DeerFlow](https://github.com/bytedance/deer-flow) · 仓库。An open-source long-horizon SuperAgent harness that researches, codes, and creates. With the help of sandboxes, memories, tools, skill, subagents and message gateway, it handles different…
- [DeepCode](https://github.com/HKUDS/DeepCode) · 仓库。"DeepCode: Open Agentic Coding (Agent Harness & Loop Engineering & Multi-Agent Orchestration)"
- [OMK](https://github.com/dmae97/omk) · 仓库。Fail-closed CLI harness for coding agents: OS sandboxing, locked test verification gates, and git worktree isolation.

<a id="integration"></a>

### 将现成代理嵌入应用与工程习惯

- [将本地 Codex 会话嵌入应用](codex-sdk.md) · 中文笔记
- [选择集成 Codex 的运行时接口](codex-as-a-platform-build-on-the-open-agent-harness.md) · 中文笔记
- [把 Claude Code 的执行能力嵌入自己的应用](claude-agent-sdk.md) · 中文笔记
- [在新版 OpenAI Agents SDK 中运行受控的长任务](the-next-evolution-of-the-agents-sdk.md) · 中文笔记
- [了解 Microsoft Agent Framework 在 Build 2026 的运行时构件](microsoft-agent-framework-at-build-2026-agent-harness-hosted-agents-codeact-and-more.md) · 中文笔记
- [了解 Microsoft Agent Framework 1.0 的稳定接口](microsoft-agent-framework-1-0.md) · 中文笔记
- [按运行控制权选择 OpenAI Agents 入口](openai-agents-api.md) · 中文笔记
- [Omnigent](https://github.com/omnigent-ai/omnigent) · 仓库。Omnigent is an open-source AI agent framework and meta-harness: orchestrate Claude Code, Codex, Cursor, Pi, and custom agents — swap harnesses without rewriting, enforce policies and…
- [oh-my-claudecode](https://github.com/Yeachan-Heo/oh-my-claudecode) · 仓库。Teams-first Multi-agent orchestration for Claude Code
- [Exo](https://github.com/exoharness/exo) · 仓库。Exo is an agent + harness architecture that is fully recursive, able to safely edit all aspects of itself at runtime to get better at your tasks.
- [Nexent](https://github.com/ModelEngine-Group/nexent) · 仓库。Nexent is a zero-code platform for auto-generating production-grade AI agents using Harness Engineering principles — unified tools, skills, memory, and orchestration with built-in…
- [Sage](https://github.com/ZHangZHengEric/Sage) · 仓库。An RSI Agent Harness for running, evaluating, and evolving agents—with tools, skills, MCP, stateful execution, and multi-agent workflows.
- [Most Capable Agent System Prompt](https://github.com/fainir/most-capable-agent-system-prompt) · 仓库。A copy-paste system prompt that has your coding agent (Claude Code, Codex, Cursor) build a self-improving agent system for any computer work. Try the lead follow-up demo at the website link.
- [RocketRide](https://github.com/rocketride-org/rocketride-server) · 仓库。RocketRide is an open source AI meta-harness with the only enterprise-grade runtime built on C++. Build, test and publish durable agents that scale in production.
- [bradAGI/awesome-cli-coding-agents](https://github.com/bradAGI/awesome-cli-coding-agents) · 仓库。Curated directory of terminal-native AI coding agents and the harnesses that orchestrate them. Covers open-source tools (Pi, OpenCode, Aider, Goose), platform agents (Claude Code, Codex,…
- [awesome-claude-code](https://github.com/hesreallyhim/awesome-claude-code) · 仓库。A hand-picked collection of the finest of resources for the most awesome of agents, Claude Code, the undisputed champion of coding companions, from the unstoppable team at Anthropic PBC (no…

[返回学习索引](../README.md)
