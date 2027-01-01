# 2.2 独立练习：浏览器进程、渲染与 HTTP 缓存

> 建议节奏：**先读原理 → 跑配套实验 → 遮住参考实现独立写代码与做 DevTools 取证 → 再展开参考核对思路**。

本组 9 个练习都包含起始/故障代码片段、明确的 DevTools 验证路径、可复现的排错场景以及折叠式参考解析。涉及 `2.2.4`、`2.2.6`、`2.2.8`、`2.2.9` 时，请先启动本地实验服务：

```bash
node learning/2-examples/02-javascript-browser/2.2-browser-internals/server.mjs
```

| 编号 | 独立练习 | 核心实操能力 |
| --- | --- | --- |
| 2.2.1 | [浏览器多进程：页面、渲染器与 GPU 的职责](./2.2.1.gpu.md) | 区分硬件并发提示与真实进程拓扑；按现象锁定故障进程与排查面板 |
| 2.2.2 | [渲染流水线：从 DOM/CSSOM 到布局、绘制与合成](./2.2.2.item-2-2-2.md) | 对照宽度/颜色/`transform`/`display:none` 触发的流水线阶段并用 DevTools 验证 |
| 2.2.3 | [布局与绘制失效：避免交错读写造成布局抖动](./2.2.3.reflow-repaint.md) | 改写交错读写循环为批量读后写，并用 Performance 定位 `Forced reflow` |
| 2.2.4 | [关键渲染路径：先交付可见内容，再安排非关键资源](./2.2.4.critical-rendering-path.md) | 拆解首屏阻塞链，修复阻塞脚本/图片缺失尺寸，避免把关键 CSS 全量异步导致 FOUC |
| 2.2.5 | [合成与 will-change：提示不是 GPU 加速开关](./2.2.5.will-change.md) | 清理全列表常驻 `will-change`，按交互生命周期动态设置/释放，兼顾 `prefers-reduced-motion` |
| 2.2.6 | [async 与 defer：下载并行，执行时机不同](./2.2.6.async.md) | 复现 `async` 依赖竞态，用 `defer` 或 ES Module `import` 彻底修复 |
| 2.2.7 | [资源提示：preload、prefetch 与 preconnect 的边界](./2.2.7.link-rel-preload.md) | 修复 `preload` 与消费方 URL/`as`/`crossorigin` 不匹配导致的重复下载并清除无用提示 |
| 2.2.8 | [HTTP 缓存：新鲜度、验证器与 304](./2.2.8.item-2-2-8.md) | 用服务端点区分 `max-age` 强缓存与 `ETag`/`304` 协商缓存，修复随机参数破坏缓存 |
| 2.2.9 | [Service Worker：作用域、生命周期与离线回退](./2.2.9.service-worker-pwa.md) | 实现受控作用域的 Network-First 离线回退，解决首次注册未等待 `controller` 的竞态 |

[本章理论笔记](../../../1-notes/02-javascript-browser/2.2-browser-internals/README.md) · [配套实验说明](../../../2-examples/02-javascript-browser/2.2-browser-internals/README.md)
