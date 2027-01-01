# 0.3 网络基础（Web 开发者必备）

> [← 返回阶段 0](../README.md) · [← 返回知识库地图](../../../../knowledge-map/01-foundation-stages-0-2.md#03-网络基础web-开发者必备)

浏览器与服务器之间靠 **URL、HTTP(S)、DNS、TLS、Cookie/存储、REST、WebSocket** 这套网络栈协作。本节建立 Web 开发者日常调试与对接 API 所需的网络心智模型。

## 知识点列表

| 序号 | 知识点 | 笔记 | 示例 |
| --- | --- | --- | --- |
| 0.3.1 | URL 结构 | [0.3.1.url.md](./0.3.1.url.md) | [0.3.1.url-parse-demo.html](../../../2-examples/00-environment/0.3-network-basics/0.3.1.url-parse-demo.html) |
| 0.3.2 | HTTP/HTTPS：方法、状态码、头 | [0.3.2.http-https.md](./0.3.2.http-https.md) | [0.3.2.http-methods-demo.html](../../../2-examples/00-environment/0.3-network-basics/0.3.2.http-methods-demo.html) |
| 0.3.3 | HTTP/1.1、HTTP/2、HTTP/3 差异 | [0.3.3.http-http-http.md](./0.3.3.http-http-http.md) | [0.3.3.http-versions.md](../../../2-examples/00-environment/0.3-network-basics/0.3.3.http-versions.md) |
| 0.3.4 | Cookie / Session / Storage | [0.3.4.cookie-session-localstorage-sessionstorage.md](./0.3.4.cookie-session-localstorage-sessionstorage.md) | [0.3.4.storage-demo.html](../../../2-examples/00-environment/0.3-network-basics/0.3.4.storage-demo.html) |
| 0.3.5 | DNS 与 CDN | [0.3.5.dns.md](./0.3.5.dns.md) | [0.3.5.dns-cdn.md](../../../2-examples/00-environment/0.3-network-basics/0.3.5.dns-cdn.md) |
| 0.3.6 | TLS/SSL 与 HTTPS | [0.3.6.tls-ssl.md](./0.3.6.tls-ssl.md) | [0.3.6.tls-overview.md](../../../2-examples/00-environment/0.3-network-basics/0.3.6.tls-overview.md) |
| 0.3.7 | RESTful API 设计约定 | [0.3.7.restful-api.md](./0.3.7.restful-api.md) | [0.3.7.rest-api-demo/README.md](../../../2-examples/00-environment/0.3-network-basics/0.3.7.rest-api-demo/README.md) |
| 0.3.8 | WebSocket 与长连接 | [0.3.8.websocket.md](./0.3.8.websocket.md) | [0.3.8.websocket-demo/README.md](../../../2-examples/00-environment/0.3-network-basics/0.3.8.websocket-demo/README.md) |
| 0.3.9 | 📱 移动端对照 | [0.3.9.retrofit-okhttp-dio-fetch-axios.md](./0.3.9.retrofit-okhttp-dio-fetch-axios.md) | [0.3.7.rest-api-demo/README.md](../../../2-examples/00-environment/0.3-network-basics/0.3.7.rest-api-demo/README.md) |

## 学习建议

1. **0.3.1 → 0.3.2** 先打牢「地址 + 报文」基础，后续所有调试都依赖它们。
2. **0.3.3、0.3.5、0.3.6** 偏传输与基础设施：理解分层原理、会在 DevTools 中看指标即可，不必手写协议实现。
3. **0.3.4、0.3.7、0.3.8** 边读边跑本地示例，对照 DevTools Network / Application 面板观察真实变化。
4. **0.3.9** 有移动端背景时通读并做 4 层错误对照，把已有网络层经验平稳迁移到浏览器。

## 学完后自测

- [ ] **0.3.1**：能拆解任意 URL 的协议、主机、端口、路径、查询参数与锚点，并用 `URLSearchParams` 处理编码与同名参数
- [ ] **0.3.2**：能说出常见 HTTP 方法语义与 2xx / 3xx / 4xx / 5xx 状态码类别，并解释为何 `fetch` 对 4xx/5xx 不会自动抛错
- [ ] **0.3.3**：能说出 HTTP/1.1、HTTP/2、HTTP/3 的核心传输差异，并解释多路复用与资源体积为何是两个独立优化维度
- [ ] **0.3.4**：能说明 Cookie、服务端 Session、localStorage、sessionStorage 的分工与适用场景
- [ ] **0.3.5**：能说明 DNS 解析与 CDN 边缘缓存的分工，并读懂 DevTools Timing 瀑布图的主要阶段
- [ ] **0.3.6**：能解释 HTTPS 提供的三项保护（加密、完整性、身份认证）以及它不能替代的应用层安全边界
- [ ] **0.3.7**：能按 REST 约定设计 CRUD 接口，并在 `fetch` 中正确处理 `res.ok` 与 `204 No Content` 空响应体
- [ ] **0.3.8**：能区分 HTTP `101` 握手与后续 WebSocket 帧，并说出轮询、SSE 与 WebSocket 的选型边界
- [ ] **0.3.9**：能对照 `fetch` / `axios` 与 Retrofit / Dio 的 4 层失败处理、请求取消方式及浏览器特有的 CORS 约束
