# 用 HTTP 内容协商给代理交付正文

- 整理时间 2026-12-18
- 模块 [03 上下文、压缩与持久记忆](README.md)
- 原文 [Making Agent-Friendly Pages with Content Negotiation](https://vercel.com/blog/making-agent-friendly-pages-with-content-negotiation)

## 核心内容

- Vercel 示例使用 Accept 请求头以同一 URL 提供浏览器 HTML 与机器友好的 Markdown。服务端应正确设置响应内容类型和缓存变体。
- Markdown 路径可以减少导航、脚本和样式带来的噪声，正文及链接仍需完整。该方法比让每个客户端自行抓取并清理更易保持一致。

## 实践

为一个页面同时发送 HTML 和 Markdown 请求，检查 Vary、缓存和正文是否互相串掉。
