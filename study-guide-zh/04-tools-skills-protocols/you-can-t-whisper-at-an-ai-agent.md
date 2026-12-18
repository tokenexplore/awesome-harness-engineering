# 用工具与验证影响代理的 Stripe 集成习惯

- 整理时间 2026-12-18
- 模块 [04 工具、Skills 与通信协议](README.md)
- 原文 [You can't whisper at an AI agent](https://stripe.dev/blog/ai-steering-experiments)

## 核心内容

- Stripe 对代码代理使用 API 的方式做多组引导实验。远端文档、静态说明等被采用的程度因模型和工作流而异。
- 把最新知识送到代理实际访问的路径，并提供贴近任务的工具和校验，较易看到重复的行为变化。文章对失败做了拆解。

## 实践

给一条 API 集成设置正确版本、错误处理和验收检查。观察模型是否实际读取相关资料，再判断如何改善投放。

## 原文图表

![Stripe 集成技能示例](https://stripe.dev/images/ai-steering-experiments/tweet.png)

图源 [原图](https://stripe.dev/images/ai-steering-experiments/tweet.png) · [原文](https://stripe.dev/blog/ai-steering-experiments)
