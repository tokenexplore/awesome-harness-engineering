# 把四种循环放在各自的时间尺度上

- 整理时间 2026-12-18
- 模块 [02 循环、停止条件与任务规划](README.md)
- 原文 [The Art of Loop Engineering](https://www.langchain.com/blog/the-art-of-loop-engineering)

## 核心内容

- 文章逐步搭建工具动作循环、结果验证循环、事件驱动循环，以及根据运行记录反复提升系统的 hill-climbing 循环。
- 事件让系统在请求外启动，验证给单次执行提供收口依据，长期改进以人类判断、评价和轨迹反馈推动脚手架迭代。

## 实践

为每层写输入信号、停止条件和负责人。把连续重复失败、权限申请及需要业务判断的结果接给人工。

## 原文图表

![单次执行和验证循环](https://cdn.prod.website-files.com/65c81e88c254bb0f97633a71/6ae2624f95697658b1d69ac1_loop-eng-03-verification-loop.png)

图源 [原图](https://cdn.prod.website-files.com/65c81e88c254bb0f97633a71/6ae2624f95697658b1d69ac1_loop-eng-03-verification-loop.png) · [原文](https://www.langchain.com/blog/the-art-of-loop-engineering)
