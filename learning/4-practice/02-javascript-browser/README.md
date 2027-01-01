# 阶段 2 综合实践：阅读队列与草稿

[阶段 2 理论目录](../../1-notes/02-javascript-browser/README.md) · [逐点综合任务](./tasks.md) · [入口页面](./index.html)

> **前置**：阶段 1 的 DOM、事件、ES Modules、Fetch 与表单基础，以及阶段 2 各章核心概念。无需引入 Vue 或 Nuxt。
> **目标**：在一个零第三方依赖的原生 Web 小项目中，把**异步竞态防护、URL/历史状态恢复、本地存储与失败回退、Observer 观察、Web Worker 计算、显式资源清理**串成完整闭环。

## 快速启动

在仓库根目录启动本地只读教学服务：

```bash
node learning/4-practice/02-javascript-browser/server.mjs
```

在浏览器打开 `http://127.0.0.1:4190/`，服务会自动重定向到本项目的 `index.html`。

- 可通过环境变量 `STAGE2_PORT` 修改端口，服务仅监听本机 `127.0.0.1`。
- `/stage2-api/items` 由 `server.mjs` 提供（支持正常、慢响应、HTTP 503、坏 JSON、错误数据结构五种教学场景）；普通静态服务器无法提供该接口。

## 架构与数据流总览

```mermaid
flowchart LR
  HTML["index.html + styles.css<br/>语义骨架 / 无脚本兜底入口"] -->|加载 ES Module| APP["app.mjs<br/>生命周期 mount/dispose · 状态协调"]
  APP -->|GET /stage2-api/items?q=&mode=<br/>AbortController + revision| SRV["server.mjs<br/>只读 fixture API + 静态文件"]
  SRV -->|JSON 列表 / 503 / 延迟| APP
  APP -->|localStorage THEME_KEY| LS["localStorage<br/>深浅主题偏好"]
  APP -->|saveDraft / readDraft / removeDraft<br/>AbortSignal| STG["storage.mjs<br/>IndexedDB 事务封装"]
  STG -->|tx.oncomplete 提交| IDB["IndexedDB<br/>webdev-stage2-reading-v1"]
  APP -->|postMessage({ revision, titles })| WRK["stats-worker.mjs<br/>Unicode 码点统计"]
  WRK -->|postMessage({ revision, count, characters })| APP
  APP -->|observe / disconnect| OBS["Resize / Intersection / Mutation<br/>三个浏览器 Observer"]
```

### 源码职责一览

| 文件 | 职责与核心函数 |
| --- | --- |
| [`index.html`](./index.html) | 语义化表单、状态区（`role="status"` / `aria-busy`）以及无脚本时仍可点击的 `#static-catalog` 资料入口 |
| [`styles.css`](./styles.css) | 基于 CSS 变量的明暗主题令牌（`:root.dark`）、自适应网格、可见焦点样式与窄屏（≤ `30rem`）边距适配 |
| [`app.mjs`](./app.mjs) | 入口编排：`debounce()`、`readURL()`/`writeURL()`、`restoreTheme()`/`setTheme()`、`load()`/`decode()`/`render()`、`draftOperation()` 与 `mount()`/`dispose()` 生命周期 |
| [`storage.mjs`](./storage.mjs) | IndexedDB 封装：`openDatabase()`（处理升级与 `onversionchange`）、`transaction()`（等 `tx.oncomplete` 提交、支持 `AbortSignal` 与 `finally` 关库）、`saveDraft()`/`readDraft()`/`removeDraft()` |
| [`stats-worker.mjs`](./stats-worker.mjs) | 模块型 Web Worker：校验消息字段、按 `[...title].length` 统计 Unicode 码点并回传 `revision` |
| [`server.mjs`](./server.mjs) | 零依赖 Node HTTP 服务：提供 8 条只读 fixture、五种 `mode` 教学响应与静态文件安全校验 |

### 生命周期与清理闭环

```text
页面加载 / 点击「装配视图」 / bfcache 恢复 (pageshow && event.persisted)
  └─▶ mount()
        ├─ 创建本次生命周期对象 life（含统一 AbortController、revision、request）
        ├─ restoreTheme() → readURL() → writeURL(true)（replaceState 规整初始历史条目）
        ├─ bind() 用同一个 events.signal 绑定所有表单、按钮、popstate 与 Worker 监听
        ├─ 启动 ResizeObserver / IntersectionObserver / MutationObserver 与 stats-worker.mjs
        └─ load(life, false) 发起首次只读查询

点击「卸载视图」 / 页面离开或进入 bfcache (pagehide)
  └─▶ dispose()
        ├─ active = undefined（让所有滞后异步回调在 current(life) 处立即失效）
        ├─ life.delayed.cancel() + life.request?.abort() + life.events.abort()
        ├─ 断开 3 个 Observer + life.worker?.terminate()
        └─ 禁用交互控件，保留「装配视图」按钮以支持无泄漏重新装配
```

## 推荐走读路线（从简单到组合）

1. **查询与渲染链路**：先发起一次正常查询，阅读 `index.html` 与 `app.mjs` 中的 `load()`、`decode()`、`render()`；预测 `submit` 事件与微任务的执行顺序，再用 DevTools Network 核对实际请求。
2. **防抖、取消与竞态防护**：在关键词输入框连续打字对比 Enter 直接提交；把接口场景切到「延迟 650ms」并点击「取消请求」或立刻切回「正常」再次提交。体会三层分工：`debounce()` 控制发起时机，`AbortController` 中止在途网络请求，`revision` + `current()` 拦住已解析或迟到的回调。
3. **URL 与浏览器历史**：连续搜索两个关键词，点击浏览器后退、前进并刷新页面。观察 `mount()` 时为什么用 `writeURL(true)`（`replaceState`）规整首条记录，以及 `popstate` 回调里为何传 `load(life, false)` 避免重复 `pushState`。
4. **主题偏好与存储容错**：切换深浅主题后刷新；在 DevTools Application 面板把 `webdev-stage2-theme-v1` 改为非法 JSON 或未知主题值再刷新，确认页面自动回退浅色并提示异常，不阻断队列查询。
5. **IndexedDB 草稿事务**：输入演示笔记（可包含 `<b>` 等字符验证不会当 HTML 解析），依次执行保存、刷新后读取、删除。阅读 `storage.mjs` 理解为什么必须在 `tx.oncomplete` 而非 `request.onsuccess` 时提示已提交，以及为何在 `finally` 中关闭数据库连接。
6. **Observer、Worker 与卸载重装**：调整窗口宽度、滚动到 `#sentinel`、触发查询后观察三个 Observer 与 Worker 读数；再点击「卸载视图」和「装配视图」，确认旧回调、旧请求与旧监听器不会继续修改界面或重复叠加。

走完上述路径后，再按 [逐点综合任务](./tasks.md) 在自己的练习副本中完成逐项剖析与扩展。

## 已实现能力与扩展边界

| 已在参考项目中实现 | 刻意留白 / 归属独立实验或扩展任务 |
| --- | --- |
| 8 条本地只读数据与 5 种 `mode`（正常 / 延迟 / 503 / 坏 JSON / 坏结构） | 真实远程后端、用户登录与多端同步 |
| 可取消防抖、请求中止与 `revision` 竞态保护、URL 查询与历史恢复 | 分页 / 无限加载、通用 SPA 路由框架 |
| 主题 `localStorage` 校验与回退、IndexedDB 单条草稿事务 | Cookie 会话认证、离线队列提交、生产级 PWA |
| 三类 Observer、模块 Worker 码点统计、`mount`/`dispose` 与 bfcache 清理 | Geolocation、Clipboard、File 导入、Notification 系统推送 |

> **教学取舍说明**：8 条标题在真实业务中直接主线程统计即可，这里保留 `stats-worker.mjs` 是为了演示模块 Worker 的消息协议、`revision` 归属校验与 `terminate()` 清理；HTTP 缓存与 Service Worker 分别在 [2.2 浏览器机制实验](../../2-examples/02-javascript-browser/2.2-browser-internals/README.md) 中独立运行，避免污染本项目的常规调试环境。

## 总体验收自查

- [ ] 能讲清 `debounce()`、`AbortController` 与 `revision` 各自的职责边界，慢请求不会覆盖新查询结果。
- [ ] 按 Enter 提交时不会再触发多余的防抖查询；刷新与浏览器前进/后退能恢复一致的 `q` 与 `mode`。
- [ ] 修改 `localStorage` 为坏 JSON 或浏览器禁用存储时，阅读队列仍可正常查询并给出清晰状态反馈。
- [ ] 草稿在 IndexedDB 事务提交后才提示成功，刷新可恢复，删除仅清理本例记录，操作失败时保留当前输入文本。
- [ ] 卸载视图后，延迟定时器、未完成请求、Observer 与 Worker 均不再改写界面；重新装配后功能完整且事件不重复叠加。
- [ ] 列表与草稿内容均通过 `textContent` / `value` 处理，不经 `innerHTML` 执行；390px 移动端与 1440px 桌面视口无横向溢出且键盘焦点清晰可见。
- [ ] 在个人副本中至少完成一项独立扩展（如新增排序、分页哨兵或草稿导入），并记录设计取舍与排错过程。

## 参考规范

- Modern Web Guidance：[Performance](https://developer.chrome.com/docs/modern-web-guidance/guides/performance/performance) · [HTML](https://developer.chrome.com/docs/modern-web-guidance/guides/html/html)
- MDN Web Docs：History API、Web Storage API、IndexedDB API、Intersection / Resize / Mutation Observer、Web Workers API、`pagehide` / `pageshow`（bfcache）
