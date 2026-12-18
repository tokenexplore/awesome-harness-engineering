# 06 验收、评估与回归

[学习索引](../README.md) · [速记卡片](../cards.html)

从真实任务设计评分器，检查最终状态和过程风险，分开衡量新能力和已知回归。

## 按顺序读

1. [为会调用工具的代理建立评估体系](demystifying-evals-for-ai-agents.md)
2. [在投资评估基础设施前校准成功标准](agent-evaluation-readiness-checklist.md)
3. [用小型可重复评估测试技能](testing-agent-skills-systematically-with-evals.md)
4. [从编码评估中找出基础设施噪声](quantifying-infrastructure-noise-in-agentic-coding-evals.md)
5. [用失败样本校准评估集与模型评分器](why-i-stopped-trusting-clean-benchmarks-and-llm-as-judge-alone.md)

## 练习与验收

建立 6 个坏链检查样本，包含跳转、超时和误报。先验证评分器能区分故意做错的报告，再重复运行记录结果。

**验收**　评估能识别错误产物。分母包含超时，记录模型、工具、环境版本与重复运行表现。

## 资源索引

- [从任务、运行到可信评分](#evaluation)
- [将确定性验证接进工作流和 CI](#regression)
- [测试工具和技能是否改善结果](#tool-skill-eval)
- [读懂公开基准与覆盖边界](#benchmarks)
- [评分器、数据质量与对照实验](#graders)
- [评估工具和在线质量监测](#eval-platforms)

<a id="evaluation"></a>

### 从任务、运行到可信评分

- [为会调用工具的代理建立评估体系](demystifying-evals-for-ai-agents.md) · 中文笔记
- [在投资评估基础设施前校准成功标准](agent-evaluation-readiness-checklist.md) · 中文笔记
- [把真实对话和已知坏对话放进评估开发循环](eval-driven-development-build-and-evaluate-reliable-ai-agents.md) · 中文笔记
- [Agent Evaluation Framework 2026: Metrics, Rubrics & Benchmarks](https://galileo.ai/blog/agent-evaluation-framework-metrics-rubrics-benchmarks) · 原页已迁移。原链接当前落到 Splunk Agent Observability 产品页，原指标与 rubric 指南在该页面已不可见。
- [从真实失败到修复、复测和门禁](driving-the-agent-quality-flywheel-from-your-coding-agent.md) · 中文笔记
- [从编码评估中找出基础设施噪声](quantifying-infrastructure-noise-in-agentic-coding-evals.md) · 中文笔记
- [用失败样本校准评估集与模型评分器](why-i-stopped-trusting-clean-benchmarks-and-llm-as-judge-alone.md) · 中文笔记
- [AgentAssay: Token-Efficient Regression Testing for Non-Deterministic Agent Workflows](https://arxiv.org/abs/2603.02601) · 论文摘要。研究减少非确定性代理的回归试验所需样本和 token。
- [Towards a Science of AI Agent Reliability](https://arxiv.org/abs/2602.16666) · 论文摘要。提出一致性、鲁棒性、安全等可靠性指标，观察能力与可靠性的变化。

<a id="regression"></a>

### 将确定性验证接进工作流和 CI

- [How I Verify Claude Code Output Without Reading Every Line](https://eivindkjosbakken.substack.com/p/how-to-effectively-verify-claude) · **三次未取到资料**（TLS 连接中断 × 3）。
- [sentrux](https://github.com/sentrux/sentrux) · 仓库。Real-time architectural sensor that helps AI agents close the feedback loop, enabling recursive self-improvement of code quality. Pure Rust.
- [shadcn-ui/lint](https://github.com/shadcn-ui/lint) · 仓库。An agent-first linter for Tailwind design systems. Write design system rules that agents can verify.
- [SLCR (Sliceable, Linked, Checkable Requirements)](https://github.com/wack/slcr) · 仓库。An open standard for agent-native software requirements.
- [kwant](https://github.com/alexsergivan/kwant) · 仓库。Your own team of AI bots in one self-hosted binary: spaces, every account you have, handoffs, approvals and routines. Open-source, self-hosted alternative to Grok Bot, Claude Duet and…
- [BriefCheck](https://github.com/yulongwu-x/BriefCheck) · 仓库。Catch hallucinated diff citations in any AI PR review — zero-dependency CLI, Claude Code Stop hook, MCP server, zero-key GitHub Action & live playground.
- [Apex verify](https://github.com/apex-engine-dev/apex-verify) · 仓库。Catch AI code changes that pass your tests but are wrong. A different model writes the missing checks, proves they can fail, and answers ready / not ready with evidence. CLI, Claude Code…
- [punchtape](https://github.com/neurophant/punchtape) · 仓库。A state machine that makes your AI get the entire job done — start to finish, with every claim proven. Any agent, any stack. Offline, MIT. done: true has to be earned.
- [AgentLint](https://github.com/0xmariowu/AgentLint) · 仓库。The linter for your agent harness. Works with Claude Code, Codex, and Cursor.
  - [AgentLint — project site](https://www.agentlint.app/) · 项目入口。展示对代理规则文件、CI 与 hooks 的静态检查。
- [receipt-check](https://github.com/sammyawad/receipt-check) · 仓库。Check the receipt an AI coding agent reports when it says a task is done: claimed vs tested commit, skipped or failed required checks, missing evidence. Single-file Node CLI, no dependencies.
- [Agent Reliability Analyzer](https://github.com/trustabl/agent-reliability-analyzer) · 仓库。Agent Reliability Analyzer: deterministic scanner that finds and fixes AI agent reliability failures
- [SurfaceLoom](https://github.com/LeonEvo1103/surfaceloom) · 仓库。Open-source AI agent testing framework for browser & native desktop apps: verify approvals, tool side effects, Playwright/UIA/AX & MCP runs with evidence.
- [Coder Eval](https://github.com/UiPath/coder_eval) · 仓库。Playwright for coding agents. Test that your skills, MCP servers, and CLIs actually work when an agent uses them — sandboxed YAML suites, A/B experiments, CI gates.
- [desloppify](https://github.com/peteromallet/desloppify) · 仓库。Agent harness to make your slop code well-engineered and beautiful.
- [alibaba/open-code-review](https://github.com/alibaba/open-code-review) · 仓库。Secure, fast, efficient, battle-tested at Alibaba's scale. Hybrid architecture code review tool: deterministic pipelines + LLM Agent, precise line-level comments, built-in multi-language…

<a id="tool-skill-eval"></a>

### 测试工具和技能是否改善结果

- [用小型可重复评估测试技能](testing-agent-skills-systematically-with-evals.md) · 中文笔记
- [分别测试技能触发、执行和产物](evaluating-skills.md) · 中文笔记
- [用相同任务评审设计技能的影响](claude-design-skills-tested.md) · 中文笔记
- [SkillTester: Benchmarking Utility and Security of Agent Skills](https://arxiv.org/abs/2603.28815) · 论文摘要。同时评估安装技能带来的任务收益和安全风险。
- [Agent Skills Can Be Harmful: An Empirical Study of Skill-Induced Failures in LLM Agents](https://arxiv.org/abs/2608.11888) · 论文摘要。将失败和成本回归归因到具体技能，检验新技能在哪些任务上会拖累代理。
- [SkillOpt](https://github.com/microsoft/SkillOpt) · 仓库。SkillOpt is a text-space optimizer that trains reusable natural-language skills for frozen LLM agents through trajectory-driven edits, validation-gated updates, and deployable best_skill.md artifacts.
- [AIP: A Graph Representation for Learning and Governing Agent Skills](https://arxiv.org/abs/2606.04781) · 论文摘要。用图表示技能结构，将学习、治理和运行过程连起来。
- [mgechev/skillgrade](https://github.com/mgechev/skillgrade) · 仓库。Eval harness for AI coding agents
- [mcp-test-harness](https://github.com/vaquarkhan/mcp-test-harness) · 仓库。a Testing framework for MCP servers
- [ComplexMCP](https://arxiv.org/abs/2605.10787) · 论文摘要。用复杂 MCP 交互测量工具选择、组合与任务完成。
  - [ComplexMCP — implementation](https://github.com/ATH-MaaS/complex-mcp) · 仓库。\[ICML 2026\] ComplexMCP: Evaluation of LLM Agents in Dynamic, Interdependent, and Large-Scale Tool Sandbox
- [AgentProbe](https://github.com/chhayankjain/agentprobe-toolkit) · 仓库。Test how your LLM agent handles tool failures. Wrap its tools, inject deterministic faults, and fail CI unless every fault actually fired. pytest-friendly, with OpenTelemetry traces. pip…

<a id="benchmarks"></a>

### 读懂公开基准与覆盖边界

- [SWE-bench](https://www.swebench.com) · 基准入口。以真实 GitHub 问题与代码库检验补丁，提供 Verified 等子集和结果排行。
- [Terminal-Bench](https://github.com/laude-institute/terminal-bench) · 仓库。A benchmark for LLMs on complicated tasks in the terminal
- [tau-bench](https://github.com/sierra-research/tau-bench) · 仓库。Code and Data for Tau-Bench
- [AgentBench](https://github.com/THUDM/AgentBench) · 仓库。A Comprehensive Benchmark to Evaluate LLMs as Agents (ICLR'24)
- [Claw-Eval](https://github.com/claw-eval/claw-eval) · 仓库。Claw-Eval is an evaluation harness for evaluating LLM as agents. All tasks verified by humans.
- [Accio-org/RealReplicaBench](https://github.com/Accio-org/RealReplicaBench) · 仓库。CommerceAgentBench: Benchmarking Long-Horizon Agents in High-Fidelity, Stateful, and Reproducible Replicas of Real Online Services
- [AgentLens: Revealing The Lucky Pass Problem in SWE-Agent Evaluation](https://arxiv.org/abs/2605.12925) · 论文摘要。检查轨迹来区分稳定完成与偶然通过的软件工程任务。
- [StaminaBench: Stress-Testing Coding Agents over 100 Interaction Turns](https://arxiv.org/abs/2606.19613) · 论文摘要。在连续变更请求中衡量编码代理能维持多少轮任务质量。
- [Harness-Bench: Measuring Harness Effects across Models in Realistic Agent Workflows](https://arxiv.org/abs/2605.27922) · 论文摘要。控制模型与运行配置，衡量不同模型、不同任务上的 Harness 效应。
- [Stop Comparing LLM Agents Without Disclosing the Harness](https://arxiv.org/abs/2605.23950) · 论文摘要。主张评估应披露完整 Harness 配置，并把波动归因到相应变量。
- [OccuBench: Evaluating AI Agents on Real-World Professional Tasks via Language World Models](https://arxiv.org/abs/2604.10866) · 论文摘要。以多个职业的真实场景评估任务处理能力和外部环境交互。
- [STATE-Bench](https://github.com/microsoft/STATE-Bench) · 仓库。Benchmark AI Agents on Enterprise Workflows
- [LevelBench-100](https://github.com/levelcfo/levelbench-100) · 仓库。LevelBench (v5.2): Vendor-neutral AI Accounting & Multi-ERP Month-End Close Benchmark (15 raw models, 8 labs, 105 unseen SMB closes, 1,575 runs, 5 zero-PII synthetic teasers, 40 close…
- [SpecBench: Measuring Reward Hacking in Long-Horizon Coding Agents](https://arxiv.org/abs/2605.21384) · 论文摘要。将规格、可见测试与保留测试分开，衡量是否只优化代理可见信号。
  - [SpecBench — implementation](https://github.com/WecoAI/SpecBench) · 仓库。Contribute to WecoAI/SpecBench development by creating an account on GitHub.
- [How Much Do Coding Agents Over-Edit, and Why? An Empirical Study of Unneeded Edits in Repository-Level Agent Patches](https://arxiv.org/abs/2611.34875) · 论文摘要。追踪提交中的非必要改动从哪里出现，检验最小变更与验收之间的关系。

<a id="graders"></a>

### 评分器、数据质量与对照实验

- [识别浏览型评估里的答案污染与评估意识](eval-awareness-in-claude-opus-4-6-s-browsecomp-performance.md) · 中文笔记
- [随着模型变化反复验证技术评估](designing-ai-resistant-technical-evaluations.md) · 中文笔记
- [把评估里出现的非预期动作转成防护用例](investigating-unintended-model-actions-in-our-evaluations-and-internal-use.md) · 中文笔记
- [LLM Readiness Harness: Evaluation, Observability, and CI Gates for LLM/RAG Applications](https://arxiv.org/abs/2603.27355) · 论文摘要。使用评估、观测与 CI 门禁把 LLM/RAG 的准备度变成部署决策。
- [Agentic Harness for Real-World Compilers: A Case Study in Specialized Tool Design](https://arxiv.org/abs/2603.20075) · 论文摘要。让编译器领域的代理使用专门工具理解错误与验证修复。
- [SemaPLC: A Project-Grounded, Verification-Gated Agent Harness for PLC Code Generation](https://arxiv.org/abs/2608.18565) · 论文摘要。将项目约束与可执行验证串进 PLC 代码生成。
- [Rethinking Verification in Agent Harnesses](https://arxiv.org/abs/2610.34577) · 论文摘要。讨论如何把验证作为运行时构件处理输出和过程。
- [VeriHarness: Scaling Agentic Verification for Long-Horizon Tasks](https://arxiv.org/abs/2610.00972) · 论文摘要。研究长任务的输出随复杂度增长时，怎样用 Harness 支撑验证。
  - [VeriHarness — implementation](https://github.com/google-research/veriharness) · 仓库。Contribute to google-research/veriharness development by creating an account on GitHub.
- [How Deterministic SAST and AI Security Agents Divide the Work: VulnBench 2.0](https://arxiv.org/abs/2610.38617) · 论文摘要。比较确定性静态分析与代理式审查的防御覆盖，强调配置会改变召回。
- [The Harness Is the Model: Agent Scaffolding Changes a Fixed LLM's Compliance with Banking Conduct Rules](https://arxiv.org/abs/2611.06116) · 论文摘要。考察固定模型在不同 Harness 下执行金融业务规则的变化。
  - [The Harness Is the Model — implementation](https://github.com/mhuyut/harness-is-the-model) · 仓库。Replication package for 'The Harness Is the Model: Agent Scaffolding Changes a Fixed LLM's Compliance with Banking Conduct Rules, Unevenly Across Models' (Huyut, arXiv 2026)

<a id="eval-platforms"></a>

### 评估工具和在线质量监测

- [了解 Bedrock AgentCore 的在线质量评估能力](amazon-bedrock-agentcore-evaluations-is-now-generally-available.md) · 中文笔记
- [promptfoo](https://github.com/promptfoo/promptfoo) · 仓库。Test your prompts, agents, and RAGs. Red teaming/pentesting/vulnerability scanning for AI. Compare performance of GPT, Claude, Gemini, DeepSeek, and more. Simple declarative configs with…
- [DeepEval](https://github.com/confident-ai/deepeval) · 仓库。The LLM Evaluation Framework
- [Inspect AI](https://github.com/UKGovernmentBEIS/inspect_ai) · 仓库。Inspect: A framework for large language model evaluations
- [EvalShift](https://github.com/evalshift/evalshift-cli) · 仓库。Open-source LLM migration and regression testing for AI agents. Compare models, detect tool-call regressions, and gate model changes in CI.
- [Nautilus Compass](https://github.com/chunxiaoxx/nautilus-compass) · 仓库。Open memory & reliability layer for AI agents + independent judging/verification (NACRE judge, caliber-bench meta-benchmark, preregistered criteria) — by Nautilus Platform

[返回学习索引](../README.md)
