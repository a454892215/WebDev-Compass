# 阶段 0：Web 开发环境、浏览器与 HTTP 基础

> [返回知识地图](../../../knowledge-map/01-foundation-stages-0-2.md#阶段-0环境与心智模型)

## 前置、目标与产出

- **前置**：具备基础编程、终端和文件操作经验即可，无需先会 HTML/CSS/JS、Vue 或 Nuxt。本阶段示例里出现的 DOM 和 `fetch` 代码只用来“看现象”，语法和手写实现留到阶段 1–2。
- **学习目标**：理清浏览器与服务器的职责边界，能启动本地教学服务并用 DevTools 读懂 URL、HTTP 请求与响应证据，识别浏览器特有的同源策略、存储和认证边界。
- **阶段产出**：按 [阶段 0 综合实践](../../4-practice/00-environment/README.md) 整理一份自己的环境与网络观察报告（`environment-observations.md`），记录真实命令、抓包证据与边界结论。

## 推荐学习顺序

| 顺序 | 小节 | 解决的核心问题 |
| --- | --- | --- |
| 1 | [0.1 Web 应用模型](./0.1-what-is-web-app/README.md) | 浏览器和服务器怎么分工？SPA/MPA、同源策略与移动端有何不同？ |
| 2 | [0.2 开发环境](./0.2-dev-environment/README.md) | Node、包管理器、编辑器、DevTools 和 Git 各自负责哪一层？ |
| 3 | [0.3 网络基础](./0.3-network-basics/README.md) | URL、HTTP/HTTPS、Cookie/Session、DNS/TLS、REST 与 WebSocket 怎么运转？ |

建议先通读 **0.1** 建立全局心智模型，再用 **0.2** 配好环境并学会看 DevTools，最后带着抓包工具逐个观察 **0.3** 的网络协议与状态机制。运行本地交互示例前，先看 [阶段 0 本地示例启动说明](../../2-examples/00-environment/README.md)。
