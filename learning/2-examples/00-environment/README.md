# 阶段 0 示例运行入口

阶段 0 的交互式 HTML 示例（尤其是请求、DevTools 与 CORS 演示）需要通过本地 HTTP 服务打开，**不要直接双击 `file://` 或用 Live Server 打开**（否则 `/stage0-api/*` 接口不可用，且跨源端口不会启动）。

## 1. 启动双端口教学服务（覆盖 0.1 / 0.2 / 0.3 大多数示例）

```bash
# 在仓库根目录执行；同时启动 4180（主页面源）与 4181（跨源目标），Ctrl+C 一起关闭
node learning/2-examples/00-environment/server.mjs
```

启动后在浏览器访问：

- **0.1.1 请求—响应**：`http://127.0.0.1:4180/learning/2-examples/00-environment/0.1-what-is-web-app/0.1.1.request-response-demo.html`
- **0.1.3 SPA vs MPA**：`http://127.0.0.1:4180/learning/2-examples/00-environment/0.1-what-is-web-app/0.1.3.spa-vs-mpa-demo.html`
- **0.1.4 同源策略与 CORS**：`http://127.0.0.1:4180/learning/2-examples/00-environment/0.1-what-is-web-app/0.1.4.same-origin-demo.html`
- **0.2.3 Chrome DevTools**：`http://127.0.0.1:4180/learning/2-examples/00-environment/0.2-dev-environment/0.2.3.devtools-demo.html`
- **0.3.1 URL 解析**：`http://127.0.0.1:4180/learning/2-examples/00-environment/0.3-network-basics/0.3.1.url-parse-demo.html`
- **0.3.2 HTTP 方法与状态码**：`http://127.0.0.1:4180/learning/2-examples/00-environment/0.3-network-basics/0.3.2.http-methods-demo.html`
- **0.3.4 Cookie 与 Storage**：`http://127.0.0.1:4180/learning/2-examples/00-environment/0.3-network-basics/0.3.4.storage-demo.html`

> 注意：请使用 **`127.0.0.1`** 而非 `localhost` 访问，因为 `4181` 的 CORS 允许源固定为 `http://127.0.0.1:4180`。若端口冲突，可通过环境变量 `STAGE0_PORT`、`STAGE0_CROSS_PORT` 调整（跨源示例页支持查询参数 `?crossPort=你的端口`）。

## 2. 独立启动的专项示例

| 示例 | 说明 |
| --- | --- |
| [0.2.1 package-demo](./0.2-dev-environment/0.2.1.package-demo/README.md) | 本地 Node / npm 脚本与锁文件示例 |
| [0.2.2 vscode-config](./0.2-dev-environment/0.2.2.vscode-config/README.md) | 编辑器工作区格式化与配置示例 |
| [0.2.4 git-workflow](./0.2-dev-environment/0.2.4.git-workflow.md) | 临时仓库 Git 演练步骤 |
| [0.3.7 REST 教学服务](./0.3-network-basics/0.3.7.rest-api-demo/README.md) | 零依赖本地内存 CRUD 服务（默认端口 `3787`） |
| [0.3.8 WebSocket 教学服务](./0.3-network-basics/0.3.8.websocket-demo/README.md) | 零依赖本地广播聊天服务（默认端口 `3788`） |

## 3. 实验边界提示

- `server.mjs` 仅监听本机 `127.0.0.1`，提供 HTTP/1.1 静态文件与确定性 `/stage0-api/*` 回显接口（POST 不落库），不依赖公网 API。
- DNS/CDN、TLS 证书与 HTTP/2/3 观察请按对应清单选择可访问的公开 HTTPS 站点；离线环境下可只记录本地证据并把外网项标为“未验证”。
