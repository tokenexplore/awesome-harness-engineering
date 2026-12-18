# 定期检查代理监控的覆盖范围

- 整理时间 2026-12-18
- 模块 [05 权限、隔离与人工审批](README.md)
- 原文 [Red-Teaming Anthropic's Internal Agent Monitoring Systems — METR](https://metr.org/blog/2026-03-25-red-teaming-anthropic-agent-monitoring/)

## 核心内容

- METR 描述内部代理监控的授权评估，结论侧重监控覆盖、告警解释和不同控制层可能共同失效。部分问题已被修复。
- 监控可以补充权限与隔离。评估范围有限，应将监控效果、有效拦截和人工响应分开衡量。

## 实践

在已批准的受控环境演练无害模拟异常，记录哪一层发现、日志是否齐全及告警如何到达人员。
