# LLM 知识学习文档交接说明

## 项目目标

将用户提供的 LLM、Agent 相关文章整理成便于复习的中文学习资料：抽取核心内容、按逻辑结构表达，并把每篇笔记以独立 HTML 文件保存在本目录。

## 当前进度

已整理 24 篇笔记，均放在本目录（截至 2026-12-21）：

| # | 中文标题 | HTML 文件 | 来源 / 备注 |
| --- | --- | --- | --- |
| 1 | 什么是 AI 智能体？ | [what-are-ai-agents-ibm.html](./what-are-ai-agents-ibm.html) | IBM（来源未记录） |
| 2 | 深入解析 Codex 智能体循环 | [unrolling-the-codex-agent-loop.html](./unrolling-the-codex-agent-loop.html) | OpenAI（2026-01-23，Michael Bolin） |
| 3 | 解锁 Codex Harness：我们如何构建 App Server | [unlocking-the-codex-harness.html](./unlocking-the-codex-harness.html) | OpenAI（2026-02-04，Celia Chen） |
| 4 | 在智能体优先的世界中利用 Codex | [openai-codex-harness-engineering.html](./openai-codex-harness-engineering.html) | OpenAI（来源未记录） |
| 5 | The Anatomy of an Agent Harness | [anatomy-of-an-agent-harness.html](./anatomy-of-an-agent-harness.html) | 来源未记录 |
| 6 | Harness Design for Long-Running Apps | [harness-design-long-running-apps.html](./harness-design-long-running-apps.html) | 来源未记录 |
| 7 | Harness Engineering for Coding Agent Users | [harness-engineering-coding-agent-users.html](./harness-engineering-coding-agent-users.html) | 来源未记录 |
| 8 | ReAct 论文 | [react-synergizing-reasoning-acting.html](./react-synergizing-reasoning-acting.html) | arXiv 2210.03629 |
| 9 | Building Effective Agents | [building-effective-agents.html](./building-effective-agents.html) | Anthropic（来源未记录） |
| 10 | A Practical Guide to Building Agents | [practical-guide-to-building-agents.html](./practical-guide-to-building-agents.html) | 来源未记录 |
| 11 | Writing Effective Tools for Agents | [writing-effective-tools-for-agents.html](./writing-effective-tools-for-agents.html) | 来源未记录 |
| 12 | Context Engineering · Azure SRE Agent | [context-engineering-azure-sre-agent.html](./context-engineering-azure-sre-agent.html) | Microsoft / Azure（来源未记录） |
| 13 | Demystifying Evals for AI Agents | [demystifying-evals-for-ai-agents.html](./demystifying-evals-for-ai-agents.html) | 来源未记录 |
| 14 | Beyond Permission Prompts | [beyond-permission-prompts.html](./beyond-permission-prompts.html) | 来源未记录 |
| 15 | Codex 钩子（Hooks） | [codex-hooks.html](./codex-hooks.html) | 官方文档 learn.chatgpt.com（2026-12-17 整理） |
| 16 | 本机 Codex 运行架构实测笔记（app-server 化，0.178.0） | [codex-app-server-local-notes-v0.178.0.html](./codex-app-server-local-notes-v0.178.0.html) | 本机实测（2026-12-16） |
| 17 | 扩展思考（Extended Thinking）· 手动预算模式与迁移 | [claude-extended-thinking.html](./claude-extended-thinking.html) | Claude Platform 官方文档（2026-12-17 整理） |
| 18 | Loop 工程：上手 Claude Code 的循环 | [claude-code-loops.html](./claude-code-loops.html) | Anthropic / Claude Code（2026-06-30，Delba de Oliveira、Michael Segner） |
| 19 | Life-Harness (V2)：适配接口，而非模型 | [life-harness.html](./life-harness.html) | GitHub Tianshi-Xu/Life-Harness README（arXiv 2605.22166，2026-12-21 整理） |
| 20 | 中间件如何让你定制自己的 Agent Harness | [how-middleware-lets-you-customize-your-agent-harness.html](./how-middleware-lets-you-customize-your-agent-harness.html) | LangChain Blog（2026-03-26，Sydney Runkle） |
| 21 | Loop 工程的艺术：四层循环如何叠加 | [the-art-of-loop-engineering.html](./the-art-of-loop-engineering.html) | LangChain Blog（2026-06-16，Sydney Runkle） |
| 22 | VS Code 里 GitHub Copilot 背后的编码 Harness | [agent-harnesses-github-copilot-vscode.html](./agent-harnesses-github-copilot-vscode.html) | VS Code Blog（2026-05-15，Julia Kasper、Megan Rogge、Aaron Munger） |
| 23 | Claude Code 中的动态工作流 | [introducing-dynamic-workflows-in-claude-code.html](./introducing-dynamic-workflows-in-claude-code.html) | Anthropic / Claude Code（2026-05-28） |
| 24 | 用 Codex 执行长时间跨度任务 | [run-long-horizon-tasks-with-codex.html](./run-long-horizon-tasks-with-codex.html) | OpenAI Developers Blog（未标注日期/作者；2026-12-21 整理） |

> 第 2 篇覆盖 Agent loop 的工作方式、提示构建、Responses API 的工具调用往返、SSE 事件、提示缓存、无状态请求与 ZDR 的取舍、上下文压缩、工程启示、术语和自测问题。

## 后续文章处理规则

1. **以用户提供的文章为准。** 用户给出 URL 后，先阅读原文再整理；文章内容会变化或存在细节争议时，回到原文核对，不凭标题猜测。
2. **抽取并结构化，不逐段翻译。** 用中文概括核心论点、概念关系、机制、设计取舍和可复用的工程启示。保留必要英文术语，并用简洁中文解释。
3. **准确区分事实与总结。** 原文描述的具体产品行为应标明对应产品及原文时间；从文章归纳出的启示可清晰表达为总结，避免把单个产品的做法写成所有 Agent 的通用事实。
4. **英文文件名优先。** 文件名使用原文 URL 中的英文 slug，例如 `unrolling-the-codex-agent-loop.html`。不要把中文标题拼进文件名；用户会通过地址检测转换为中文。
5. **HTML 内使用中文原文标题。** 文档 `<title>` 和页面主标题写中文标题，英文标题可作为副标题。保留来源链接、作者和发布日期（若原文有提供）。
6. **保存位置固定。** 每篇独立 HTML 放在 `/Users/daiyan/corp/docs/llm/` 根目录。新增前检查 slug 是否已存在，避免覆盖或重复整理；需要更新时修改对应已有文件。
7. **保持现有笔记的可读风格。** 参考目录内其他 HTML：中文、响应式布局、清晰层级、简洁卡片与可读配色。推荐结构：文章元信息、核心结论、主题分节、机制/流程、工程启示、术语速查和复习问题。文章较短时可删减不适用部分。
8. **完成后汇报文件路径和内容范围。** 除非用户要求，不额外运行测试；但要确认目标文件已写入且命名正确。
9. **优先引用原文图片。** 原文包含流程图、架构图、示意图等时，尤其是流程图/架构图，直接以原图外链方式引用过来（不下载、不重绘），并保留图注与来源；只有当原图无法访问或不足以表达概念时，才改用文字、表格或自绘。
10. **写完后直接用浏览器打开。** 每篇 HTML 写入目录后，直接用系统默认浏览器打开该文件给用户预览，不再另行询问是否打开。

## 文件命名示例

如果原文地址是 `https://example.com/notes/why-agents-need-memory/`，文件名采用：

```text
why-agents-need-memory.html
```

HTML 页面内则使用原文中文标题，并附英文标题或来源链接。

