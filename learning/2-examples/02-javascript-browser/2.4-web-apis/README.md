# 2.4 Web API 代码示例

> 前置：阶段 1 原生 DOM、事件、异步与错误处理。先掌握 `Observer` 与 `History API`，再按业务需求选学权限类、文件与 Worker 示例。

推荐顺序：Intersection / Resize / Mutation Observer → History API → File API / Web Worker → Geolocation / Clipboard / Notification。

- [2.4.1 IntersectionObserver：按交叉状态触发工作](./2.4.1.intersection-observer-demo.html)
- [2.4.2 ResizeObserver：组件尺寸变化与反馈环](./2.4.2.resize-observer-demo.html)
- [2.4.3 MutationObserver：观察 DOM 变化而非业务状态](./2.4.3.mutation-observer-demo.html)
- [2.4.4 Geolocation：安全上下文、授权与失败体验](./2.4.4.geolocation-api-demo.html)
- [2.4.5 Clipboard：用户动作、权限与拒绝回退](./2.4.5.clipboard-api-demo.html)
- [2.4.6 File API：用户提供文件、异步读取与安全展示](./2.4.6.file-api-demo.html)
- [2.4.7 History API：URL、状态、后退与刷新](./2.4.7.history-api-demo.html)
- [2.4.8 Web Worker：消息、计算与终止](./2.4.8.web-workers-demo.html)
- [2.4.9 Notification：权限与站内提示的边界](./2.4.9.notification-api-demo.html)

## 运行方式

在仓库根目录启动本地 HTTP 服务（Web Worker 模块加载和部分安全上下文 API 需要通过 `http://127.0.0.1` 访问，不能直接 `file://` 双击打开）：

```bash
node learning/2-examples/02-javascript-browser/2.3-browser-storage/server.mjs
```

随后访问 `http://127.0.0.1:4193/learning/2-examples/02-javascript-browser/2.4-web-apis/2.4.1.intersection-observer-demo.html` 等页面（也可以使用任意本地静态 HTTP 服务）。
