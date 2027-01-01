# 3.5.4 Playwright：用可访问定位和条件等待验收用户流程 — 示例运行指引

本节共享可执行实验工程 [quality-lab](../quality-lab/README.md)，由 Playwright 自动拉起本地 Vite 服务并在真实 Chrome 的桌面与移动两个视口下验收原生页面交互。

## 运行命令

```bash
cd learning/2-examples/03-engineering/3.5-testing-basics/quality-lab
pnpm install --frozen-lockfile --ignore-scripts

# 1. 运行全部 E2E 项目（desktop 1440×900 + mobile-viewport 390×844）
pnpm test:e2e

# 2. 仅运行移动视口项目（排错时加快反馈）
pnpm exec playwright test --project=mobile-viewport

# 3. 若本机 Chrome 路径不同，可通过环境变量指定
CHROME_PATH="/path/to/chrome" pnpm test:e2e
```

> 说明：如未安装本机 Chrome，可先按官方方式执行 `pnpm exec playwright install chromium`；`pnpm test:e2e` 会自动启停 `127.0.0.1:4203`，不要手动提前占用该端口。

## 关键文件与行号定位

- [playwright.config.ts](../quality-lab/playwright.config.ts)（第 1–25 行）：
  - 第 3、11–14 行：优先使用 `CHROME_PATH` 或本机 Chrome，无则回退默认浏览器；
  - 第 16–19 行：配置 `desktop`（`1440×900`）与 `mobile-viewport`（`390×844`）两个项目；
  - 第 20–24 行：`webServer` 自动执行 `pnpm dev` 并等待 `http://127.0.0.1:4203` 就绪。
- [index.html](../quality-lab/index.html)（第 14–23 行）：语义表单结构（`<label for="title">任务标题</label>`、`<button type="submit">添加任务</button>`、`<p id="status" role="status">`、`<ul id="tasks">`）。
- [src/main.ts](../quality-lab/src/main.ts)（第 17–49 行）：用 `button.textContent` 安全渲染标题（避免 `innerHTML` 注入）、通过事件委托调用 `toggleTask` 并同步 `aria-pressed`。
- [e2e/tasks.spec.ts](../quality-lab/e2e/tasks.spec.ts)（第 1–28 行）：监听 `pageerror`，输入 `<b>独立任务</b>`，断言无 `<b>` 注入节点、完成/撤销 `aria-pressed` 切换及 `scrollWidth <= innerWidth + 1`。

## 预期输出摘要

```text
Running 2 tests using 1 worker

  ✓  1 [desktop] › e2e/tasks.spec.ts:2:1 › 用户添加、完成、撤销并保留文本安全
  ✓  2 [mobile-viewport] › e2e/tasks.spec.ts:2:1 › 用户添加、完成、撤销并保留文本安全

  2 passed
```

[返回理论笔记](../../../../1-notes/03-engineering/3.5-testing-basics/3.5.4.playwright.md) · [前往独立练习](../../../../3-exercises/03-engineering/3.5-testing-basics/3.5.4.playwright.md)
