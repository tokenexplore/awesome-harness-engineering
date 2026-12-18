# 用编译器实验观察并行代理协作

- 整理时间 2026-12-18
- 模块 [08 编排、并行与耐久执行](README.md)
- 原文 [Building a C Compiler with a Team of Parallel Claudes](https://www.anthropic.com/engineering/building-c-compiler)
- 阅读入口 [原站当前页面](https://www.anthropic.com/research/building-c-compiler)

## 核心内容

- Anthropic 让多个 Claude 会话从共同任务出发，在独立工作区取任务、修改并提交，用 Git 和锁协调。大量现有测试为编译器行为提供明确反馈。
- 作者强调日志应可快速阅读，任务要方便并行，多代理需要明确分工。案例长时间运行的结果仍有功能缺口，受测试覆盖影响。

## 实践

为两个独立任务建隔离工作区，让代理争用一个任务时遵守领取和释放规则。先把反馈测好，再增加并行数。
