# 2.2 浏览器机制实验

## 启动方式

在仓库根目录运行本地零依赖教学服务：

```bash
node learning/2-examples/02-javascript-browser/2.2-browser-internals/server.mjs
```

- 默认仅监听 `http://127.0.0.1:4192/`（可通过环境变量 `BROWSER_LAB_PORT` 修改端口）。
- 脚本可控延迟（`2.2.4` / `2.2.6`）、HTTP 缓存与 `304` 统计端点（`2.2.8`）以及 Service Worker 安全上下文（`2.2.9`）均依赖本服务，`file://` 协议不能替代。

## 实验目录

- [2.2.1 浏览器多进程：页面、渲染器与 GPU 的职责](./2.2.1.gpu-demo.html)
- [2.2.2 渲染流水线：从 DOM/CSSOM 到布局、绘制与合成](./2.2.2.item-2-2-2-demo.html)
- [2.2.3 布局与绘制失效：避免交错读写造成布局抖动](./2.2.3.reflow-repaint-demo.html)
- [2.2.4 关键渲染路径：先交付可见内容，再安排非关键资源](./2.2.4.critical-rendering-path-demo.html)
- [2.2.5 合成与 will-change：提示不是 GPU 加速开关](./2.2.5.will-change-demo.html)
- [2.2.6 async 与 defer：下载并行，执行时机不同](./2.2.6.async-demo.html)
- [2.2.7 资源提示：preload、prefetch 与 preconnect 的边界](./2.2.7.link-rel-preload-demo.html)
- [2.2.8 HTTP 缓存：新鲜度、验证器与 304](./2.2.8.item-2-2-8-demo.html)
- [2.2.9 Service Worker：作用域、生命周期与离线回退](./2.2.9.service-worker-pwa-demo.html)

## 实验边界说明

- **不伪造内部指标**：页面仅输出真实可测的浏览器 API、几何数值和脚本日志；进程拓扑、图层显存和布局次数需配合浏览器任务管理器、DevTools **Layers** 与 **Performance** 面板人工记录。
- **确定性本地缓存**：`2.2.8` 通过本地服务端点记录真实 `200`/`304` 状态序列，不模拟公网 CDN。
- **最小范围 SW**：`2.2.9` 仅在当前 `2.2-browser-internals/` 目录注册并只拦截 `sw-sample.json`，实验完毕点击清理即可卸载注册并删除命名缓存，不影响仓库其他页面。

## 自动化验证复跑

先启动 `server.mjs`，再在另一终端指定 `PLAYWRIGHT_MODULE` 运行本目录的 `verify.mjs`：

```bash
PLAYWRIGHT_MODULE=/path/to/playwright-core/index.mjs \
  node learning/2-examples/02-javascript-browser/2.2-browser-internals/verify.mjs
```

验证报告会写入 `docs/audits/stage-2-browser-runtime.json`。

[本章理论笔记](../../../1-notes/02-javascript-browser/2.2-browser-internals/README.md) · [独立练习](../../../3-exercises/02-javascript-browser/2.2-browser-internals/README.md)
