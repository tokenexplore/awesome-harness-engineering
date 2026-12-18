# 在任务彼此独立时再使用并行编码代理

- 整理时间 2026-12-18
- 模块 [08 编排、并行与耐久执行](README.md)
- 原文 [How to orchestrate agents using mission control](https://github.blog/ai-and-ml/github-copilot/how-to-orchestrate-agents-using-mission-control/)
- 阅读入口 [原站当前页面](https://blog.github.com/ai-and-ml/github-copilot/how-to-orchestrate-agents-using-mission-control/)

## 核心内容

- GitHub 以 Mission Control 介绍从逐项委派转向监控多个后台任务。可借助清晰提示、定制代理和项目指令让执行一致。
- 相互依赖或容易冲突的工作适合保留串行。监控早期漂移、日志和 PR 证据减少并行放大错方向的风险。

## 实践

先选两个边界分离的任务，明确可修改路径与验收产物。为需要人工判断的信号设介入时点。
