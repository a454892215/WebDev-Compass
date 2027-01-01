# 1.4 基础质量：兼容、无障碍、设计与失败体验

[返回阶段 1](../README.md) · [知识地图](../../../../knowledge-map/01-foundation-stages-0-2.md)

兼容性、无障碍、状态机和弱网/失败回退不是上线前才补的“附加题”，而是从第一张页面就应建立的基础工程习惯。

## 前置、目标与推荐顺序

- **前置要求**：掌握 1.1 HTML 与 1.2 基础 CSS 后即可学习 **1.4.1–1.4.3**；**1.4.4** 中的 `AbortController` 与 `fetch` 异步代码建议在学完 **1.3.2（Promise/async）与 1.3.5（Fetch）** 后回读并独立编写。
- **章节产出**：一份目标环境与降级说明、一份纯键盘/缩放/错误恢复走查记录、一张组件五态状态表，以及无 JS / 取消 / 故障重试的验证记录。

## 知识点索引

| 知识点 | 笔记 | 示例 | 练习 |
| --- | --- | --- | --- |
| 1.4.1 Web 标准、Baseline 与渐进增强 | [笔记](./1.4.1.standards-baseline.md) | [示例](../../../2-examples/01-web-fundamentals/1.4-quality-basics/1.4.1.standards-baseline-demo.html) | [练习](../../../3-exercises/01-web-fundamentals/1.4-quality-basics/1.4.1.standards-baseline.md) |
| 1.4.2 语义、键盘、焦点、缩放与对比度 | [笔记](./1.4.2.accessibility-foundations.md) | [示例](../../../2-examples/01-web-fundamentals/1.4-quality-basics/1.4.2.accessibility-foundations-demo.html) | [练习](../../../3-exercises/01-web-fundamentals/1.4-quality-basics/1.4.2.accessibility-foundations.md) |
| 1.4.3 从设计稿到可用页面：层级、内容与交互状态 | [笔记](./1.4.3.design-interaction-states.md) | [示例](../../../2-examples/01-web-fundamentals/1.4-quality-basics/1.4.3.design-interaction-states-demo.html) | [练习](../../../3-exercises/01-web-fundamentals/1.4-quality-basics/1.4.3.design-interaction-states.md) |
| 1.4.4 慢网、失败与无 JavaScript 时仍可理解的页面 *(异步部分 JS 回读)* | [笔记](./1.4.4.progressive-enhancement.md) | [示例](../../../2-examples/01-web-fundamentals/1.4-quality-basics/1.4.4.progressive-enhancement-demo.html) | [练习](../../../3-exercises/01-web-fundamentals/1.4-quality-basics/1.4.4.progressive-enhancement.md) |
