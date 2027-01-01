# 0.3.8 WebSocket 迷你示例

对应笔记：[0.3.8 WebSocket](../../../../1-notes/00-environment/0.3-network-basics/0.3.8.websocket.md) · [阶段 0 示例入口](../../README.md)

零依赖 Node.js 教学服务：在同一端口提供聊天页面，并支持通过 HTTP `101` Upgrade 握手升级为 WebSocket 广播室。

## 运行方式

```bash
cd learning/2-examples/00-environment/0.3-network-basics/0.3.8.websocket-demo
node server.js
```

启动后在浏览器打开 `http://127.0.0.1:3788`，再新开一个标签页访问同一地址，模拟双客户端实时广播。

## 观察要点

1. 打开 DevTools → **Network** → 筛选 **WS**：确认建立连接只有 **1 次 `101 Switching Protocols`** 握手，后续收发多条消息都出现在 **Messages / Frames** 里，而非重复发起 HTTP 请求。
2. 在一个标签页发送消息，观察另一标签页即时收到广播。
3. 对比两种断开方式：
   - 点击页面里的 **「主动断开 (`ws.close(1000)`)」** → 观察正常关闭码 `1000` 与 `readyState` 变为 `3 (CLOSED)`。
   - 保持连接状态，在终端按 `Ctrl+C` 停止 `server.js` → 观察异常断开码 `1006`。
4. 重启 `node server.js` 后，观察旧连接不会自动复活，点击 **「连接 / 重连」** 创建新 `WebSocket` 实例恢复通信。

## 教学边界

- 本服务仅监听本机 `127.0.0.1`，演示小型完整文本帧广播与浏览器 `open` / `message` / `close` 生命周期，**请勿用于生产**。
- 生产环境应使用成熟服务端库（如 `ws`），并补齐 `wss://`、握手 `Origin` 校验、身份鉴权、应用层心跳、指数退避重连与限流。
