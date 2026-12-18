# 组合技能、Shell 和压缩支持长程执行

- 整理时间 2026-12-18
- 模块 [04 工具、Skills 与通信协议](README.md)
- 原文 [Shell + Skills + Compaction: Tips for Long-Running Agents](https://developers.openai.com/blog/skills-shell-tips)

## 核心内容

- OpenAI 将技能定义为可按需加载的过程包，用托管 Shell 赋予执行和可检索文件，通过上下文压缩在接近预算时延续会话。
- 把有形输出保存在文件，用代表性例子和脚本提高可复现性。文中同时讨论环境复用、网络访问和长运行的边界。

## 实践

为一个重复任务编写 SKILL.md、简单脚本和可检查输出。用一次长会话观察技能触发、状态维持和恢复。
