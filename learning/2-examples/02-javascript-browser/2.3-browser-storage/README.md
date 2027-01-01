# 2.3 浏览器存储代码示例

> 前置：阶段 1 原生 DOM、事件、异步与错误处理。先理解用途与边界，再按示例观察并完成对应独立练习。

推荐顺序：Web Storage → Cookie 属性与脚本可见性 → IndexedDB 事务 → 综合选型决策。

- [2.3.1 localStorage / sessionStorage：作用域、序列化与失败](./2.3.1.localstorage-demo.html)
- [2.3.2 Cookie：传输属性、脚本可见性与认证边界](./2.3.2.cookie-demo.html)
- [2.3.3 IndexedDB：对象仓库、事务与失败恢复](./2.3.3.indexeddb-demo.html)
- [2.3.4 浏览器存储选型：按数据与访问需求选择](./2.3.4.item-2-3-4-demo.html)

## 运行方式

在仓库根目录启动本组教学服务（仅监听本机 `127.0.0.1:4193`）：

```bash
node learning/2-examples/02-javascript-browser/2.3-browser-storage/server.mjs
```

随后在浏览器打开 `http://127.0.0.1:4193/learning/2-examples/02-javascript-browser/2.3-browser-storage/2.3.1.localstorage-demo.html` 或其他示例页。

- `2.3.2` Cookie 示例依赖此服务提供的 `/storage-api/cookies` 回显接口；其余示例也可用任意本地 HTTP 静态服务打开。
- 所有测试键与数据库均使用 `stage2` 前缀命名，可一键清理而不影响同源其他数据。
