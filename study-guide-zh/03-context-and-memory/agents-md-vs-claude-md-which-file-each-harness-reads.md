# 验证编码代理实际读取什么规则文件

- 整理时间 2026-12-18
- 模块 [03 上下文、压缩与持久记忆](README.md)
- 原文 [AGENTS.md vs CLAUDE.md: which file each harness reads](https://rigfit-harness.vercel.app/agents-md-vs-claude-md/)

## 核心内容

- 资料比较 AGENTS.md 与 CLAUDE.md 在不同 Harness 的读取、目录搜索和优先级。建议将跨工具规则集中到通用说明，按需要添加客户专属入口。
- 多份相似规则容易漂移。不同运行时、版本、工作路径可能改变本地覆盖关系。

## 实践

在目标工具、版本和目录各建立一个可辨认的测试规则，记录生效来源，再维护团队的兼容表。
