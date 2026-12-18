# 用 WebRTC 支撑语音代理的双向流

- 整理时间 2026-12-18
- 模块 [09 动手搭建与对照实现](README.md)
- 原文 [AWS Bedrock AgentCore with WebRTC Support](https://aws.amazon.com/about-aws/whats-new/2026/03/amazon-bedrock-webrtc/)

## 核心内容

- AWS 公告在 Bedrock AgentCore Runtime 的 WebSocket 之外增加 WebRTC 双向流，覆盖浏览器和移动端低时延交互。
- 会话持续期间客户端与运行时都可收发流。实例场景关注端到端延迟和实时交互。

## 实践

用短语音会话测延迟、会话超时和异常重连。区域、SDK 和服务能力以公告对应的产品说明为准。
