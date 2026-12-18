# 走通 OpenAI Function Calling 的五步协议

- 整理时间 2026-12-18
- 模块 [04 工具、Skills 与通信协议](README.md)
- 原文 [Function Calling — OpenAI Docs](https://platform.openai.com/docs/guides/function-calling)
- 阅读入口 [原站当前页面](https://developers.openai.com/api/docs/guides/function-calling)

## 核心内容

- 客户端带工具定义发起请求，收到函数调用后解析并验证参数，运行应用代码，按调用 ID 回填工具输出，再接收最终回复或下一轮动作。
- 严格 schema 有助于约束参数结构。工具选择策略和并行调用行为应随模型及任务配置，权限和领域校验仍由应用负责。

## 实践

为单调用、多调用和工具报错分别写契约测试，验证工具结果能回到对应请求。

## 原文图表

![函数工具调用步骤](https://cdn.openai.com/API/docs/images/function-calling-diagram-steps.png)

图源 [原图](https://cdn.openai.com/API/docs/images/function-calling-diagram-steps.png) · [原文](https://developers.openai.com/api/docs/guides/function-calling)
