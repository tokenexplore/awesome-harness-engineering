# 通过初始化器和进度产物保持跨会话开发

- 整理时间 2026-12-18
- 模块 [02 循环、停止条件与任务规划](README.md)
- 原文 [Effective harnesses for long-running agents](https://www.anthropic.com/engineering/effective-harnesses-for-long-running-agents)
- 阅读入口 [原站当前页面](https://www.anthropic.com/research/effective-harnesses-for-long-running-agents)

## 核心内容

- 初始化代理写好可启动环境、功能清单和进度文件。执行代理接手时先定位目录、读历史并运行冒烟测试，再挑一个功能推进。
- 清单要求逐项验证，防止过早宣布完成。提交与进度文档交代改动和遗留问题，浏览器端到端测试覆盖真实使用行为。

## 实践

安排一轮中途换会话演练。新会话应能从仓库判断下一步，并以明确验收证据更新功能状态。

## 原文图表

![代理用浏览器测试应用](https://assets.claude.com/f94c2257964fb2d623f1e81f874977ebfc0986bc.gif)

图源 [原图](https://assets.claude.com/f94c2257964fb2d623f1e81f874977ebfc0986bc.gif) · [原文](https://www.anthropic.com/research/effective-harnesses-for-long-running-agents)
