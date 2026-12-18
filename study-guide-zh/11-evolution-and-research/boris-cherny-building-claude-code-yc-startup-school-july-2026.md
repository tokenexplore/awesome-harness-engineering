# 模型更新时重新验证 Claude Code 的脚手架

- 整理时间 2026-12-18
- 模块 [11 跟进研究与 Harness 演进](README.md)
- 原文 [Boris Cherny: We Cut 80% of Claude Code’s Prompt : YC Startup Library](https://www.ycombinator.com/library/UN-boris-cherny-building-claude-code)（原站逐字稿）
- 阅读入口 [原站当前页面](https://www.ycombinator.com/library/UN-boris-cherny-we-cut-80-of-claude-code-s-prompt)

## 核心内容

- YC 访谈的原站逐字稿谈到，团队在模型升级时尝试移除系统提示和工具约束，逐条加回并用评估确定哪些仍帮助模型。最新案例中访谈提到删除八成以上的系统提示。
- 能力增长会让原来有用的规则妨碍模型发挥。团队持续积累评估用例，产品也要把已有模型能力变成可用功能。

## 实践

复制自己的常见任务评估集，保持模型版本固定后做规则移除实验。清楚记录准确率、成本和可控性的变化。
