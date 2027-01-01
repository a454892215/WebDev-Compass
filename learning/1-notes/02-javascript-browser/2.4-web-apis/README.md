# 2.4 Web API：路由基础与按需选学

[知识地图：2.4 Web API](../../../../knowledge-map/01-foundation-stages-0-2.md#24-web-api路由基础与按需选学) · [代码示例](../../../2-examples/02-javascript-browser/2.4-web-apis/README.md) · [独立练习](../../../3-exercises/02-javascript-browser/2.4-web-apis/README.md)

## 前置与目标

- **前置**：阶段 1 原生 DOM、事件、异步与错误处理，以及 `2.1` 的事件循环与资源清理。无需先学 Vue/Nuxt。
- **目标**：掌握前端路由核心 `History API` 与三大 DOM 观察者（`Intersection` / `Resize` / `Mutation`），理解权限类 API 的统一安全心智模型，并能在需要时正确接入文件读取与 Web Worker。

## 推荐学习顺序

1. **主线必修（路由与观察者）**：
   - [`2.4.7` History API](./2.4.7.history-api.md) — SPA 路由底座，后续 Vue Router 的直接前置
   - [`2.4.1` IntersectionObserver](./2.4.1.intersection-observer.md) — 懒加载与无限滚动
   - [`2.4.2` ResizeObserver](./2.4.2.resize-observer.md) — 组件级尺寸观测与反馈环规避
   - [`2.4.3` MutationObserver](./2.4.3.mutation-observer.md) — 第三方 DOM 监控边界与微任务批处理
2. **数据与后台计算（按场景选学）**：
   - [`2.4.6` File API](./2.4.6.file-api.md) — 本地文件安全读取与竞态防护
   - [`2.4.8` Web Worker](./2.4.8.web-workers.md) — 独立线程消息协议与错误/终止管理
3. **权限敏感类能力（按业务需求选学）**：
   - [`2.4.4` Geolocation API](./2.4.4.geolocation-api.md) · [`2.4.5` Clipboard API](./2.4.5.clipboard-api.md) · [`2.4.9` Notification API](./2.4.9.notification-api.md) — 共享“安全上下文 + 用户主动激活 + 权限状态机 + 优雅回退”心智模型
