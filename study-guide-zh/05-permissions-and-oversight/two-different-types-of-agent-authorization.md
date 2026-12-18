# 区分代理自身和代表用户的两种身份

- 整理时间 2026-12-18
- 模块 [05 权限、隔离与人工审批](README.md)
- 原文 [Two Different Types of Agent Authorization](https://blog.langchain.com/two-different-types-of-agent-authorization/)
- 阅读入口 [原站当前页面](https://www.langchain.com/blog/two-different-types-of-agent-authorization)

## 核心内容

- 文章区分使用代理自己的凭据完成后台职责，以及代表发起者执行并沿用其资源权限。二者适合不同工作流和撤销方式。
- 共享服务工具与用户私有数据可以共存，关键是每次调用都能还原实际使用的身份、数据范围和责任。

## 实践

为各工具标记主体、账户归属、访问范围和审计对象。用两个用户验证同一代理不会交叉使用凭据。

## 原文图表

![使用代理或用户身份的方式](https://cdn.prod.website-files.com/65c81e88c254bb0f97633a71/69cb92bfcc1b0764b5d20114_Fleet-agent-identity.png)

图源 [原图](https://cdn.prod.website-files.com/65c81e88c254bb0f97633a71/69cb92bfcc1b0764b5d20114_Fleet-agent-identity.png) · [原文](https://www.langchain.com/blog/two-different-types-of-agent-authorization)
