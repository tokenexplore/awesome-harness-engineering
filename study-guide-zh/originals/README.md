# 原文归档

从[学习索引](../site/index.html)按模块或关键词找到中文详读。每篇详读同时链接这里的可读归档和发布者在线原文。

- `<文章 ID>/source.html` 保存可离线浏览的正文、标题层级、引用、代码和表格。发布页的脚本与导航在阅读视图中省去。
- `<文章 ID>/download.html.gz` 保留下载时的 HTML 响应。依赖浏览器渲染的 GitHub 治理指南保留渲染后的正文 DOM。
- `<文章 ID>/download.pdf` 保存 PDF 原件，阅读页同时提供提取的文本。
- `<文章 ID>/metadata.json` 关联原始 URL、当前入口、归档日期、中文页面和图源。
- `media/` 中的图保留发布者图像，中文页可离线显示，图注链接到发布者原图。

[来源状态页](../site/sources.html)记录三次访问失败、迁移与版本变化。安全事件报道的本地摘录以公开概述和防御性内容为主。文献与仓库按摘要和项目简介索引。

## 更新步骤

更新归档的 `source.html` 与 `metadata.json`，并编辑 `../scripts/editorial/` 中的对应模块数据。在仓库根目录运行 `uv run study-guide-zh/scripts/build_site.py` 重建中文详读、模块索引和全文搜索。直接用浏览器打开 `../site/index.html` 即可阅读，无需启动服务器。
