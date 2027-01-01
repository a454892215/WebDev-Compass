# 3.4.1 ESLint：用 flat config 检查代码质量 — 示例运行指引

本节共享可执行实验工程 [quality-lab](../../3.5-testing-basics/quality-lab/README.md)，通过真实 ESLint v10 CLI 与负例验证，而不是静态假终端页面。

## 运行命令

从仓库根目录进入实验工程并安装锁定依赖（只需首次执行安装）：

```bash
cd learning/2-examples/03-engineering/3.5-testing-basics/quality-lab
pnpm install --frozen-lockfile --ignore-scripts

# 1. 对正常源码与测试跑 ESLint
pnpm lint

# 2. 对照运行 TypeScript 类型检查（验证两者职责分离）
pnpm typecheck

# 3. 运行含受控失败负例的工具核验脚本
pnpm verify:tools
```

> 工作目录必须是 `quality-lab`；无需在主学习仓库安装任何 Git hooks。

## 关键文件与行号定位

- [eslint.config.mjs](../../3.5-testing-basics/quality-lab/eslint.config.mjs)（第 1–7 行）：最小 flat config——第 4 行全局忽略 `dist/**`、`coverage/**`、`test-results/**`，第 5–6 行依次组合 `js.configs.recommended` 与 `...tseslint.configs.recommended`。
- [package.json](../../3.5-testing-basics/quality-lab/package.json)（第 11–12、22、27、32–33 行）：`typecheck` 与 `lint` 拆分为独立脚本，并固定 `eslint@10.15.0`、`typescript-eslint@8.74.0` 与 `typescript@6.0.3` 兼容版本组合。
- [src/domain.ts](../../3.5-testing-basics/quality-lab/src/domain.ts)（第 1–38 行）：通过 `pnpm lint` 与 `pnpm typecheck` 的干净 TypeScript 源码样本。
- [verify-tools.mjs](../../3.5-testing-basics/quality-lab/verify-tools.mjs)（第 45–81 行）：
  - 第 45–70 行向 `.cache/type-error.ts` 写入 `export const count: number = "wrong"`，用 `tsc --ignoreConfig --noEmit --strict` 确认触发 `TS2322` 并返回非零；
  - 第 72–81 行向 `.cache/lint-error.ts` 写入 `debugger`，直接调用 `eslint` 确认命中 `no-debugger` 并返回非零。

## 预期输出摘要

1. `pnpm lint` 与 `pnpm typecheck`：均以退出码 `0` 静默通过（无错误输出）。
2. `pnpm verify:tools`：终端输出 `Quality tool checks: 9 passed`，并更新核验报告，其中与本节相关的两项为：
   - `typechecker rejects incompatible assignment` → `passed`（`TS2322, expected nonzero`）
   - `ESLint flat config catches debugger` → `passed`（`Actual no-debugger error`）

> 说明：负例测试要求“观察到预期非零退出码”才记通过，脚本不会污染正常源码目录。

[返回理论笔记](../../../../1-notes/03-engineering/3.4-code-quality/3.4.1.eslint.md) · [前往独立练习](../../../../3-exercises/03-engineering/3.4-code-quality/3.4.1.eslint.md)
