# 2.2 浏览器进程、渲染与 HTTP 缓存

> **前置知识**：阶段 1 的 HTML/DOM、CSS 盒模型与布局、Fetch/Promise 与 ES Module；建议先看 `2.1` 事件循环，以便理解脚本执行与渲染帧之间的交替节奏。

## 本章目标

学完本章后，你应该能够：

1. **定位问题归属**：根据现象（输入卡顿、页面白屏、标签崩溃、网络慢）区分浏览器进程、渲染主线程、合成线程、网络进程与 GPU 进程，并打开对应的 DevTools 面板取证。
2. **解释从代码到像素的路径**：说清 DOM/CSSOM、Style、Layout、Paint、Composite 的先后关系，识别常见 CSS 属性与布局读取 API 触发的阶段，避免布局抖动与滥用 `will-change`。
3. **控制加载与渲染顺序**：合理选择 `defer`、`async`、`type="module"`，辨别阻塞关键渲染路径的资源，正确使用 `preload` / `prefetch` / `preconnect`。
4. **读懂缓存与离线回退**：借助响应头与服务器/网络证据判断 HTTP 新鲜度复用与 `304` 条件验证，理解 Service Worker 的作用域、生命周期与离线缓存策略。

## 推荐学习顺序

```text
2.2.1 多进程职责 ──▶ 2.2.2 渲染流水线 ──▶ 2.2.3 布局抖动与批量读写
                                                │
2.2.6 async/defer/module ──▶ 2.2.4 关键渲染路径 ──▶ 2.2.7 资源提示
                                                │
2.2.8 HTTP 缓存与 304 ──▶ 2.2.9 Service Worker（选修深化）
```

> `2.2.5 合成与 will-change` 建议结合 `2.2.2`–`2.2.3` 与 DevTools Performance/Layers 面板回读；`2.2.9 Service Worker` 属于离线增强能力，不作为进入 Vue 3 / Nuxt 主线的前置。

## 本章目录

| 编号 | 理论笔记 | 核心问题 | 配套实验 | 独立练习 |
| --- | --- | --- | --- | --- |
| 2.2.1 | [浏览器多进程：页面、渲染器与 GPU 的职责](./2.2.1.gpu.md) | 卡顿/崩溃时先怀疑哪个进程或线程？ | [实验](../../../2-examples/02-javascript-browser/2.2-browser-internals/2.2.1.gpu-demo.html) | [练习](../../../3-exercises/02-javascript-browser/2.2-browser-internals/2.2.1.gpu.md) |
| 2.2.2 | [渲染流水线：从 DOM/CSSOM 到布局、绘制与合成](./2.2.2.item-2-2-2.md) | 改完 DOM 后，浏览器怎么把它变成像素？ | [实验](../../../2-examples/02-javascript-browser/2.2-browser-internals/2.2.2.item-2-2-2-demo.html) | [练习](../../../3-exercises/02-javascript-browser/2.2-browser-internals/2.2.2.item-2-2-2.md) |
| 2.2.3 | [布局与绘制失效：避免交错读写造成布局抖动](./2.2.3.reflow-repaint.md) | 为什么循环里“写样式再读宽度”会卡顿？ | [实验](../../../2-examples/02-javascript-browser/2.2-browser-internals/2.2.3.reflow-repaint-demo.html) | [练习](../../../3-exercises/02-javascript-browser/2.2-browser-internals/2.2.3.reflow-repaint.md) |
| 2.2.4 | [关键渲染路径：先交付可见内容，再安排非关键资源](./2.2.4.critical-rendering-path.md) | 哪些 CSS/JS 会拖慢首屏（FCP/LCP）？ | [实验](../../../2-examples/02-javascript-browser/2.2-browser-internals/2.2.4.critical-rendering-path-demo.html) | [练习](../../../3-exercises/02-javascript-browser/2.2-browser-internals/2.2.4.critical-rendering-path.md) |
| 2.2.5 | [合成与 will-change：提示不是 GPU 加速开关](./2.2.5.will-change.md) | 滥用 `will-change` 为什么反而拖垮内存和定位？ | [实验](../../../2-examples/02-javascript-browser/2.2-browser-internals/2.2.5.will-change-demo.html) | [练习](../../../3-exercises/02-javascript-browser/2.2-browser-internals/2.2.5.will-change.md) |
| 2.2.6 | [async 与 defer：下载并行，执行时机不同](./2.2.6.async.md) | 同步脚本、`async`、`defer`、`module` 怎么选？ | [实验](../../../2-examples/02-javascript-browser/2.2-browser-internals/2.2.6.async-demo.html) | [练习](../../../3-exercises/02-javascript-browser/2.2-browser-internals/2.2.6.async.md) |
| 2.2.7 | [资源提示：preload、prefetch 与 preconnect 的边界](./2.2.7.link-rel-preload.md) | 什么时候提前拉资源，什么时候反而抢带宽？ | [实验](../../../2-examples/02-javascript-browser/2.2-browser-internals/2.2.7.link-rel-preload-demo.html) | [练习](../../../3-exercises/02-javascript-browser/2.2-browser-internals/2.2.7.link-rel-preload.md) |
| 2.2.8 | [HTTP 缓存：新鲜度、验证器与 304](./2.2.8.item-2-2-8.md) | 命中缓存和 `304` 验证到底发生了什么？ | [实验](../../../2-examples/02-javascript-browser/2.2-browser-internals/2.2.8.item-2-2-8-demo.html) | [练习](../../../3-exercises/02-javascript-browser/2.2-browser-internals/2.2.8.item-2-2-8.md) |
| 2.2.9 | [Service Worker：作用域、生命周期与离线回退](./2.2.9.service-worker-pwa.md) | 离线代理如何接管请求与安全升级版本？ | [实验](../../../2-examples/02-javascript-browser/2.2-browser-internals/2.2.9.service-worker-pwa-demo.html) | [练习](../../../3-exercises/02-javascript-browser/2.2-browser-internals/2.2.9.service-worker-pwa.md) |

## 实验与观察说明

- 本章实验需要通过本地教学服务运行（支持延迟脚本、关键路径对照、真实 `200`/`304` 缓存与 Service Worker），详见 [实验运行方法](../../../2-examples/02-javascript-browser/2.2-browser-internals/README.md)。
- 页面内 JavaScript 只展示浏览器实际暴露的 API、几何读数和脚本日志；进程列表、图层显存与完整渲染帧耗时需在浏览器任务管理器、DevTools Performance / Layers / Network 中人工观察。

[实验运行方法](../../../2-examples/02-javascript-browser/2.2-browser-internals/README.md) · [独立练习总览](../../../3-exercises/02-javascript-browser/2.2-browser-internals/README.md)
