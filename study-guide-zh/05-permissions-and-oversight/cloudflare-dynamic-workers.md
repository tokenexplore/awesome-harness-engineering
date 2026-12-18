# 用轻量隔离运行代理生成的短脚本

- 整理时间 2026-12-18
- 模块 [05 权限、隔离与人工审批](README.md)
- 原文 [Cloudflare Dynamic Workers](https://blog.cloudflare.com/dynamic-workers/)

## 核心内容

- Cloudflare 用动态 Worker 运行模型生成的 JavaScript，通过类型化工具、HTTP 过滤和凭据注入访问外部能力。
- 轻量实例适用于高频短任务。文章给出的性能比较基于特定运行条件，接口受 JavaScript 和平台能力约束。

## 实践

分别测启动和脚本执行耗时，验证允许的目标可达、其他目的地被拒绝，以及凭据不会进入模型输入。

## 原文图表

![动态 Worker 的执行架构](https://blog.cloudflare.com/_image?href=https%3A%2F%2Fblog.cloudflare.com%2F_emdash%2Fapi%2Fmedia%2Ffile%2F01KW49DWD65VNGWK5G3D9QV91H.png&w=1999&h=1125&f=webp&fit=cover&position=center)

图源 [原图](https://blog.cloudflare.com/_image?href=https%3A%2F%2Fblog.cloudflare.com%2F_emdash%2Fapi%2Fmedia%2Ffile%2F01KW49DWD65VNGWK5G3D9QV91H.png&w=1999&h=1125&f=webp&fit=cover&position=center) · [原文](https://blog.cloudflare.com/dynamic-workers/)
