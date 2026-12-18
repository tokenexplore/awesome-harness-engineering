# 建立 MCP 集成的防守验收清单

- 整理时间 2026-12-18
- 模块 [05 权限、隔离与人工审批](README.md)
- 原文 [MCP Security Testing Checklist](https://loki-intelligence.com/blog/mcp-security-testing-checklist)

## 核心内容

- 清点服务器、工具、资源及数据流。对授权、读写范围、日志、隐私、异常接口响应和恢复进行独立核验。
- 工具描述和远程返回也是外来数据。审核声明、实际行为和宿主权限是否一致。

## 实践

用授权测试服务分别检查最小读权限、批准写操作和明确拒绝三种路径，保存工具与应用两侧日志。
