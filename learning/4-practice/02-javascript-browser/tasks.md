# 阶段 2 综合任务（33 项逐点演练）

[项目架构与运行说明](./README.md) · [运行入口](./index.html) · [阶段 2 理论目录](../../1-notes/02-javascript-browser/README.md)

> **使用方式**：先按 [项目说明](./README.md) 跑通「阅读队列与草稿」，再按当前正在学习的知识点编号，在**个人练习副本**中对照源码完成阅读、改造与观察验证。部分能力（如 HTTP 缓存、Service Worker、Cookie、定位/剪贴板/通知）刻意留在各章独立实验或扩展任务中，不强行塞进主参考项目。

---

## 2.1 JavaScript 进阶

<a id="p-2-1-1"></a>

### 2.1.1 原型链：对象委托与属性遮蔽

- **查看源码**：[`server.mjs`](./server.mjs) 中的只读 `items` 数组与 [`app.mjs`](./app.mjs) 的 `decode()` / `render()`，确认当前条目是纯数据对象。
- **动手扩展**：在副本中新建原型对象 `itemProto`（提供格式化摘要方法），用 `Object.create(itemProto)` 包装两条队列项，再对比一个 `Object.create(null)` 无原型查找表，评估纯数据渲染是否需要引入原型继承。

[理论](../../1-notes/02-javascript-browser/2.1-js-advanced/2.1.1.item-2-1-1.md) · [示例](../../2-examples/02-javascript-browser/2.1-js-advanced/2.1.1.item-2-1-1-demo.html) · [独立练习](../../3-exercises/02-javascript-browser/2.1-js-advanced/2.1.1.item-2-1-1.md)

- [ ] 两个包装实例的 `Object.getPrototypeOf` 指向同一个 `itemProto`，修改其中一个实例的 `title` 不会影响另一个实例。
- [ ] 用 `Object.hasOwn` 与 `delete` 验证自身属性遮蔽及删除后回退到原型查找；无原型字典不依赖继承方法（如 `hasOwnProperty`）。

<a id="p-2-1-2"></a>

### 2.1.2 `this`：由调用方式决定的接收者

- **查看源码**：[`app.mjs`](./app.mjs) 的 `mount()` 与 `bind()`，观察现有项目如何通过闭包传参 `life` 而避免依赖易丢失的 `this`。
- **动手扩展**：在副本中新增一个带 `this.count` 状态的 `QueueController` 对象方法，将该方法直接传给 `addEventListener` 复现严格模式下 `this` 丢失，再用 `bind`、`call`/`apply` 与纯函数方案对照修复。

[理论](../../1-notes/02-javascript-browser/2.1-js-advanced/2.1.2.this.md) · [示例](../../2-examples/02-javascript-browser/2.1-js-advanced/2.1.2.this-demo.html) · [独立练习](../../3-exercises/02-javascript-browser/2.1-js-advanced/2.1.2.this.md)

- [ ] 脱离对象直接调用控制器方法时能复现严格模式下的 `this` 错误，经 `call` / `apply` / `bind` 后可得到预期接收者。
- [ ] 能结合实验解释为什么箭头函数不受 `call` 改写 `this`、以及 `new` 构造调用为何优先绑定新实例。

<a id="p-2-1-3"></a>

### 2.1.3 执行上下文、调用栈与异常展开

- **查看源码**：[`app.mjs`](./app.mjs) 的 `load()` → `decode()` → `render()` 调用链，重点阅读 `try / catch / finally` 如何处理 `response.json()` 解析失败与 `decode()` 抛出的结构错误。
- **动手扩展**：把界面场景切到「错误数据结构（`shape`）」观察 `load()` 的 `catch` 提示与 `finally` 重置 `aria-busy`；随后在副本中把 `load()` 改造成返回 `{ ok, reason }` 结构化状态，对比「内部捕获更新 UI」与「向调用方返错/抛错」的契约差异。

[理论](../../1-notes/02-javascript-browser/2.1-js-advanced/2.1.3.item-2-1-3.md) · [示例](../../2-examples/02-javascript-browser/2.1-js-advanced/2.1.3.item-2-1-3-demo.html) · [独立练习](../../3-exercises/02-javascript-browser/2.1-js-advanced/2.1.3.item-2-1-3.md)

- [ ] 能画出正常路径与 `shape` 报错路径的调用栈展开与 `finally` 清理过程，确认 UI 显式呈现错误而不是静默吞错。
- [ ] 副本能明确区分内部消费异常、向外 `throw` 与返回结果对象三种错误处理契约。

<a id="p-2-1-4"></a>

### 2.1.4 事件循环：任务、微任务与渲染机会

- **查看源码**：[`app.mjs`](./app.mjs) 中 `debounce()` 的 `setTimeout`、`load()` 内的 `await fetch()` / `await response.json()`、`MutationObserver` 回调以及 `stats-worker.mjs` 消息监听。
- **动手扩展**：在副本中为 `input` 事件、`debounce` 定时器回调、`Promise.resolve().then(...)` 微任务、Fetch 完成及 `render()` 打时间戳日志；记录实际先后顺序，并说明超过一帧预算的批量计算何时应分片或移入 Worker。

[理论](../../1-notes/02-javascript-browser/2.1-js-advanced/2.1.4.event-loop.md) · [示例](../../2-examples/02-javascript-browser/2.1-js-advanced/2.1.4.event-loop-demo.html) · [独立练习](../../3-exercises/02-javascript-browser/2.1-js-advanced/2.1.4.event-loop.md)

- [ ] 能准确解释本例中同步代码、直接微任务、嵌套微任务与定时器宏任务的执行先后。
- [ ] 能说明连续排入微任务导致渲染饥饿的风险，且不对跨环境 `requestAnimationFrame` / `setTimeout` / 后台标签页作绝对毫秒承诺。

<a id="p-2-1-5"></a>

### 2.1.5 浅复制、`structuredClone` 与 JSON 序列化边界

- **查看源码**：[`app.mjs`](./app.mjs) `load()` 中复制 `life.items` 的 `structuredClone` 调用，以及 [`storage.mjs`](./storage.mjs) `saveDraft()` 当前存储的扁平结构 `{ id: 'main', text, updatedAt: Date.now() }`。
- **动手扩展**：在副本中给草稿扩展嵌套字段（如 `meta: { tags: ['cache'], savedAt: new Date() }`），分别用对象展开浅复制、`JSON.parse(JSON.stringify(...))` 和 `structuredClone()` 生成编辑副本，验证修改嵌套数组与 `Date` 类型保留情况，并测试包含函数时的失败行为。

[理论](../../1-notes/02-javascript-browser/2.1-js-advanced/2.1.5.structuredclone.md) · [示例](../../2-examples/02-javascript-browser/2.1-js-advanced/2.1.5.structuredclone-demo.html) · [独立练习](../../3-exercises/02-javascript-browser/2.1-js-advanced/2.1.5.structuredclone.md)

- [ ] 清晰区分原项目扁平草稿模型与副本新增嵌套字段，不把扩展假设当成原代码已有结构。
- [ ] 修改副本嵌套字段不会污染原草稿对象，且能列出 `structuredClone` 与 JSON 各自不支持的类型及抛错路径。

<a id="p-2-1-6"></a>

### 2.1.6 防抖与节流：频繁事件的调度与取消

- **查看源码**：[`app.mjs`](./app.mjs) 的 `debounce()`、`mount()` 中的 `q` 输入监听、`form` 提交时调用 `delayed.cancel()`，以及 `dispose()` 中的清理流程。
- **动手扩展**：在副本中新增一个 `leading` 节流包装器，对照现有 `280ms` trailing 防抖测试连续快速输入、按下 Enter 立即提交和点击「卸载视图」三种场景。

[理论](../../1-notes/02-javascript-browser/2.1-js-advanced/2.1.6.debounce-throttle.md) · [示例](../../2-examples/02-javascript-browser/2.1-js-advanced/2.1.6.debounce-throttle-demo.html) · [独立练习](../../3-exercises/02-javascript-browser/2.1-js-advanced/2.1.6.debounce-throttle.md)

- [ ] 密集输入时防抖只以最后关键词发起查询，而 `leading` 节流在窗口起点立即触发，二者策略差异与适用场景清晰可复现。
- [ ] 卸载视图或按 Enter 提交后，未到期的防抖定时器不会补发请求；已发出的慢请求由 `AbortController` 与 `revision` 负责兜底。

<a id="p-2-1-7"></a>

### 2.1.7 柯里化与函数组合：小型可复用转换

- **查看源码**：[`server.mjs`](./server.mjs) `/stage2-api/items` 的关键词截断与大小写匹配逻辑，以及 [`app.mjs`](./app.mjs) 的 `readURL()`。
- **动手扩展**：在副本中把关键词清洗（去首尾空白、截断 80 字符、小写化）分别写成普通纯函数和参数化过滤工厂函数，对同一批队列数据做本地预览过滤，并记录是否值得为当前规模引入通用 `pipe` 工具。

[理论](../../1-notes/02-javascript-browser/2.1-js-advanced/2.1.7.item-2-1-7.md) · [示例](../../2-examples/02-javascript-browser/2.1-js-advanced/2.1.7.item-2-1-7-demo.html) · [独立练习](../../3-exercises/02-javascript-browser/2.1-js-advanced/2.1.7.item-2-1-7.md)

- [ ] 相同输入下普通函数与参数化过滤器产出完全一致，且不原地修改原始 `life.items` 数组。
- [ ] 能说明参数预绑定与实际执行时机，不把返回 Promise 的异步函数直接塞进同步 `pipe` 冒充完成值。

<a id="p-2-1-8"></a>

### 2.1.8 模块化演进：理解旧格式，实际使用 ES Modules

- **查看源码**：[`index.html`](./index.html) 的 `<script type="module" src="./app.mjs">`、[`app.mjs`](./app.mjs) 对 `./storage.mjs` 的静态导入，以及 [`stats-worker.mjs`](./stats-worker.mjs) 的 `{ type: 'module' }` 入口。
- **动手扩展**：画出本项目 `app.mjs` / `storage.mjs` / `stats-worker.mjs` 的模块依赖边界；在副本中对同一个 `./storage.mjs` URL 发起两次动态 `import()`，验证浏览器按模块图缓存复用同一实例。

[理论](../../1-notes/02-javascript-browser/2.1-js-advanced/2.1.8.iife-commonjs-amd-es-modules.md) · [示例](../../2-examples/02-javascript-browser/2.1-js-advanced/2.1.8.iife-commonjs-amd-es-modules-demo.html) · [独立练习](../../3-exercises/02-javascript-browser/2.1-js-advanced/2.1.8.iife-commonjs-amd-es-modules.md)

- [ ] 通过本地 HTTP 服务运行，两次同 URL 动态 `import()` 返回的模块命名空间相等、共享导出状态而非每次重新执行顶层代码。
- [ ] 能准确说明 `require`/`define` 不属于浏览器原生模块加载器，不为了演进史给原生 ESM 项目强加旧依赖。

<a id="p-2-1-9"></a>

### 2.1.9 严格模式：把隐式错误转为明确失败

- **查看源码**：[`index.html`](./index.html) 的 `<script type="module" src="./app.mjs">` 与 [`app.mjs`](./app.mjs) 顶层模块作用域状态（`active`、`mounts`），确认 ES Module 自动处于严格模式。
- **动手扩展**：在副本的 `load()` 或 `mount()` 中故意写入一条未声明变量赋值（例如 `lastQuery = q.value`），观察浏览器立即抛出 `ReferenceError` 而非污染 `window`，随后补全 `let`/`const` 声明修复并对照记录。

[理论](../../1-notes/02-javascript-browser/2.1-js-advanced/2.1.9.use-strict.md) · [示例](../../2-examples/02-javascript-browser/2.1-js-advanced/2.1.9.use-strict-demo.html) · [独立练习](../../3-exercises/02-javascript-browser/2.1-js-advanced/2.1.9.use-strict.md)

- [ ] 分别记录原始项目行为与故障注入后的报错栈，验证 ES Module 无需手写 `'use strict'` 也会拦截隐式全局变量。
- [ ] 修复后 `window` 上不存在意外全局属性，同时明确严格模式不能替代输入校验或权限控制。

<a id="p-2-1-10"></a>

### 2.1.10 资源生命周期与垃圾回收：先释放引用和订阅

- **查看源码**：[`app.mjs`](./app.mjs) 中的 `bind()`、`mount()`、`dispose()`，以及底部的 `pagehide` / `pageshow (event.persisted)` 钩子。
- **动手扩展**：在副本中连续执行「延迟 650ms 查询 → 立即卸载视图 → 再次装配视图 → 重复 3 次」流程，并给 `#list` 注入节点或点击主题按钮，验证旧周期回调是否被彻底阻断、监听器是否只触发一次。

[理论](../../1-notes/02-javascript-browser/2.1-js-advanced/2.1.10.item-2-1-10.md) · [示例](../../2-examples/02-javascript-browser/2.1-js-advanced/2.1.10.item-2-1-10-demo.html) · [独立练习](../../3-exercises/02-javascript-browser/2.1-js-advanced/2.1.10.item-2-1-10.md)

- [ ] 重复卸载并重新装配后，单次点击或列表变更只触发一次回调，不存在监听叠加。
- [ ] `dispose()` 后未完成的延迟请求、定时器和 DOM 变动都不再改写当前视图；验收以可观察行为为准，不把手动触发 GC 或瞬时堆内存数字当通过条件。

<a id="p-2-1-11"></a>

### 2.1.11 移动端对照：浏览器事件循环、Dart isolate 与 RN 运行环境

- **查看源码**：[`app.mjs`](./app.mjs) 中 `life.worker` 的创建、`postMessage({ revision, titles })` 发送、`message`/`error` 监听与 `terminate()`，以及 [`stats-worker.mjs`](./stats-worker.mjs)。
- **动手扩展**：在副本的 Worker 中尝试读取 `typeof document` 并修改接收到的 `data.titles` 数组，验证主线程 `life.items` 未受影响；再写一份与 Dart Isolate / React Native 线程模型的对照笔记（宿主差异、UI 线程限制、消息传递与生命周期清理）。

[理论](../../1-notes/02-javascript-browser/2.1-js-advanced/2.1.11.event-loop-flutter-event-queue.md) · [示例](../../2-examples/02-javascript-browser/2.1-js-advanced/2.1.11.event-loop-flutter-event-queue-demo.html) · [独立练习](../../3-exercises/02-javascript-browser/2.1-js-advanced/2.1.11.event-loop-flutter-event-queue.md)

- [ ] 实测确认模块 Worker 内无法访问 `document`，且在 Worker 内改动收到的标题数组不会影响主线程原始数据。
- [ ] 对照记录准确区分布局/DOM 主线程约束、结构化克隆消息传递与显式 `terminate()`，不把浏览器实验结果说成移动端真机实测。

---

## 2.2 浏览器进程、渲染与 HTTP 缓存

<a id="p-2-2-1"></a>

### 2.2.1 浏览器多进程：页面、渲染器与 GPU 的职责

- **查看源码**：[`app.mjs`](./app.mjs) 的主线程渲染与 `stats-worker.mjs` 独立线程入口，以及 [2.2.1 实验页](../../2-examples/02-javascript-browser/2.2-browser-internals/2.2.1.gpu-demo.html)。
- **动手观察**：运行本项目并打开浏览器内置任务管理器（Shift+Esc / 窗口→任务管理器）和 DevTools Network/Performance 面板，为「输入筛选卡顿」「`/stage2-api/items` 返回 503」「标签页崩溃」三类故障写出首选排查工具与对应进程/线程归属。

[理论](../../1-notes/02-javascript-browser/2.2-browser-internals/2.2.1.gpu.md) · [示例](../../2-examples/02-javascript-browser/2.2-browser-internals/2.2.1.gpu-demo.html) · [独立练习](../../3-exercises/02-javascript-browser/2.2-browser-internals/2.2.1.gpu.md)

- [ ] 能清晰区分浏览器进程、渲染器进程、渲染主线程、Worker 线程、网络进程与 GPU 进程，并记录实测浏览器版本与观察入口。
- [ ] 若界面展示了 `navigator.hardwareConcurrency`，明确它只表示逻辑核心数提示，不代表当前页面开启的进程数。

<a id="p-2-2-2"></a>

### 2.2.2 渲染流水线：从 DOM/CSSOM 到布局、绘制与合成

- **查看源码**：[`styles.css`](./styles.css) 中的 `.cards` 网格布局与 `:root.dark` 主题变量，以及 [`app.mjs`](./app.mjs) 的 `render()`（使用 `DocumentFragment` + `replaceChildren`）。
- **动手扩展**：在副本中给 `.cards > li` 分别新增三个独立演示开关：改变卡片宽度（几何变化）、改变背景色（视觉重绘）、使用 `transform: translateX(...)` 位移（仅合成候选），配合 DevTools Performance 面板观察记录并对比 `display: none` 与 `visibility: hidden` 的布局差异。

[理论](../../1-notes/02-javascript-browser/2.2-browser-internals/2.2.2.item-2-2-2.md) · [示例](../../2-examples/02-javascript-browser/2.2-browser-internals/2.2.2.item-2-2-2-demo.html) · [独立练习](../../3-exercises/02-javascript-browser/2.2-browser-internals/2.2.2.item-2-2-2.md)

- [ ] 能结合实验解释「节点存在于 DOM 树」与「参与布局盒生成」的区别。
- [ ] 将 `getBoundingClientRect()` 几何测量与 DevTools Performance 绘制记录分开记录，不把像素数值当成 GPU 合成证据。

<a id="p-2-2-3"></a>

### 2.2.3 布局与绘制失效：避免交错读写造成布局抖动

- **查看源码**：[`app.mjs`](./app.mjs) `mount()` 中的 `ResizeObserver` 回调（仅读取 `entries[0].contentRect.width` 并写入外部 `#size-info`，绝不反向修改 `.queue-panel` 宽度）。
- **动手扩展**：在副本中为 `.cards > li` 批量同步等高或读取宽度后加边框，先故意写出「循环内逐项读 `offsetHeight` 再写 `style.minHeight`」的交错版本，再改造成「先统一读完数组、再统一批量写入」的两阶段实现，并用 Performance 面板对照记录。

[理论](../../1-notes/02-javascript-browser/2.2-browser-internals/2.2.3.reflow-repaint.md) · [示例](../../2-examples/02-javascript-browser/2.2-browser-internals/2.2.3.reflow-repaint-demo.html) · [独立练习](../../3-exercises/02-javascript-browser/2.2-browser-internals/2.2.3.reflow-repaint.md)

- [ ] 改造后的源码能明确指认「批量读」与「批量写」两阶段，最终卡片尺寸正确且不触发 ResizeObserver 循环报错。
- [ ] 性能结论附带实际 Performance 跟踪记录（或明确标注未测），不凭单次 `performance.now()` 耗时推断稳定帧率。

<a id="p-2-2-4"></a>

### 2.2.4 关键渲染路径：先交付可见内容，再安排非关键资源

- **查看源码**：[`index.html`](./index.html) `<head>` 中的 `<link rel="stylesheet" href="./styles.css">`、`<script type="module" src="./app.mjs">`（天然 defer），以及首屏静态 `<header>` / `#static-catalog` 骨架。
- **动手观察**：画出本项目的首屏关键依赖图，核对表单输入与无脚本静态目录为何无需等待 `stats-worker.mjs` 或 IndexedDB 打开即可展示；在副本中把一个非关键脚本/增强逻辑推迟到首次查询或交互后按需加载，并对照 Network 瀑布图说明变化。

[理论](../../1-notes/02-javascript-browser/2.2-browser-internals/2.2.4.critical-rendering-path.md) · [示例](../../2-examples/02-javascript-browser/2.2-browser-internals/2.2.4.critical-rendering-path-demo.html) · [独立练习](../../3-exercises/02-javascript-browser/2.2-browser-internals/2.2.4.critical-rendering-path.md)

- [ ] 能清晰区分 HTML 解析阻塞、CSS 渲染阻塞与接口响应慢三类现象，不笼统归结为「页面加载慢」。
- [ ] 至少完成一项非关键依赖后置调整且页面核心功能正常，性能描述注明测量环境与边界。

<a id="p-2-2-5"></a>

### 2.2.5 合成与 `will-change`：提示不是 GPU 加速开关

- **查看源码**：[`styles.css`](./styles.css) 中卡片与按钮的默认样式（当前刻意未全局添加 `will-change`）。
- **动手扩展**：在副本中为正在交互/展开的单个阅读卡片在交互开始时临时添加 `will-change: transform`，在 `transitionend`/`pointercancel` 后立刻清除，同时配合 `@media (prefers-reduced-motion: reduce)` 提供无动画终态；若在 DevTools Layers/Performance 下未测出卡顿瓶颈，说明为何保留无 `will-change` 版本更合理。

[理论](../../1-notes/02-javascript-browser/2.2-browser-internals/2.2.5.will-change.md) · [示例](../../2-examples/02-javascript-browser/2.2-browser-internals/2.2.5.will-change-demo.html) · [独立练习](../../3-exercises/02-javascript-browser/2.2-browser-internals/2.2.5.will-change.md)

- [ ] 临时提示在交互结束后能可靠清理，重复操作不会给整页卡片永久挂上 `will-change`。
- [ ] 正常与 `prefers-reduced-motion: reduce` 下终态布局均正确，且未实测 GPU/Layers 就不做加速承诺。

<a id="p-2-2-6"></a>

### 2.2.6 `async` 与 `defer`：下载并行，执行时机不同

- **查看源码**：[`index.html`](./index.html) 的 `<script type="module" src="./app.mjs">` 与 [2.2.6 延迟脚本实验](../../2-examples/02-javascript-browser/2.2-browser-internals/2.2.6.async-demo.html)。
- **动手扩展**：在副本的独立测试页中引入两个存在依赖关系的经典 `<script>`（例如 `lib.js` 与依赖它的 `init.js`），通过 `2.2` 教学服务延迟 `lib.js` 复现 `async` 导致的未定义竞态，再切换为 `defer` 或 ES Module 静态 `import` 验证确定性顺序。

[理论](../../1-notes/02-javascript-browser/2.2-browser-internals/2.2.6.async.md) · [示例](../../2-examples/02-javascript-browser/2.2-browser-internals/2.2.6.async-demo.html) · [独立练习](../../3-exercises/02-javascript-browser/2.2-browser-internals/2.2.6.async.md)

- [ ] 在改变两份脚本返回延迟后，使用 `defer` 或 ES Module 均能保证依赖先执行、不再出现未定义错误。
- [ ] 能按时间线准确区分 HTML 解析、脚本下载/执行、`DOMContentLoaded` 与 `load` 事件的先后关系。

<a id="p-2-2-7"></a>

### 2.2.7 资源提示：`preload`、`prefetch` 与 `preconnect` 的边界

- **查看源码**：[`index.html`](./index.html) `<head>`（当前纯文本应用只有 `styles.css` 与 `app.mjs`，未滥用资源提示）及 [2.2.7 资源提示实验](../../2-examples/02-javascript-browser/2.2-browser-internals/2.2.7.link-rel-preload-demo.html)。
- **动手扩展**：在副本中假设给阅读队列新增一张由 CSS 或延迟发现的首屏本地封面图，添加匹配的 `<link rel="preload" as="image" href="...">` 并核对控制台无未使用警告；再评估现有纯文本目录是否需要 `preconnect`，清理多余提示。

[理论](../../1-notes/02-javascript-browser/2.2-browser-internals/2.2.7.link-rel-preload.md) · [示例](../../2-examples/02-javascript-browser/2.2-browser-internals/2.2.7.link-rel-preload-demo.html) · [独立练习](../../3-exercises/02-javascript-browser/2.2-browser-internals/2.2.7.link-rel-preload.md)

- [ ] 新增 `preload` 的资源地址、`as` 属性与实际消费方一一对应，图片可见且无浏览器未使用提示警告。
- [ ] 能说明资源提示只是浏览器优先级建议而非强制保证，且已清理对当前纯文本页面无益的多余提示。

<a id="p-2-2-8"></a>

### 2.2.8 HTTP 缓存：新鲜度、验证器与 `304`

- **查看源码**：[`server.mjs`](./server.mjs) `send()` 函数默认返回 `Cache-Control: no-store`（保证教学接口每次拿到实时场景结果），对照 [2.2.8 缓存实验](../../2-examples/02-javascript-browser/2.2-browser-internals/2.2.8.item-2-2-8-demo.html) 及其 `4192` 服务的 `max-age` / `ETag` 端点。
- **动手观察**：运行 `2.2` 组 `4192` 服务，分别观察 `Cache-Control: max-age=...` 期内直接复用与 `no-cache` + `ETag` 触发 `If-None-Match` → `304 Not Modified` 的请求序列，并写出若把本项目静态只读目录拆分出来应如何设计响应头。

[理论](../../1-notes/02-javascript-browser/2.2-browser-internals/2.2.8.item-2-2-8.md) · [示例](../../2-examples/02-javascript-browser/2.2-browser-internals/2.2.8.item-2-2-8-demo.html) · [独立练习](../../3-exercises/02-javascript-browser/2.2-browser-internals/2.2.8.item-2-2-8.md)

- [ ] 保留实测请求证据，分别证明「新鲜缓存直接复用」与「条件请求返回 `304`」，并区分 JS 看到的 `response.status`（200）与网络层实际状态（304）。
- [ ] 能讲清 `no-cache` 与 `no-store`、HTTP 缓存与 Service Worker Cache 的差异，不把本地只读教学服务策略直接照搬为敏感接口缓存方案。

<a id="p-2-2-9"></a>

### 2.2.9 Service Worker：作用域、生命周期与离线回退

- **查看源码**：[`index.html`](./index.html) 的无脚本降级与 [2.2.9 Service Worker 实验](../../2-examples/02-javascript-browser/2.2-browser-internals/2.2.9.service-worker-pwa-demo.html)（独立作用域在 `2.2-browser-internals/` 下，不注册到本项目根路径）。
- **动手扩展**：基于 `2.2.9` 的真实 Service Worker 实验，为阅读队列副本设计一份只读列表的离线回退与版本更新方案（含命名缓存清理和待激活版本提示），并用 DevTools Application / Network Offline 实测验证。

[理论](../../1-notes/02-javascript-browser/2.2-browser-internals/2.2.9.service-worker-pwa.md) · [示例](../../2-examples/02-javascript-browser/2.2-browser-internals/2.2.9.service-worker-pwa-demo.html) · [独立练习](../../3-exercises/02-javascript-browser/2.2-browser-internals/2.2.9.service-worker-pwa.md)

- [ ] 在线访问预热后再切离线能真实读回缓存数据；首次无缓存直接离线时给出明确失败提示而非白屏挂起。
- [ ] 实验结束后仅清理本例 SW 注册与命名缓存，且能分清 `install`、`waiting`、`activate` 与首次页面接管客户端的时机。

---

## 2.3 浏览器存储

<a id="p-2-3-1"></a>

### 2.3.1 `localStorage` / `sessionStorage`：作用域、序列化与失败

- **查看源码**：[`storage.mjs`](./storage.mjs) 的 `THEME_KEY`（`webdev-stage2-theme-v1`）与 [`app.mjs`](./app.mjs) 的 `restoreTheme()`、`setTheme()`、`storageError()`。
- **动手扩展**：在副本中把存储结构升级为带版本字段的 `{ version: 1, theme: 'dark' }`，分别注入合法值、损坏 JSON（`{broken`）与未知主题值（`{"version":1,"theme":"sepia"}`）测试启动恢复逻辑，并解释为何筛选条件留在 URL 而不是写入 `sessionStorage`。

[理论](../../1-notes/02-javascript-browser/2.3-browser-storage/2.3.1.localstorage.md) · [示例](../../2-examples/02-javascript-browser/2.3-browser-storage/2.3.1.localstorage-demo.html) · [独立练习](../../3-exercises/02-javascript-browser/2.3-browser-storage/2.3.1.localstorage.md)

- [ ] 合法 `light`/`dark`、坏 JSON、未知主题值三种输入均能使页面正常可用，异常时有局部状态提示且自动回退默认主题。
- [ ] 只读写本例专用键而不调用 `localStorage.clear()` 误伤同源数据，且能说明筛选条件放在 URL 便于分享和后退恢复的理由。

<a id="p-2-3-2"></a>

### 2.3.2 Cookie：传输属性、脚本可见性与认证边界

- **查看源码**：[`server.mjs`](./server.mjs)（当前无登录/会话，因此刻意不设置 Cookie）与 [2.3.2 Cookie 实验](../../2-examples/02-javascript-browser/2.3-browser-storage/2.3.2.cookie-demo.html) 及其 `4193` 服务。
- **动手观察**：运行 `2.3` 组 `4193` 服务对比普通 Cookie 与 `HttpOnly` Cookie 在 `document.cookie` 和服务端回显接口中的可见性差异，并撰写一份说明：为什么当前只读阅读队列不该引入 Cookie，以及若未来接入账号登录时 `HttpOnly`、`Secure`、`SameSite` 各自解决什么问题。

[理论](../../1-notes/02-javascript-browser/2.3-browser-storage/2.3.2.cookie.md) · [示例](../../2-examples/02-javascript-browser/2.3-browser-storage/2.3.2.cookie-demo.html) · [独立练习](../../3-exercises/02-javascript-browser/2.3-browser-storage/2.3.2.cookie.md)

- [ ] 实测确认测试用 `HttpOnly` Cookie 无法通过 `document.cookie` 读取，但同源请求会自动带给服务端回显接口。
- [ ] 明确本地 `http://127.0.0.1` 未验证 HTTPS `Secure` 与真实跨站 `SameSite` 场景，且不把 `HttpOnly` 等同于完整的 CSRF 防护。

<a id="p-2-3-3"></a>

### 2.3.3 IndexedDB：对象仓库、事务与失败恢复

- **查看源码**：[`storage.mjs`](./storage.mjs) 的 `openDatabase()`、`transaction()`、`saveDraft()`、`readDraft()`、`removeDraft()`，以及 [`app.mjs`](./app.mjs) 的 `draftOperation()`。
- **动手扩展**：在副本中保存一条草稿后刷新读取验证持久化；再在 `transaction()` 中模拟一次提交前 `tx.abort()`（例如在写入期间点击「卸载视图」触发 `life.events.signal` 中止），确认页面不会显示「事务已提交」且已有旧草稿与输入框内容均被安全保留。

[理论](../../1-notes/02-javascript-browser/2.3-browser-storage/2.3.3.indexeddb.md) · [示例](../../2-examples/02-javascript-browser/2.3-browser-storage/2.3.3.indexeddb-demo.html) · [独立练习](../../3-exercises/02-javascript-browser/2.3-browser-storage/2.3.3.indexeddb.md)

- [ ] 草稿在 `tx.oncomplete` 后保存成功、刷新后可完整恢复；事务主动中止时拒绝 Promise、不误报提交成功且保留用户输入。
- [ ] 删除操作仅移除 `webdev-stage2-reading-v1` 数据库中的 `main` 记录，并在 `finally` 中关闭连接、通过 `onversionchange` 避免阻塞其他标签页升级。

<a id="p-2-3-4"></a>

### 2.3.4 浏览器存储选型：按数据与访问需求选择

- **查看源码**：综合对照 [`app.mjs`](./app.mjs)（内存 `life.items`、URL 查询参数、主题 `localStorage`）与 [`storage.mjs`](./storage.mjs)（IndexedDB 草稿）。
- **动手总结**：为本项目的 4 类现有数据（筛选条件、队列查询结果、深浅主题、长文本草稿）和 2 类未来扩展数据（服务端登录会话、离线静态响应缓存）输出一份选型矩阵，逐项给出落点理由与失败回退策略。

[理论](../../1-notes/02-javascript-browser/2.3-browser-storage/2.3.4.item-2-3-4.md) · [示例](../../2-examples/02-javascript-browser/2.3-browser-storage/2.3.4.item-2-3-4-demo.html) · [独立练习](../../3-exercises/02-javascript-browser/2.3-browser-storage/2.3.4.item-2-3-4.md)

- [ ] 每类数据均写清读写频率、服务端可见性、安全敏感度、被浏览器清理后的后果及兜底体验。
- [ ] 清晰区分 HTTP 缓存、Cache Storage 与 IndexedDB 的适用场景，不因容量大就默认把所有数据塞入同一存储。

---

## 2.4 Web API：路由基础与按需选学

<a id="p-2-4-1"></a>

### 2.4.1 `IntersectionObserver`：按交叉状态触发工作

- **查看源码**：[`index.html`](./index.html) 的 `#sentinel` 与 [`app.mjs`](./app.mjs) `mount()`/`dispose()` 中的 `life.intersection` 观察与 `disconnect()`。
- **动手扩展**：在副本中把现有的末尾交叉提示扩展为可控的分页哨兵（每次仅加载下一页、带 `loading` 防重入锁与「没有更多」结束态），同时保留一个手动「加载更多」按钮供无观察器或键盘用户使用。

[理论](../../1-notes/02-javascript-browser/2.4-web-apis/2.4.1.intersection-observer.md) · [示例](../../2-examples/02-javascript-browser/2.4-web-apis/2.4.1.intersection-observer-demo.html) · [独立练习](../../3-exercises/02-javascript-browser/2.4-web-apis/2.4.1.intersection-observer.md)

- [ ] 明确原项目仅演示 `#sentinel` 进出视口提示，扩展分页哨兵具备防重复请求锁、手动兜底按钮与到达末页停止观察逻辑。
- [ ] 点击「卸载视图」后，滚动页面不会再触发加载回调或修改界面。

<a id="p-2-4-2"></a>

### 2.4.2 `ResizeObserver`：组件尺寸变化与反馈环

- **查看源码**：[`app.mjs`](./app.mjs) `mount()` 中对 `.queue-panel` 的 `ResizeObserver` 观察（仅将宽度读数写入外部 `#size-info`）及 `dispose()` 的 `life.resize?.disconnect()`。
- **动手扩展**：在副本中新增一个侧边栏折叠/展开按钮，在不改变浏览器窗口宽度的情况下改变 `.queue-panel` 宽度，验证 `ResizeObserver` 及时更新读数，并对比为什么列表多列排布应优先交给 CSS Grid（`.cards`）而不是用 JS 监听宽高算列数。

[理论](../../1-notes/02-javascript-browser/2.4-web-apis/2.4.2.resize-observer.md) · [示例](../../2-examples/02-javascript-browser/2.4-web-apis/2.4.2.resize-observer-demo.html) · [独立练习](../../3-exercises/02-javascript-browser/2.4-web-apis/2.4.2.resize-observer.md)

- [ ] 窗口尺寸不变、仅容器布局变化时，`#size-info` 仍能准确汇报最新 CSS 像素宽度。
- [ ] 观察回调不反向改写被观察元素的宽度，卸载视图后改变容器尺寸不再更新读数。

<a id="p-2-4-3"></a>

### 2.4.3 `MutationObserver`：观察 DOM 变化而非业务状态

- **查看源码**：[`app.mjs`](./app.mjs) `mount()` 中对 `#list` 的 `MutationObserver({ childList: true })`（将变更记录累加到树外 `#mutation-info`）与 `render()` 的 `list.replaceChildren(fragment)`。
- **动手观察**：连续执行正常查询、空结果查询与 `dispose()` 后的手动 `list.append(...)` 测试，观察 `#mutation-info` 计数变化；再说明为什么业务列表状态应由 `life.items` + `render()` 单向驱动，而不是靠 `MutationObserver` 反推业务数据。

[理论](../../1-notes/02-javascript-browser/2.4-web-apis/2.4.3.mutation-observer.md) · [示例](../../2-examples/02-javascript-browser/2.4-web-apis/2.4.3.mutation-observer-demo.html) · [独立练习](../../3-exercises/02-javascript-browser/2.4-web-apis/2.4.3.mutation-observer.md)

- [ ] 能解释 `records.length`（DOM 变更记录数）为何不等同于用户点击/查询次数，且输出节点在被观察子树之外不会引发自触发循环。
- [ ] `dispose()` 后手动往 `#list` 追加节点不会增加 `#mutation-info` 计数，重新 `mount()` 也不会叠加旧观察器。

<a id="p-2-4-4"></a>

### 2.4.4 `Geolocation`：安全上下文、授权与失败体验

- **查看源码**：[`index.html`](./index.html) 筛选区（当前项目刻意不主动申请定位）与 [2.4.4 定位实验](../../2-examples/02-javascript-browser/2.4-web-apis/2.4.4.geolocation-api-demo.html)。
- **动手扩展**：在副本中设计一个可选的「按地区推荐」增强控件：默认提供手动下拉选择城市，仅当用户主动点击「使用当前位置」时调用 `navigator.geolocation.getCurrentPosition`，并为拒绝授权、超时、位置不可用提供明确回退。

[理论](../../1-notes/02-javascript-browser/2.4-web-apis/2.4.4.geolocation-api.md) · [示例](../../2-examples/02-javascript-browser/2.4-web-apis/2.4.4.geolocation-api-demo.html) · [独立练习](../../3-exercises/02-javascript-browser/2.4-web-apis/2.4.4.geolocation-api.md)

- [ ] 页面加载时不弹出定位授权请求；用户拒绝或超时后，核心阅读队列查询与草稿编辑均不受影响。
- [ ] 不擅自上传或持久化精确经纬度，且将 DevTools 虚拟坐标测试与真机定位体验分别记录。

<a id="p-2-4-5"></a>

### 2.4.5 `Clipboard`：用户动作、权限与拒绝回退

- **查看源码**：[`app.mjs`](./app.mjs) 的 `writeURL()`（当前筛选条件已完整保存在 `location.href` 中）与 [2.4.5 剪贴板实验](../../2-examples/02-javascript-browser/2.4-web-apis/2.4.5.clipboard-api-demo.html)。
- **动手扩展**：在副本的表单操作栏新增「复制当前筛选链接」按钮，点击后调用 `await navigator.clipboard.writeText(location.href)`，等待 Promise 兑现后再更新状态提示；若环境不支持或权限被拒，展示一个可选中的只读链接文本框作为手动复制回退。

[理论](../../1-notes/02-javascript-browser/2.4-web-apis/2.4.5.clipboard-api.md) · [示例](../../2-examples/02-javascript-browser/2.4-web-apis/2.4.5.clipboard-api-demo.html) · [独立练习](../../3-exercises/02-javascript-browser/2.4-web-apis/2.4.5.clipboard-api.md)

- [ ] 复制的链接准确包含当前 `q` 与 `mode` 参数，绝不读取系统剪贴板或误复制用户草稿内容。
- [ ] 模拟 `writeText` 抛错或无 `navigator.clipboard` 时，用户仍可通过只读输入框手动复制当前链接。

<a id="p-2-4-6"></a>

### 2.4.6 `File API`：用户提供文件、异步读取与安全展示

- **查看源码**：[`app.mjs`](./app.mjs) 的 `draftOperation()` 与 [`storage.mjs`](./storage.mjs) 的 `saveDraft()` / `readDraft()`（上限 2000 字符校验）。
- **动手扩展**：在副本的「本机草稿」区域新增 `<input type="file" accept=".json,application/json">` 导入入口：先校验文件大小上限，再用 `await file.text()` 解析 JSON 并校验字段与 2000 字符限制，以纯文本预览给用户确认后再调用 `saveDraft()` 写入 IndexedDB，并用递增序号防止连续选文件产生竞态覆盖。

[理论](../../1-notes/02-javascript-browser/2.4-web-apis/2.4.6.file-api.md) · [示例](../../2-examples/02-javascript-browser/2.4-web-apis/2.4.6.file-api-demo.html) · [独立练习](../../3-exercises/02-javascript-browser/2.4-web-apis/2.4.6.file-api.md)

- [ ] 对超限文件、非法 JSON、缺少/非法 `text` 字段分别给出清晰提示，失败时不覆盖用户输入框里的原有内容。
- [ ] 预览内容包含 `<script>` 或 `<b>` 时全部按纯文本展示不生成 DOM；仅读取用户主动选择的本地文件且不上传。
- [ ] 连续选择两个文件或中途卸载视图时，先选但后读完的旧文件不会覆盖新预览结果。

<a id="p-2-4-7"></a>

### 2.4.7 `History API`：URL、状态、后退与刷新

- **查看源码**：[`app.mjs`](./app.mjs) 中的 `readURL()`、`writeURL(replace)`、`mount()` 里的 `writeURL(true)` 与 `window` 的 `popstate` 监听。
- **动手观察与扩展**：直接访问 `index.html?q=缓存&mode=ok`，随后连续搜索 `Observer` 与 `IndexedDB`，执行两次浏览器后退到首条记录再刷新页面；同时测试手工在地址栏传入未知参数 `?mode=unknown` 的回退行为，验证并记录每一步 URL、控件值与历史栈长度的变化。

[理论](../../1-notes/02-javascript-browser/2.4-web-apis/2.4.7.history-api.md) · [示例](../../2-examples/02-javascript-browser/2.4-web-apis/2.4.7.history-api-demo.html) · [独立练习](../../3-exercises/02-javascript-browser/2.4-web-apis/2.4.7.history-api.md)

- [ ] `pushState` 后主动调用 `load()` 更新列表；`popstate` 回调通过 `readURL()` 恢复控件并传 `load(life, false)`，不会重复压入历史记录。
- [ ] 初始挂载用 `replaceState` 规整条目，相同 URL 不会重复 `pushState`，未知 `mode` 安全回退为 `'ok'`。

<a id="p-2-4-8"></a>

### 2.4.8 `Web Worker`：消息、计算与终止

- **查看源码**：[`app.mjs`](./app.mjs) 中 `life.worker` 的初始化、`load()` 中的 `postMessage({ revision, titles })`、`message`/`error` 监听与 `dispose()` 中的 `terminate()`，以及 [`stats-worker.mjs`](./stats-worker.mjs)。
- **动手扩展**：在副本的 `stats-worker.mjs` 中为旧 `revision` 故意增加随机延迟，验证主线程通过 `current(life, data.revision)` 过滤掉过期回复；再把 Worker 路径故意改错或抛出运行时异常，确认主线程降级提示生效且阅读队列查询不受影响。

[理论](../../1-notes/02-javascript-browser/2.4-web-apis/2.4.8.web-workers.md) · [示例](../../2-examples/02-javascript-browser/2.4-web-apis/2.4.8.web-workers-demo.html) · [独立练习](../../3-exercises/02-javascript-browser/2.4-web-apis/2.4.8.web-workers.md)

- [ ] Worker 只回传纯数据统计结果，主线程校验字段与 `revision` 后更新 `#worker-info`，迟到旧回复不会覆盖新统计。
- [ ] Worker 加载失败、运行时报错或卸载终止后，核心阅读列表仍可正常查询与交互，并明确小列表使用 Worker 属于机制演示而非性能优化结论。

<a id="p-2-4-9"></a>

### 2.4.9 `Notification`：权限与站内提示的边界

- **查看源码**：[`index.html`](./index.html) 中基于 `role="status"` 的站内即时反馈（`#request-status`、`#draft-status`）与 [2.4.9 通知实验](../../2-examples/02-javascript-browser/2.4-web-apis/2.4.9.notification-api-demo.html)。
- **动手设计**：写出「为什么阅读队列草稿保存结果应保留站内 `role="status"` 提示，而不应默认弹出系统通知」的产品与工程取舍说明；若为长耗时后台任务设计可选系统通知，在副本中实现「用户主动点击开启 → 检查权限状态 → 拒绝后保留站内提示且提供关闭入口」的完整交互。

[理论](../../1-notes/02-javascript-browser/2.4-web-apis/2.4.9.notification-api.md) · [示例](../../2-examples/02-javascript-browser/2.4-web-apis/2.4.9.notification-api-demo.html) · [独立练习](../../3-exercises/02-javascript-browser/2.4-web-apis/2.4.9.notification-api.md)

- [ ] 页面首次加载绝不自动调用 `Notification.requestPermission()`，权限为 `denied` 时不重复弹窗骚扰。
- [ ] 能准确区分站内状态区、前台 `Notification`、Service Worker 通知与服务端 Web Push 四者的能力和前提边界。
