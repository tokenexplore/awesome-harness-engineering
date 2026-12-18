# 把 Copilot 的产品行为作为可持续评估的编辑面

- 整理时间 2026-12-18
- 模块 [02 循环、停止条件与任务规划](README.md)
- 原文 [The Coding Harness Behind GitHub Copilot in VS Code](https://code.visualstudio.com/blogs/2026/05/15/agent-harnesses-github-copilot-vscode)

## 核心内容

- VS Code 将上下文、工具、权限和 UI 反馈放在编辑器运行时，模型生成的动作由实际环境执行。循环设计足以改变相同模型的体验。
- 团队用 VSC-Bench 等本地及大规模任务比较 Harness 修改，并在合并前检查输出质量及成本。测试记录可归因到完整的模型与运行时组合。

## 实践

为工具与上下文改动选真实编辑器任务，固定模型对比行为证据。让版本更新后的结果可以追溯到配置。

## 原文图表

![VS Code 的评估管道](https://code.visualstudio.com/assets/blogs/2026/05/15/evaluations.webp)

图源 [原图](https://code.visualstudio.com/assets/blogs/2026/05/15/evaluations.webp) · [原文](https://code.visualstudio.com/blogs/2026/05/15/agent-harnesses-github-copilot-vscode)
