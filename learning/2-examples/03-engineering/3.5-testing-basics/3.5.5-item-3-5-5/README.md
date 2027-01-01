# 3.5.5 覆盖率与测试边界：用报告发现遗漏而非追逐数字 — 示例运行指引

本节共享可执行实验工程 [quality-lab](../quality-lab/README.md)，通过 `@vitest/coverage-v8` 生成控制台与 JSON 摘要报告，观察语句、分支、函数、行四项指标及未命中分支的具体行号。

## 运行命令

```bash
cd learning/2-examples/03-engineering/3.5-testing-basics/quality-lab
pnpm install --frozen-lockfile --ignore-scripts

# 运行全部 Vitest 用例并输出覆盖率报告与阈值校验
pnpm coverage
```

## 关键文件与行号定位

- [vitest.config.ts](../quality-lab/vitest.config.ts)（第 6–11 行）：
  - `provider: 'v8'`：使用 Node V8 原生覆盖率引擎；
  - `include: ['src/domain.ts', 'src/service.ts', 'src/TaskButton.ts']`：显式固定统计分母；
  - `reporter: ['text', 'json-summary']`：同时输出终端表格与 `coverage/coverage-summary.json`；
  - `thresholds: { statements: 80, branches: 75, functions: 80, lines: 80 }`：设置回归下限。
- [src/domain.ts](../quality-lab/src/domain.ts)（第 28–29 行）：`if (!checked) throw new Error('缺少条目')` 是类型收窄防御分支，导致本工程语句与分支非 100%，适合结合源码判断“是否值得硬凑 100%”。
- [src/main.ts](../quality-lab/src/main.ts)（第 1–49 行）：刻意不在 Vitest `include` 分母中，改由 [e2e/tasks.spec.ts](../quality-lab/e2e/tasks.spec.ts) 在真实浏览器验收。

## 预期输出摘要

执行 `pnpm coverage` 跑完 3 个测试文件共 14 项测试后，汇总指标为（与本轮实测记录 `docs/audits/stage-3-quality-runtime.json` 一致）：

| 指标 | 已覆盖 / 总计 | 百分比 | 阈值下限 |
| --- | --- | --- | --- |
| Statements（语句） | 27 / 28 | `96.42%` | 80% |
| Branches（分支） | 28 / 30 | `93.33%` | 75% |
| Functions（函数） | 12 / 12 | `100%` | 80% |
| Lines（行） | 21 / 21 | `100%` | 80% |

> 注意：该数字只代表 `include` 中的 3 个模块，不代表全工程或浏览器交互已 100% 覆盖。

[返回理论笔记](../../../../1-notes/03-engineering/3.5-testing-basics/3.5.5.item-3-5-5.md) · [前往独立练习](../../../../3-exercises/03-engineering/3.5-testing-basics/3.5.5.item-3-5-5.md)
