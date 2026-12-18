# 分别理解模型、Harness 与上下文的持续学习

- 整理时间 2026-12-18
- 模块 [11 跟进研究与 Harness 演进](README.md)
- 原文 [Continual learning for AI agents](https://blog.langchain.com/continual-learning-for-ai-agents/)
- 阅读入口 [原站当前页面](https://www.langchain.com/blog/continual-learning-for-ai-agents)

## 核心内容

- 文章用三层解释持续学习。权重更新改变模型行为，修改循环和工具改变 Harness，写入文件和检索知识改变上下文。
- 轨迹能够为不同层提供改进信号。三层的反馈周期、影响范围、回滚成本和验证方式不同。

## 实践

挑一个已经真实发生的失败，尝试用最低成本的可回滚改动修复，并写出进一步修改 Harness 或权重的触发证据。

## 原文图表

![持续学习分层示意图](https://cdn.prod.website-files.com/65c81e88c254bb0f97633a71/69d77b4358ecc5d5d95367ce_Screenshot-2026-04-04-at-8.22.30---AM.png)

图源 [原图](https://cdn.prod.website-files.com/65c81e88c254bb0f97633a71/69d77b4358ecc5d5d95367ce_Screenshot-2026-04-04-at-8.22.30---AM.png) · [原文](https://www.langchain.com/blog/continual-learning-for-ai-agents)
