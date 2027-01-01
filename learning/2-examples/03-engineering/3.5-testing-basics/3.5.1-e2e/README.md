# 3.5.1 测试分层：单元、组件与端到端如何配合 — 示例运行指引

本节共享可执行实验工程 [quality-lab](../quality-lab/README.md)，按“纯逻辑单元 → Vue 组件契约 → 真实浏览器端到端”三层依次运行，直观对比每层的速度与验证范围。

## 运行命令

```bash
cd learning/2-examples/03-engineering/3.5-testing-basics/quality-lab
pnpm install --frozen-lockfile --ignore-scripts

# 1. 运行单元测试 + 组件测试（Vitest，毫秒到秒级）
pnpm test

# 2. 运行真实 Chrome 端到端测试（Playwright，自动启停 Vite 并在双视口各跑一次）
pnpm test:e2e
```

> 若其他机器没有默认 macOS Chrome 路径，请通过 `CHROME_PATH=/path/to/chrome pnpm test:e2e` 指定，或运行 `pnpm exec playwright install chromium`。

## 关键文件与行号定位

- 单元测试层：
  - [tests/domain.test.ts](../quality-lab/tests/domain.test.ts)（第 1–35 行）：测试 `decodeTasks`、`addTask`、`toggleTask` 的 10 条边界与不可变性用例。
  - [tests/service.test.ts](../quality-lab/tests/service.test.ts)（第 1–42 行）：用 `vi.fn()` 注入假 `fetcher`，覆盖成功、HTTP 503、断网、坏 JSON 与非法结构 3 组用例。
- 组件测试层：
  - [tests/component.test.ts](../quality-lab/tests/component.test.ts)（第 1–15 行）：在 `jsdom` 中挂载 `TaskButton`，验证初始渲染、`emit('toggle')` 与 `setProps` 更新。
- 端到端测试层：
  - [e2e/tasks.spec.ts](../quality-lab/e2e/tasks.spec.ts)（第 1–28 行）：在真实 Chrome 验证表单提交、XSS 转义、`aria-pressed`、无横向溢出与 `pageerror` 为空。

## 预期输出摘要

1. `pnpm test`：
   ```text
   Test Files  3 passed (3)
        Tests  14 passed (14)
   ```
   （`domain.test.ts` 10 项 + `service.test.ts` 3 项 + `component.test.ts` 1 项）
2. `pnpm test:e2e`：
   ```text
   ✓ [desktop] › e2e/tasks.spec.ts:2:1 › 用户添加、完成、撤销并保留文本安全
   ✓ [mobile-viewport] › e2e/tasks.spec.ts:2:1 › 用户添加、完成、撤销并保留文本安全
   2 passed
   ```

[返回理论笔记](../../../../1-notes/03-engineering/3.5-testing-basics/3.5.1.e2e.md) · [前往独立练习](../../../../3-exercises/03-engineering/3.5-testing-basics/3.5.1.e2e.md)
