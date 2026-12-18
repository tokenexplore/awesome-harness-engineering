# 在受限执行环境处理 MCP 的大批量数据

- 整理时间 2026-12-18
- 模块 [04 工具、Skills 与通信协议](README.md)
- 原文 [Code Execution with MCP: Building More Efficient Agents](https://www.anthropic.com/engineering/code-execution-with-mcp)
- 阅读入口 [原站当前页面](https://www.anthropic.com/research/code-execution-with-mcp)

## 核心内容

- 将 MCP 工具映射为代码 API 和可按需查看的目录。模型用代码调用多个工具、过滤或聚合结果，只将必要字段返回模型。
- 执行环境可减少定义与中间结果所占 token，保留可复用流程和持久化状态。隐私过滤和沙箱权限要同时落实。

## 实践

把一条取回大量数据的查询改为受控聚合脚本，比对结果完整性、上下文用量和外部副作用。

## 原文图表

![将工具定义和结果送进模型的默认方式](https://assets.claude.com/9ecf165020005c09a22a9472cee6309555485619.png?w=2560&q=70&fm=webp&fit=max)

图源 [原图](https://assets.claude.com/9ecf165020005c09a22a9472cee6309555485619.png?w=2560&q=70&fm=webp&fit=max) · [原文](https://www.anthropic.com/research/code-execution-with-mcp)
