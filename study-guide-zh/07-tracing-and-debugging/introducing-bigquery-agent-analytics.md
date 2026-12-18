# 在 BigQuery 分析代理的交互和执行事件

- 整理时间 2026-12-18
- 模块 [07 追踪、调试与故障归因](README.md)
- 原文 [Introducing BigQuery Agent Analytics](https://cloud.google.com/blog/products/data-analytics/introducing-bigquery-agent-analytics/)

## 核心内容

- Google ADK 插件把交互、工具步骤、错误和反馈作为可分析事件送进 BigQuery。团队可找常见请求与出错路径。
- 统一事件格式使分析可跨运行比较，接入时应处理脱敏、数据保留、身份和应用版本。

## 实践

建立查询统计工具错误率、任务成功和延迟分位数，使用相同 trace ID 回查样本。

## 原文图表

![代理事件分析示例](https://storage.googleapis.com/gweb-cloudblog-publish/images/image1_9CwMEjP.max-1900x1900.png)

图源 [原图](https://storage.googleapis.com/gweb-cloudblog-publish/images/image1_9CwMEjP.max-1900x1900.png) · [原文](https://cloud.google.com/blog/products/data-analytics/introducing-bigquery-agent-analytics)
