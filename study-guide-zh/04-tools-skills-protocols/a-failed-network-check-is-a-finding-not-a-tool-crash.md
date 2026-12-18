# 分开记录工具执行失败和检查发现异常

- 整理时间 2026-12-18
- 模块 [04 工具、Skills 与通信协议](README.md)
- 原文 [A failed network check is a finding, not a tool crash](https://gist.github.com/seifip/fa05e77888fc8ec0e99463084f056ae6#file-readme-md)

## 核心内容

- Gist 以网络诊断为例，诊断工具发现连接问题时仍可能生成结构化报告并以非零状态结束。包装层若一律抛出异常，诊断证据就无法交回代理。
- 工具可返回执行状态、领域结果与经过校验的报告，配置等敏感参数在模型之外绑定。

## 实践

为正常结果、发现故障、有错误而无有效报告三种情况写返回契约，让重试逻辑选择合适动作。
