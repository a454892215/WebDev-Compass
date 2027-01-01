# 阶段 0 综合观察任务

[综合实践总说明](./README.md) · [阶段 0 示例入口](../../2-examples/00-environment/README.md) · [阶段 1 学习资源目录](../01-web-fundamentals/index.html)

完成以下 19 项综合观察，并汇总到你的 `environment-observations.md` 报告中（按真实运行结果记录，离线无法测试的外网项明确标为“未验证”）。

<a id="p-0-1-1"></a>

## 0.1.1 综合观察：静态资源请求与接口请求

同时观察阶段 1 学习资源目录页和阶段 0 的 [0.1.1 请求—响应示例](../../2-examples/00-environment/0.1-what-is-web-app/0.1.1.request-response-demo.html)，画出“页面加载静态文件”与“用户点击发起 API 请求”的两条请求—响应链路。

- [ ] 用 DevTools Network 记录至少 1 条静态资源请求（HTML/CSS/JS）和 2 条 API 请求（GET 与 POST）的 URL、方法、状态码和响应体。
- [ ] 说明停止本地服务后，页面内纯本地交互仍能做什么、哪些操作会触发网络失败。
- [ ] 对照帖子响应中的 `note` 和 `server.mjs` 的帖子处理代码，说明能否凭用户列表或状态码判断帖子已保存。

<a id="p-0-1-2"></a>

## 0.1.2 浏览器如何显示并更新页面

打开[开发者工具示例](../../2-examples/00-environment/0.2-dev-environment/0.2.3.devtools-demo.html)，观察按钮和一次点击引起的变化。把相同的分析方法用在资源目录中的一个元素上。

- [ ] 对照 HTML 源码和元素面板中的节点，解释浏览器解析 HTML 后得到的文档结构。
- [ ] 分别改变方块的背景色和宽度，对照计算样式与屏幕显示，说明哪次变化影响布局。
- [ ] 点击示例中的调试按钮，按代码分别指出注册监听器和输出结果的时机。设断点的操作留到 0.2.3。

<a id="p-0-1-3"></a>

## 0.1.3 资源目录适合哪种导航

对比[导航示例](../../2-examples/00-environment/0.1-what-is-web-app/0.1.3.spa-vs-mpa-demo.html)和资源目录中的页内链接。

- [ ] 比较文档请求、网址和可见内容，分别找出文档导航、原文档内视图切换与页内定位。区分模拟日志和真实请求。
- [ ] 假设服务器已经返回首屏正文，说明还需要观察什么才能判断后续导航方式。
- [ ] 分别为可独立阅读的资料页和需要保留未提交编辑内容的工作区选择导航方式，说明依据。深链接刷新可选做。

<a id="p-0-1-4"></a>

## 0.1.4 资源目录能读取哪些接口响应

按[运行说明](../../2-examples/00-environment/README.md)打开[双端口示例](../../2-examples/00-environment/0.1-what-is-web-app/0.1.4.same-origin-demo.html)。假设资源目录也从 `http://127.0.0.1:4180` 打开。

- [ ] 比较页面和接口的协议、主机、有效端口。指出改用 4181 端口后哪个条件变化。
- [ ] 对照同源读取、跨源允许和跨源未获许可三种结果，分别记录是否发出请求、是否收到响应、脚本能否读取。
- [ ] 用实际响应中的 `Access-Control-Allow-Origin` 解释哪个服务器允许哪个页面源读取。选做预检时，在 `OPTIONS` 响应中查允许的方法。

<a id="p-0-1-5"></a>

## 0.1.5 把资源目录提供给移动端用户

设想在系统浏览器、应用内嵌网页和原生应用中展示同一份资源。用[本地用户接口](../../2-examples/00-environment/0.3-network-basics/0.3.7.rest-api-demo/README.md)作为共用数据的例子，不要求开发移动应用。

- [ ] 比较系统浏览器和内嵌网页由谁承载，说明单页视图返回与原生页面返回为何可能不同。
- [ ] 选取用户接口的一个字段，说明各端可共用的数据约定，以及可分别设计的界面。
- [ ] 依据双端口示例，说明为什么原生网络请求成功，仍需单独验证网页脚本的跨源读取权限。

<a id="p-0-2-1"></a>

## 0.2.1 综合观察：本机运行时、锁文件与 npm 脚本

检查 [0.2.1 package-demo](../../2-examples/00-environment/0.2-dev-environment/0.2.1.package-demo/README.md) 的 `package.json` 与 `package-lock.json`，记录本机 `node` / `npm` 版本并运行现有脚本。

- [ ] 记录实际 Node / npm 版本、包管理器选择依据与 `npm run info` / `npm start` 的输出。
- [ ] 解释 `npm run` 如何调用 Node 运行本地脚本，以及为什么浏览器端不会直接执行这段 CLI。
- [ ] 分别写出“依赖缺失”与“Node 版本不匹配”的排查顺序。

<a id="p-0-2-2"></a>

## 0.2.2 综合观察：工作区配置、编辑器提示与 CLI 检查分工

在 [0.2.2 vscode-config](../../2-examples/00-environment/0.2-dev-environment/0.2.2.vscode-config/README.md) 的练习副本中验证格式化配置，梳理编辑器扩展与终端命令行的职责边界。

- [ ] 保存缩进凌乱的 `sample.html` 副本，记录格式化前后的差异。
- [ ] 区分编辑器实时提示（依赖本地扩展）与终端 CLI 检查（团队/CI 的最终准绳）。
- [ ] 确认团队共享配置（`.vscode/`）与个人本机配置分离，不提交个人路径或凭据。

<a id="p-0-2-3"></a>

## 0.2.3 综合观察：用 Chrome DevTools 编写可复现排障报告

在 [0.2.3 DevTools 示例](../../2-examples/00-environment/0.2-dev-environment/0.2.3.devtools-demo.html) 中完成一次事件断点、一次网络请求（含 200 与 404 对比）和一次 390px 窄视口布局检查，整理成标准排障报告。

- [ ] 报告包含访问 URL、复现步骤、预期结果、实际结果及对应面板（Elements / Console / Sources / Network）证据。
- [ ] 明确区分 Console JS 报错、Network HTTP 状态码与页面 UI 显示三层现象。
- [ ] 窄视口检查注明 CSS 像素宽度（如 `390px`），并标明它不替代真机测试。

<a id="p-0-2-4"></a>

## 0.2.4 综合观察：临时仓库的差异审查与选择暂存

在本次新建的临时目录（**不要在知识库仓库演练**）完成文件修改、`git diff` 审查、选择暂存与本地提交。

- [ ] 记录工作区（`git diff`）、暂存区（`git diff --staged`）与本地提交（`git log --stat`）三阶段的状态变化。
- [ ] 演示将误暂存的敏感/无关文件用 `git restore --staged` 移出暂存区且保留本地修改，确保提交不含 `node_modules` 或凭据。
- [ ] 说明本地 `commit` 与远程 `push` 的边界（本任务仅做本地提交）。

<a id="p-0-2-5"></a>

## 0.2.5 综合观察：前端工具分层与单锁文件协作流程

以 `package-demo` 为对象，把前端工具链分层映射到你熟悉的移动端（Gradle / CocoaPods / pub）体系。

- [ ] 明确 `package.json`、`package-lock.json` 与 `node_modules` 的各自职责及移动端对应物。
- [ ] 说明 Node.js（运行时）、npm/pnpm（包与脚本管理）、Vite（开发服务与构建器）分别在哪一层，以及为何 `package-demo` 无需 Vite 即可运行。
- [ ] 写出一套不混用多锁文件的依赖升级与干净复现流程（如统一用 `npm ci`）。

<a id="p-0-3-1"></a>

## 0.3.1 综合观察：URL 结构、重复参数与 fragment 边界

用 [0.3.1 URL 解析示例](../../2-examples/00-environment/0.3-network-basics/0.3.1.url-parse-demo.html) 解析 `https://example.com:8443/resources?q=Vue%203&page=2#intro`，再对比学习资源目录页的锚点请求。

- [ ] 准确标出 `protocol / hostname / port / pathname / search / hash`，并演示默认端口（`:443`）会被归一化为空字符串。
- [ ] 用 `URLSearchParams` 演示空格编码（`%20` vs `+`）和同名多值参数（`append` / `getAll`）的实际输出。
- [ ] 从资源目录的 Network 面板确认 `#fragment` 不会出现在发往服务器的 HTTP 请求目标中。

<a id="p-0-3-2"></a>

## 0.3.2 综合观察：HTTP 方法、状态码与 `fetch` 响应处理

结合 [0.3.2 HTTP 方法示例](../../2-examples/00-environment/0.3-network-basics/0.3.2.http-methods-demo.html)（双端口服务）与本地 REST 服务，整理一份方法、状态码、头部与正文的实测对照表。

- [ ] 记录至少 `200`、`201`、`400`、`404` 四种状态码的实际方法、请求头/响应头（含 `Content-Type`）与响应体。
- [ ] 解释为什么 `fetch` 在收到 `404/500` 时不会 reject，以及它和 Dio/Retrofit 默认行为的差异。
- [ ] 对比服务端返回 `404` 与停止服务后的连接拒绝，说明代码应如何分流处理。

<a id="p-0-3-3"></a>

## 0.3.3 综合观察：HTTP 版本协议观察与性能边界

按 [0.3.3 HTTP 版本观察清单](../../2-examples/00-environment/0.3-network-basics/0.3.3.http-versions.md) 检查 DevTools Network 的 `Protocol` 列，先记本地服务，再视网络条件观察获准公开 HTTPS 站点。

- [ ] 记录观察对象、观察日期与实际 `Protocol` 值（离线时仅提交本地 `http/1.1` 证据并将外网项标为未验证）。
- [ ] 说明为何本地 `http/1.1` 服务不能推断生产 CDN 的 HTTP/2 或 HTTP/3 支持情况。
- [ ] 解释多路复用（解决连接并发排队）与资源体积优化（带宽下载 + JS 解析执行）为何是两个独立维度。

<a id="p-0-3-4"></a>

## 0.3.4 综合观察：客户端存储生命周期与 Cookie / Session / Token 分工

在 [0.3.4 Cookie/Storage 示例](../../2-examples/00-environment/0.3-network-basics/0.3.4.storage-demo.html) 中用无敏感测试键测试三种浏览器存储，并结合理论梳理登录会话分工。

- [ ] 分别记录刷新页面、新开独立空白标签页、复制标签页及关闭标签页后 `localStorage` 与 `sessionStorage` 的变化，最后清理测试键。
- [ ] 用虚构数据画出“客户端持有的 Session ID（在 Cookie 或 Header 中）→ 服务端 Redis/数据库中的 Session 记录”的对应关系，并说明 `Set-Cookie` 响应头与 `Cookie` 请求头的分工。
- [ ] 指出 `document.cookie` 无法读写 `HttpOnly` Cookie，并说明 Cookie+Session 与移动端 Bearer Token 的共同点与差异。

<a id="p-0-3-5"></a>

## 0.3.5 综合观察：DNS 解析链、Timing 阶段与 CDN 缓存边界

按 [0.3.5 DNS 与 CDN 观察清单](../../2-examples/00-environment/0.3-network-basics/0.3.5.dns-cdn.md) 对获准公开域名做一次查询与 Timing 观察（离线时标明未验证并完成链路分析）。

- [ ] 结合 DevTools Timing 区分 `DNS Lookup`、`Initial connection`、`SSL` 与 `Waiting (TTFB)` 所处阶段。
- [ ] 解释为何 `127.0.0.1` 直连或 DNS 缓存命中时不会出现 DNS 耗时。
- [ ] 说明 DNS 解析与 CDN 边缘缓存的分工，以及为何不能只凭单个响应头断言命中 CDN（需排除浏览器本地缓存）。

<a id="p-0-3-6"></a>

## 0.3.6 综合观察：TLS 证书链与 HTTPS 保护边界

按 [0.3.6 TLS 观察清单](../../2-examples/00-environment/0.3-network-basics/0.3.6.tls-overview.md) 查看获准 HTTPS 站点的证书信息，并对比本地 HTTP 服务。

- [ ] 记录证书观察对象、颁发机构、有效期和检查日期（离线时标明未验证），并说明为何本地 `http://127.0.0.1` 没有 TLS 信息。
- [ ] 区分“证书信任（对方是谁）”“传输加密（路上防窃听篡改）”与“应用授权（你能否访问该数据）”三个独立层次。
- [ ] 准确说明 HTTPS 能防什么、不能防什么（如不能替代服务端鉴权或 XSS 防护）。

<a id="p-0-3-7"></a>

## 0.3.7 综合观察：本地 REST CRUD、`204` 空体与内存生命周期

启动 [0.3.7 REST 教学服务](../../2-examples/00-environment/0.3-network-basics/0.3.7.rest-api-demo/README.md)，依次执行列表、详情、新增、缺字段报错、局部修改、删除和重启服务后的列表查询。

- [ ] 记录 `GET / POST / PATCH / DELETE` 各自路径、请求体与实际状态码（`200 / 201 / 400 / 204 / 404`）。
- [ ] 说明为什么 `DELETE` 返回 `204 No Content` 时必须在调用 `res.json()` 前判断空响应体。
- [ ] 记录重启 `server.js` 后新增数据消失的现象，说明内存示例与持久化数据库的边界。

<a id="p-0-3-8"></a>

## 0.3.8 综合观察：WebSocket 握手、消息帧与断连状态

启动 [0.3.8 WebSocket 教学服务](../../2-examples/00-environment/0.3-network-basics/0.3.8.websocket-demo/README.md)，用两个浏览器标签观察连接、广播、主动关闭与服务端停止后的状态变化。

- [ ] 记录 `open / message / close` 事件触发条件及 `readyState`（`0/1/2/3`）变化，对比主动关闭（`1000`）与停服异常关闭（`1006`）。
- [ ] 在 DevTools Network → WS 中区分 HTTP `101` 握手请求与后续双向消息帧，说明发送 5 条消息不会产生 5 次 HTTP 请求。
- [ ] 指出教学极简服务缺少鉴权、心跳与自动退避重连，明确不能直接用于生产。

<a id="p-0-3-9"></a>

## 0.3.9 综合观察：`fetch` 与移动端网络库的 4 层失败对照

基于本地 REST 服务同一个 `/api/users` 契约，对比 `fetch` 与你熟悉的 Retrofit / Dio 在请求封装、状态判断、解析、错误分层和取消请求上的写法差异（不新增 `axios` 依赖）。

- [ ] 逐项对比 4 层失败场景：传输异常、非 2xx HTTP 状态、JSON 解析失败、业务错误码。
- [ ] 用伪代码对照 `AbortController` 与 Coroutine `Job` / Dio `CancelToken` 的取消边界，并指出浏览器额外的 CORS/凭据约束。
- [ ] 说明为何不能把 `localStorage` 等同于移动端的加密安全存储（Keystore / Keychain）。
