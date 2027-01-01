# 阶段 2 代码示例与交互实验

[阶段 2 理论笔记](../../1-notes/02-javascript-browser/README.md) · [独立练习](../../3-exercises/02-javascript-browser/README.md) · [综合实践](../../4-practice/02-javascript-browser/README.md)

本阶段包含 33 个零第三方依赖的浏览器可运行实验页面，覆盖语言底层机制、渲染与缓存、本地存储及常用 Web API。

## 章节目录

| 章节 | 数量 | 核心实验内容 | 推荐体验顺序 |
| --- | ---: | --- | --- |
| [2.1 JavaScript 进阶实验](./2.1-js-advanced/README.md) | 11 | 严格模式、调用栈、原型链、`this`、事件循环、克隆、防抖节流与清理 | `2.1.9 → 2.1.3 → 2.1.1 → 2.1.2 → 2.1.4 → 2.1.5 → 2.1.6 → 2.1.10 → 2.1.11`（`2.1.7`、`2.1.8` 按需体验） |
| [2.2 浏览器机制实验](./2.2-browser-internals/README.md) | 9 | 多进程、渲染流水线、布局抖动、延迟脚本、HTTP `200`/`304` 缓存与独立作用域 Service Worker | `2.2.1 → 2.2.2 → 2.2.3 → 2.2.6 → 2.2.4 → 2.2.7 → 2.2.8`（`2.2.5` 结合回读，`2.2.9` 选修） |
| [2.3 浏览器存储实验](./2.3-browser-storage/README.md) | 4 | Web Storage 容错、`HttpOnly` Cookie 回显、IndexedDB 事务与选型对照 | `2.3.1 → 2.3.2 → 2.3.3 → 2.3.4` |
| [2.4 Web API 实验](./2.4-web-apis/README.md) | 9 | 三类 Observer、History API、File API、模块 Web Worker 及权限类 API 边界 | 先看 `2.4.7` 与 `2.4.1`–`2.4.3`，再按需体验 `2.4.6`/`2.4.8` 与权限类实验 |

## 本地服务启动方式

不要通过 `file://` 双击打开实验页——浏览器会拦截 ES Modules、Web Worker、Service Worker 与安全上下文 API。请在仓库根目录按对应章节启动本地 HTTP 服务（均仅监听本机 `127.0.0.1`）：

| 实验范围 | 启动命令 | 默认地址 |
| --- | --- | --- |
| `2.1` 静态交互实验（或任意普通实验页） | `python3 -m http.server 4191 --bind 127.0.0.1` | `http://127.0.0.1:4191/` |
| `2.2` 延迟资源 / HTTP 缓存 / Service Worker | `node learning/2-examples/02-javascript-browser/2.2-browser-internals/server.mjs` | `http://127.0.0.1:4192/` |
| `2.3` Cookie 回显 / `2.4` Web API 实验 | `node learning/2-examples/02-javascript-browser/2.3-browser-storage/server.mjs` | `http://127.0.0.1:4193/` |
| 阶段 2 综合实践（阅读队列与草稿） | `node learning/4-practice/02-javascript-browser/server.mjs` | `http://127.0.0.1:4190/` |

> **提示**：
> - `2.4.4`（定位）、`2.4.5`（剪贴板）与 `2.4.9`（通知）涉及浏览器安全上下文与系统权限，请在真实浏览器标签页中通过 `http://127.0.0.1` 或 `https://` 交互体验，并测试拒绝权限时的回退行为。
> - `2.2` 的渲染与缓存实验建议同时打开 DevTools 的 **Network**、**Performance** 与 **Application** 面板对照观察。
