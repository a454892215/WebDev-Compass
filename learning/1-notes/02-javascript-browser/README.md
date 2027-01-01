# 阶段 2：JavaScript 异步、浏览器渲染与存储

[返回笔记目录](../README.md) · [知识地图](../../../knowledge-map/01-foundation-stages-0-2.md#阶段-2javascript-异步浏览器渲染与存储) · [配套实验](../../2-examples/02-javascript-browser/README.md) · [综合实践](../../4-practice/02-javascript-browser/README.md)

## 学习前置与目标

- **前置**：阶段 1 的对象/函数、ES Modules、DOM 事件、Promise/Fetch 与 CSS 布局；无需先学 Vue 3 或 Nuxt。
- **目标**：能够追踪调用栈与事件循环，解释浏览器渲染流水线与 HTTP 缓存机制，按数据与安全边界选择本地存储，利用 History API 恢复 URL 状态，并为定时器、请求、Observer 与 Worker 建立显式生命周期清理意识。

## 章节总览

| 章节 | 知识点 | 核心产出 |
| --- | ---: | --- |
| [2.1 JavaScript 进阶](./2.1-js-advanced/README.md) | 11 | 预测调用栈/微任务顺序，处理对象复制与回调，装配并释放页面资源 |
| [2.2 浏览器进程、渲染与 HTTP 缓存](./2.2-browser-internals/README.md) | 9 | 定位进程/渲染阶段，用真实延迟脚本、条件请求与离线实验区分机制 |
| [2.3 浏览器存储](./2.3-browser-storage/README.md) | 4 | 按数据与信任边界选型存储，等待 IndexedDB 事务提交并处理失败回退 |
| [2.4 Web API：路由基础与按需选学](./2.4-web-apis/README.md) | 9 | 掌握 History 路由底座、三大 DOM Observer 与 Worker 清理，理解权限类 API 边界 |

## 推荐阅读顺序

知识地图编号是稳定索引，实际学习建议按前置依赖推进：

```text
第 1 步 · 2.1 JavaScript 进阶（主线 9 篇）
2.1.9 严格模式 ──▶ 2.1.3 调用栈 ──▶ 2.1.1 原型链 ──▶ 2.1.2 this
       │
       ▼
2.1.4 事件循环 ──▶ 2.1.5 克隆边界 ──▶ 2.1.6 防抖节流 ──▶ 2.1.10 生命周期与清理 ──▶ 2.1.11 移动端对照
（选读 / 按需回读：2.1.7 柯里化与函数组合、2.1.8 模块化演进）

第 2 步 · 2.2 浏览器原理与缓存
2.2.1 多进程 ──▶ 2.2.2 渲染流水线 ──▶ 2.2.3 布局抖动 ──▶ 2.2.6 async/defer ──▶ 2.2.4 关键渲染路径 ──▶ 2.2.7 资源提示 ──▶ 2.2.8 HTTP 缓存
（结合回读：2.2.5 合成与 will-change；选修深化：2.2.9 Service Worker）

第 3 步 · 2.3 浏览器存储
2.3.1 localStorage/sessionStorage ──▶ 2.3.2 Cookie ──▶ 2.3.3 IndexedDB ──▶ 2.3.4 存储选型

第 4 步 · 2.4 Web API
主线必修：2.4.7 History API ──▶ 2.4.1 IntersectionObserver ──▶ 2.4.2 ResizeObserver ──▶ 2.4.3 MutationObserver
按需选学：2.4.6 File API · 2.4.8 Web Worker · 2.4.4 Geolocation · 2.4.5 Clipboard · 2.4.9 Notification
```

## 学习闭环

1. **先预测再运行**：每篇先读最小代码片段并在脑中预测结果，再打开 [阶段 2 交互实验](../../2-examples/02-javascript-browser/README.md) 核对。
2. **动手改错复盘**：通过 [阶段 2 独立练习](../../3-exercises/02-javascript-browser/README.md) 修改输入或注入故障，验证边界与错误处理。
3. **综合串联收官**：运行并剖析综合实践项目 [阅读队列与草稿](../../4-practice/02-javascript-browser/README.md)，按需完成 [33 项逐点综合任务](../../4-practice/02-javascript-browser/tasks.md)。
