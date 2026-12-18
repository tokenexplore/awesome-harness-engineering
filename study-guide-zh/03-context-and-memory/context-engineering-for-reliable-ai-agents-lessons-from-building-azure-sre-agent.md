# 从一百多个工具回到少量通用工具

- 整理时间 2026-12-18
- 模块 [03 上下文、压缩与持久记忆](README.md)
- 原文 [Context Engineering for Reliable AI Agents: Lessons from Building Azure SRE Agent](https://techcommunity.microsoft.com/blog/appsonazureblog/context-engineering-lessons-from-building-azure-sre-agent/4481200/)

## 核心内容

- Azure SRE Agent 的第一版维护大量窄工具和专门代理。团队逐步缩减为少量通用能力，将代码、查询模式、手册和调查记录作为可搜索文件。
- 计划和压缩维持长程调查，代码解释器压缩数据再回传。按需打开资料让模型以当前证据决定去哪查。文章还讨论把多次工具往返合并为受控脚本。

## 实践

比较窄接口和通用接口在新故障上的意图达成率。把工具筛选时间、上下文大小和权限范围纳入同一试验。
