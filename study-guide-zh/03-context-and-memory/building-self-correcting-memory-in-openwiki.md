# 给长期记忆增添主张与证据的更新机制

- 整理时间 2026-12-18
- 模块 [03 上下文、压缩与持久记忆](README.md)
- 原文 [Building Self-Correcting Memory in OpenWiki](https://www.langchain.com/blog/self-correcting-memory-openwiki)

## 核心内容

- OpenWiki 将可核验主张和支持证据关联。底层来源变化时，系统可判断某段知识需要更新、撤回或保留，并生成可追查记录。
- 文章讨论保留一条事实的理由、变更来源如何触发纠正，以及如何评价系统能否忘掉旧信息。

## 实践

创建一条由两个来源支持的主张。更改其中一个来源，观察是重验、冲突标注还是撤回，并检查对相关条目的影响。

## 原文图表

![OpenWiki 按证据更新记忆](https://cdn.prod.website-files.com/65c81e88c254bb0f97633a71/6a8d2673c6b2e1d98b95d5ac_openwiki-memory.png)

图源 [原图](https://cdn.prod.website-files.com/65c81e88c254bb0f97633a71/6a8d2673c6b2e1d98b95d5ac_openwiki-memory.png) · [原文](https://www.langchain.com/blog/self-correcting-memory-openwiki)
