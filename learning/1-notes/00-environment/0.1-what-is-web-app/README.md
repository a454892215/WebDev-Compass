# 0.1 Web 页面、浏览器与服务器如何协作

<a id="01-web-应用是什么"></a>

> [← 返回阶段 0](../README.md) · [← 返回知识库地图](../../../../knowledge-map/01-foundation-stages-0-2.md#01-web-应用是什么)

在进入 HTML、CSS、JavaScript 之前，需要先建立对 **Web 应用整体运作方式** 的正确心智模型。本节涵盖 Web 世界最基本的五个概念。

## 知识点列表

| 序号 | 知识点 | 笔记 | 示例 |
| --- | --- | --- | --- |
| 0.1.1 | 客户端—服务器（C/S）模型与请求—响应循环 | [0.1.1.client-server-model.md](./0.1.1.client-server-model.md) | [0.1.1.request-response-demo.html](../../../2-examples/00-environment/0.1-what-is-web-app/0.1.1.request-response-demo.html) |
| 0.1.2 | 浏览器的角色：HTML/CSS/JS 解析、渲染、执行 | [0.1.2.browser-role.md](./0.1.2.browser-role.md) | [示例](../../../2-examples/00-environment/0.2-dev-environment/0.2.3.devtools-demo.html) |
| 0.1.3 | 单页应用（SPA）与多页应用（MPA）的区别与适用场景 | [0.1.3.spa-vs-mpa.md](./0.1.3.spa-vs-mpa.md) | [0.1.3.spa-vs-mpa-demo.html](../../../2-examples/00-environment/0.1-what-is-web-app/0.1.3.spa-vs-mpa-demo.html) |
| 0.1.4 | 同源策略与跨域问题的来源 | [0.1.4.same-origin-policy.md](./0.1.4.same-origin-policy.md) | [0.1.4.same-origin-demo.html](../../../2-examples/00-environment/0.1-what-is-web-app/0.1.4.same-origin-demo.html) |
| 0.1.5 | 移动端与 Web 开发对照：运行环境、导航、接口与安全边界 | [0.1.5.mobile-comparison.md](./0.1.5.mobile-comparison.md) | [示例](../../../2-examples/00-environment/0.3-network-basics/0.3.7.rest-api-demo/README.md) |

## 学习建议

先跟踪一次请求，再观察浏览器如何把响应内容变成页面。接着对比不同的导航方式，判断网页脚本可以读取哪些响应。最后用移动端案例检验这些判断。没有移动端经验也可以按案例提供的条件作答。

## 学完后自测

- [ ] 能画出文档加载和接口请求的方向，并举出无需发送请求的操作。
- [ ] 能解释浏览器如何解析 HTML、计算样式、绘制页面并执行脚本。
- [ ] 能区分文档导航、单页应用的视图切换和页内定位，并为两种应用各选一个合适场景。
- [ ] 能比较两个网址的源，判断脚本能否读取跨源响应，并指出许可由哪一方提供。
- [ ] 能对照移动端与 Web 的运行环境和导航方式，解释共用接口时仍要验证哪些浏览器限制。
