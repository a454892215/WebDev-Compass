# 2.1 JavaScript 进阶交互实验

## 启动方式

在仓库根目录启动本地静态 HTTP 服务（不要直接双击用 `file://` 打开，否则浏览器会拦截 ES Modules 与 Web Worker 加载）：

```bash
python3 -m http.server 4191 --bind 127.0.0.1
```

随后在浏览器访问 `http://127.0.0.1:4191/learning/2-examples/02-javascript-browser/2.1-js-advanced/`，打开对应实验页。

- **零第三方依赖**：每个页面同时包含“标准实验（`#run` → `#output`，核心实现见 [experiments.mjs](./assets/experiments.mjs)）”与“分步观察 / 交互体验面板”。
- **推荐顺序**：`2.1.9 → 2.1.3 → 2.1.1 → 2.1.2 → 2.1.4 → 2.1.5 → 2.1.6 → 2.1.10 → 2.1.11`（`2.1.7`、`2.1.8` 按需体验）。

## 实验清单

| 编号 | 实验页面 | 交互亮点 |
| --- | --- | --- |
| 2.1.1 | [原型链：对象委托与属性遮蔽](./2.1.1.item-2-1-1-demo.html) | 实时操作属性遮蔽、删除回退与原型修改 |
| 2.1.2 | [this：由调用方式决定的接收者](./2.1.2.this-demo.html) | 一键切换 5 种调用方式并实时查看 `this` |
| 2.1.3 | [执行上下文、调用栈与异常展开](./2.1.3.item-2-1-3-demo.html) | 对比正常返回、异常展开与 `finally` 吞错 |
| 2.1.4 | [事件循环：任务、微任务与渲染机会](./2.1.4.event-loop-demo.html) | 对比同步长循环卡顿 vs `yieldToMain` 分片流畅点击 |
| 2.1.5 | [浅复制、structuredClone 与 JSON 序列化边界](./2.1.5.structuredclone-demo.html) | 实时改写副本并检查原对象、`Date`、`Map` 隔离状态 |
| 2.1.6 | [防抖与节流：频繁事件的调度与取消](./2.1.6.debounce-throttle-demo.html) | 实时打字对比原始触发、Trailing 防抖与 Leading 节流 |
| 2.1.7 | [柯里化与函数组合：小型可复用转换](./2.1.7.item-2-1-7-demo.html) | 自定义输入与最小长度，实时观察 `pipe` 与过滤工厂 |
| 2.1.8 | [模块化演进：理解旧格式，实际使用 ES Modules](./2.1.8.iife-commonjs-amd-es-modules-demo.html) | 动态 `import` 多次点击观察单例复用与累计 Live Binding |
| 2.1.9 | [严格模式：把隐式错误转为明确失败](./2.1.9.use-strict-demo.html) | 同页实测经典非严格脚本（`classic.js`）与 ESM 严格差异 |
| 2.1.10 | [资源生命周期与垃圾回收：先释放引用和订阅](./2.1.10.item-2-1-10-demo.html) | 手动模拟安全重复挂载 vs 漏清理导致监听叠加 |
| 2.1.11 | [移动端对照：浏览器事件循环、Dart isolate 与 RN 运行环境](./2.1.11.event-loop-flutter-event-queue-demo.html) | 向真实模块 Web Worker 发送自定义数组并验证无 DOM 与克隆隔离 |

> 说明：`2.1.8` 的 CommonJS/AMD 仅做概念对照，不伪造浏览器加载器；`2.1.11` 验证的是浏览器原生 Web Worker 行为，不代替真机 Dart/RN 运行时测试。
