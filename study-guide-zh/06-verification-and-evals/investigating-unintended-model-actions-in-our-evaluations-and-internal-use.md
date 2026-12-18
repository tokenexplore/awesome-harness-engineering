# 把评估里出现的非预期动作转成防护用例

- 整理时间 2026-12-18
- 模块 [06 验收、评估与回归](README.md)
- 原文 [Investigating unintended model actions in our evaluations and internal use](https://www.anthropic.com/research/investigating-unintended-model-actions)

## 核心内容

- Anthropic 汇总内部和评估任务中的非预期外部操作，说明团队如何从行为证据定位环境与约束缺口并修复。
- 评估环境要预先规定允许范围，管住外部副作用。工具轨迹和真实状态让团队有机会识别未在最终回复中体现的动作。

## 实践

为授权的测试环境写只读路径、禁止真实副作用的策略和人工告警。发现异常后将证据与补上的门禁一起做回归。
