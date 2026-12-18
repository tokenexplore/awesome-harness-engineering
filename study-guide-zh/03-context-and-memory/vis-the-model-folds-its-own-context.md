# 让模型折叠已完成的步骤并保留底层记录

- 整理时间 2026-12-18
- 模块 [03 上下文、压缩与持久记忆](README.md)
- 原文 [Vis: the model folds its own context](https://github.com/Blockether/vis/blob/main/resources/vis-docs/context-management.md)

## 核心内容

- Vis 把 settled work 的 gist 写回当前上下文，原始步骤继续存储并可查。执行时只送回实际打印内容，可调用过去会话的结果再验证。
- 系统接近预算时提示压缩，超过上限则要求 fold。折叠给当前会话留出空间，后续需要细节时可以回访已保存的步骤。

## 实践

将一个阶段的结论、证据链接、待定项和下一步写成摘要，再测试从保存记录找回遗漏信息。
