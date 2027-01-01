# 2.3 浏览器存储

[知识地图：2.3 浏览器存储](../../../../knowledge-map/01-foundation-stages-0-2.md#23-浏览器存储) · [代码示例](../../../2-examples/02-javascript-browser/2.3-browser-storage/README.md) · [独立练习](../../../3-exercises/02-javascript-browser/2.3-browser-storage/README.md)

## 前置与目标

- **前置**：阶段 0 的同源策略与 HTTP 请求头；阶段 1 的原生 DOM、JSON、异步与错误处理。无需先学 Vue/Nuxt。
- **目标**：能准确区分 Web Storage、Cookie、IndexedDB 与内存/URL 的作用域、安全边界和性能代价，并能写出带协议校验、事务回滚和失败回退的存取逻辑。

## 推荐学习顺序

1. [`2.3.1` localStorage / sessionStorage](./2.3.1.localstorage.md) — 先掌握最常用的同步键值存储及其共享/失效边界
2. [`2.3.2` Cookie](./2.3.2.cookie.md) — 再理解浏览器自动随请求携带的 Cookie 协议与安全属性
3. [`2.3.3` IndexedDB](./2.3.3.indexeddb.md) — 进阶学习异步结构化本地数据库、版本迁移与事务生命周期
4. [`2.3.4` 浏览器存储选型](./2.3.4.item-2-3-4.md) — 用 7 维对照表串起全章，按业务需求做架构取舍
