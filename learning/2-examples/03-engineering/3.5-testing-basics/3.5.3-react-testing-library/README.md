# 3.5.3 Vue Test Utils：挂载 Vue 3 组件并验证 props/emits — 示例运行指引

本节共享可执行实验工程 [quality-lab](../quality-lab/README.md)，通过纯 TypeScript `defineComponent` + `h` 组件演示 Vue Test Utils v2 的完整挂载、触发、事件断言与自动卸载链路。

## 运行命令

```bash
cd learning/2-examples/03-engineering/3.5-testing-basics/quality-lab
pnpm install --frozen-lockfile --ignore-scripts

# 仅运行 Vue 3 组件测试
pnpm exec vitest run tests/component.test.ts

# 或运行完整 Vitest 套件（含单元 + 组件）
pnpm test
```

## 关键文件与行号定位

- [vitest.config.ts](../quality-lab/vitest.config.ts)（第 4 行）：配置 `environment: 'jsdom'`，为 Vue Test Utils 提供模拟 DOM 环境。
- [src/TaskButton.ts](../quality-lab/src/TaskButton.ts)（第 1–19 行）：
  - 第 5 行：声明必填 `task` 属性（`Object as PropType<Task>`）；
  - 第 6 行：声明 `toggle` 事件及其参数运行时校验（正整数 `id`）；
  - 第 8–17 行：通过 `h('button', ...)` 渲染原生按钮，绑定 `aria-pressed` 与 `onClick`。
- [tests/component.test.ts](../quality-lab/tests/component.test.ts)（第 1–15 行）：
  - 第 4 行：`enableAutoUnmount(afterEach)` 自动卸载每个用例的组件树；
  - 第 7–11 行：`mount`、`await trigger('click')`、断言 `emitted('toggle')` 为 `[[7]]` 且原对象 `task.done` 仍为 `false`；
  - 第 12–14 行：`await setProps(...)` 模拟父级更新状态后，断言 `aria-pressed` 变为 `'true'`、文案切换为 `'撤销：组件练习'`。

## 预期输出摘要

```text
 ✓ tests/component.test.ts (1 test)
   ✓ 组件展示props并发出领域id，不改父数据

 Test Files  1 passed (1)
      Tests  1 passed (1)
```

[返回理论笔记](../../../../1-notes/03-engineering/3.5-testing-basics/3.5.3.react-testing-library.md) · [前往独立练习](../../../../3-exercises/03-engineering/3.5-testing-basics/3.5.3.react-testing-library.md)
