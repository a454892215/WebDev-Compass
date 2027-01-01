# 阶段 0 综合实践：为学习资源目录建立环境与网络观察报告

## 目标与定位

学完阶段 0 的 19 个知识点后，本实践带你把零散的观察串成一条完整链路：以 [学习资源目录应用](../01-web-fundamentals/index.html) 和阶段 0 本地教学服务为观察对象，产出一份可复核的 `environment-observations.md` 报告（记录环境版本、启动命令、抓包证据、错误分类和跨端边界）。

- 阶段 0 综合实践侧重**运行环境、浏览器调试与网络协议观察**；页面 HTML/CSS/JS 实现留到阶段 1 综合实践。
- 请在仓库外的个人笔记文件或副本中记录，不要把本机路径、账号、Cookie 或真实 Token 提交到代码仓。

## 观察对象与启动入口

| 观察对象 | 启动 / 说明入口 | 负责验证的能力 |
| --- | --- | --- |
| 阶段 0 双端口服务 | [阶段 0 示例入口](../../2-examples/00-environment/README.md) | 静态页面请求、HTTP 状态码、DevTools、双端口同源/CORS/预检、Cookie/Storage |
| 学习资源目录 | [阶段 1 综合目录说明](../01-web-fundamentals/README.md) | 观察真实多资源加载、锚点导航与 URL fragment 行为 |
| 本地 REST 教学服务 | [0.3.7 REST 演示说明](../../2-examples/00-environment/0.3-network-basics/0.3.7.rest-api-demo/README.md) | 内存用户 CRUD、200/201/204/400/404 与重启重置 |
| 本地 WS 教学服务 | [0.3.8 WS 演示说明](../../2-examples/00-environment/0.3-network-basics/0.3.8.websocket-demo/README.md) | HTTP 101 握手、双标签广播帧、主动断开与异常断连 |
| 工具与配置样本 | [0.2.1 package-demo](../../2-examples/00-environment/0.2-dev-environment/0.2.1.package-demo/README.md) · [0.2.2 vscode-config](../../2-examples/00-environment/0.2-dev-environment/0.2.2.vscode-config/README.md) · [0.2.4 git-workflow](../../2-examples/00-environment/0.2-dev-environment/0.2.4.git-workflow.md) | Node/npm 锁文件、编辑器格式化 vs CLI、临时仓库 Git 流程 |

> 证据区分原则：**真实浏览器抓包**、**教学模拟日志**（如 SPA 示例中的状态日志）和**离线未测项**（如离线时的公网 DNS/TLS/HTTP3）必须分开标注，不互相冒充。

## 推荐执行流程（6 步串通 19 项）

1. **环境基线（0.2.1、0.2.2、0.2.4、0.2.5）**：记录 OS、Chrome、Node、npm 版本，核对 `package-demo` 的锁文件与脚本，用 `sample.html` 验证编辑器格式化，在 0.2.4 新建的临时仓库完成一次干净的 Git 提交流程。
2. **页面与调试（0.1.1、0.1.2、0.1.3、0.2.3）**：启动 `server.mjs` 和阶段 1 资源目录，区分静态资源请求与 API 请求、源文件与运行期 DOM、文档导航与锚点/SPA 切换，并写一份包含复现步骤与面板截图/数据的 DevTools 排障记录。
3. **URL 与 HTTP/REST（0.3.1、0.3.2、0.3.7、0.3.9）**：用 URL 解析器验证编码与重复参数；在双端口与 REST 服务中记录 `200/201/204/400/404` 及停服传输失败，把 `fetch` 的 4 层错误模型映射到你熟悉的 Retrofit/Dio 流程。
4. **同源、存储与会话（0.1.4、0.3.4）**：对比 4180 与 4181 的同源、允许与拒绝跨源读取的结果，预检 `OPTIONS` 选做。测试 `localStorage`/`sessionStorage`/`document.cookie` 生命周期，并画出“客户端 Session ID → 服务端 Session 记录”的分工关系。
5. **实时与传输层观察（0.3.3、0.3.5、0.3.6、0.3.8）**：用双标签测试 WebSocket 握手与广播帧；按清单观察获准公开 HTTPS 站点的 Protocol、DNS Timing 与 TLS 证书（离线时标明“未验证”并保留机制分析）。
6. **移动端迁移总结与清理（0.1.5）**：比较网页与原生环境的导航和接口访问边界，清理测试存储键并关闭自己启动的本地进程。

## 19 项逐点综合任务

具体任务说明与勾选清单见 [tasks.md](./tasks.md)（机器映射见 [delivery-cases.json](./delivery-cases.json)）：

| 编号 | 综合观察产出 | 编号 | 综合观察产出 |
| --- | --- | --- | --- |
| [0.1.1](./tasks.md#p-0-1-1) | 静态资源与 API 的请求—响应流向 | [0.3.1](./tasks.md#p-0-3-1) | URL 拆解、编码、重复参数与 fragment |
| [0.1.2](./tasks.md#p-0-1-2) | 文档结构、样式计算、绘制与脚本执行 | [0.3.2](./tasks.md#p-0-3-2) | HTTP 方法、状态码、头部与 `res.ok` |
| [0.1.3](./tasks.md#p-0-1-3) | 文档导航、页内定位与 SPA 选型 | [0.3.3](./tasks.md#p-0-3-3) | Protocol 观察与多路复用边界 |
| [0.1.4](./tasks.md#p-0-1-4) | 同源判断与跨源响应读取许可 | [0.3.4](./tasks.md#p-0-3-4) | Storage 生命周期与 Cookie/Session/Token 分工 |
| [0.1.5](./tasks.md#p-0-1-5) | 移动端经验可迁移项与浏览器边界 | [0.3.5](./tasks.md#p-0-3-5) | DNS 查询、Timing 阶段与 CDN 缓存边界 |
| [0.2.1](./tasks.md#p-0-2-1) | 本机 Node/npm 版本、锁文件与脚本 | [0.3.6](./tasks.md#p-0-3-6) | TLS 证书链、传输加密与应用授权区分 |
| [0.2.2](./tasks.md#p-0-2-2) | 工作区配置、编辑器提示与 CLI 检查 | [0.3.7](./tasks.md#p-0-3-7) | 本地 CRUD、`204` 空体与内存重置 |
| [0.2.3](./tasks.md#p-0-2-3) | 含面板证据的可复现 DevTools 排障报告 | [0.3.8](./tasks.md#p-0-3-8) | WS 握手、消息帧、断连码与手动重连 |
| [0.2.4](./tasks.md#p-0-2-4) | 临时仓库 diff、选择暂存与本地提交 | [0.3.9](./tasks.md#p-0-3-9) | `fetch` 4 层失败模型与移动端网络库对照 |
| [0.2.5](./tasks.md#p-0-2-5) | Node/npm/Vite 分层与单锁文件流程 | | |

## 整体验收

- [ ] 19 个知识点均有对应观察记录或明确的“离线未验证”说明。
- [ ] 真实抓包、模拟日志与源码分析三类证据区分清楚，不互相冒充。
- [ ] 排错时能按传输异常、HTTP 状态、JSON 解析、业务/UI 四层分别定位，不靠关闭浏览器安全策略“绕过”。
- [ ] 完成后已清理演示存储键并停止自启服务，报告中无个人路径或真实凭据。

## 参考规范

- [Modern Web Guidance：HTML](https://developer.chrome.com/docs/modern-web-guidance/guides/html/html)
- [Modern Web Guidance：Accessibility](https://developer.chrome.com/docs/modern-web-guidance/guides/accessibility/accessibility)
- [Modern Web Guidance：Security](https://developer.chrome.com/docs/modern-web-guidance/guides/security/security)
