# 在 Windows 用系统隔离构建 Codex 沙箱

- 整理时间 2026-12-18
- 模块 [05 权限、隔离与人工审批](README.md)
- 原文 [Building a safe, effective sandbox to enable Codex on Windows](https://openai.com/index/building-codex-windows-sandbox/)

## 核心内容

- OpenAI 介绍如何在原生 Windows 权限机制上构建文件和网络约束。实现讨论安全标识、受限令牌及可写路径配置。
- 文章展示从早期无提权原型到控制更完整的方案，并说明网络阻断、可靠性和用户体验的权衡。

## 实践

在支持平台上验证工作区可写、边界外保护路径不可写、未授权目的地被阻断。以真实系统行为作为通过条件。

## 原文图表

![Windows 最终沙箱架构](https://images.ctfassets.net/kftzwdyauwt9/d2zAquU2z95UFB0cqNgCs/4a45909b0c9c3e8d44fc416b2da8050c/Diagram7-12column-desktop-light.svg?w=3840&q=90)

图源 [原图](https://images.ctfassets.net/kftzwdyauwt9/d2zAquU2z95UFB0cqNgCs/4a45909b0c9c3e8d44fc416b2da8050c/Diagram7-12column-desktop-light.svg?w=3840&q=90) · [原文](https://openai.com/index/building-codex-windows-sandbox/)
