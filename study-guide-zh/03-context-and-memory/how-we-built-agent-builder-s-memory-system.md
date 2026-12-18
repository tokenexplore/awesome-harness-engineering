# 用文件呈现和编辑长期记忆

- 整理时间 2026-12-18
- 模块 [03 上下文、压缩与持久记忆](README.md)
- 原文 [How We Built Agent Builder's Memory System](https://blog.langchain.com/how-we-built-agent-builders-memory-system/)
- 阅读入口 [原站当前页面](https://www.langchain.com/blog/how-we-built-agent-builders-memory-system)

## 核心内容

- LangSmith Agent Builder 把记忆作为文件系统中的可见信息。代理可以用熟悉的读、搜索和编辑操作，随用户反馈形成可复用偏好。
- 文章用项目例子追踪一条偏好如何写入和继续使用。文件让用户检查和纠正内容，也适合分结构按需读取。

## 实践

准备一个偏好修订场景，验证文件记录有来源，后续会话读取最新版，并可由用户主动删除。

## 原文图表

![将记忆表示为文件](https://cdn.prod.website-files.com/65c81e88c254bb0f97633a71/69cba9d4e7ec0692a2d08ad1_69698d2c37516885f77e0a69_Memory-Filesystem.png)

图源 [原图](https://cdn.prod.website-files.com/65c81e88c254bb0f97633a71/69cba9d4e7ec0692a2d08ad1_69698d2c37516885f77e0a69_Memory-Filesystem.png) · [原文](https://www.langchain.com/blog/how-we-built-agent-builders-memory-system)
