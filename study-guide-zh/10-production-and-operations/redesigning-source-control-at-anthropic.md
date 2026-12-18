# 让版本控制能承载高并行的代理工作区

- 整理时间 2026-12-18
- 模块 [10 生产落地、运营与成本](README.md)
- 原文 [Redesigning source control at Anthropic](https://www.anthropic.com/engineering/redesigning-source-control)
- 阅读入口 [原站当前页面](https://www.anthropic.com/research/redesigning-source-control)

## 核心内容

- Anthropic 解释代理规模增加后单体仓库与传统 checkout 的性能和资源压力。Scion 用轻量工作区及内容按需访问来降低并行任务成本。
- 缓存、工作区隔离和共享后端影响启动、吞吐与恢复。文章结合生产部署讨论取舍。

## 实践

监控工作区启动、文件访问尾延迟和磁盘占用。模拟同时创建多个工作区，检查不同任务的变更隔离。

## 原文图表

![Scion checkout 架构](https://assets.claude.com/cba1eaaa67385fd00f210badaacd147de480120b.png?w=2560&q=70&fm=webp&fit=max)

图源 [原图](https://assets.claude.com/cba1eaaa67385fd00f210badaacd147de480120b.png?w=2560&q=70&fm=webp&fit=max) · [原文](https://www.anthropic.com/research/redesigning-source-control)
