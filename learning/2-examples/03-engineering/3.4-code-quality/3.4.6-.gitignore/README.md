# 3.4.6 Git ignore 与 npm 打包：分别核对跟踪范围和发布产物 — 示例运行指引

本节共享可执行实验工程 [quality-lab](../../3.5-testing-basics/quality-lab/README.md)，通过临时 Git 仓库与临时 npm 包的 `npm pack --dry-run` 演示两套忽略机制的差异（绝不向远端发布任何包，也不使用任何真实凭据）。

## 运行命令

```bash
cd learning/2-examples/03-engineering/3.5-testing-basics/quality-lab
pnpm install --frozen-lockfile --ignore-scripts

# 1. 运行工具核验脚本（含 Git 已跟踪陷阱 + npm pack dry-run 对比）
pnpm verify:tools

# 2. 在当前实验工程核对 .gitignore 对指定路径的命中规则（只读命令）
git check-ignore -v dist/ coverage/ .cache/
```

## 关键文件与行号定位

- [.gitignore](../../3.5-testing-basics/quality-lab/.gitignore)（第 1–6 行）：排除 `node_modules/`、`dist/`、`coverage/`、`test-results/`、`playwright-report/`、`.cache/`。
- [package.json](../../3.5-testing-basics/quality-lab/package.json)（第 4 行）：声明 `"private": true`，防止实验工程被误发布到 npm。
- [verify-tools.mjs](../../3.5-testing-basics/quality-lab/verify-tools.mjs)（第 223–230、241–265 行）：
  - 第 223–230 行：把已经提交过的 `sample.js` 追加进 `.gitignore`，通过 `git ls-files sample.js` 证明它依然留在 Git 索引中；
  - 第 241–265 行：在临时打包目录放入无害占位文件 `dummy-secret.txt`（内容为 `DEMO_ONLY_NOT_A_SECRET`），仅把它写入 `.gitignore` 而新建的 `.npmignore` 只排除了 `notes.txt`；运行 `npm pack --dry-run --json --ignore-scripts` 证明 `dummy-secret.txt` 确实进入了产物清单，补齐规则后再次 dry-run 确认已移除。

## 预期输出摘要

1. `pnpm verify:tools` 输出 `Quality tool checks: 9 passed`，本节对应的两项为：
   - `Git ignore does not untrack existing source` → `passed`
   - `npm pack dry run proves npmignore and gitignore differ` → `passed`（`Only harmless DEMO_ONLY fixture; no archive published`）
2. `git check-ignore -v dist/ coverage/ .cache/`：逐行显示命中的 `.gitignore` 文件路径与行号。

[返回理论笔记](../../../../1-notes/03-engineering/3.4-code-quality/3.4.6..gitignore.md) · [前往独立练习](../../../../3-exercises/03-engineering/3.4-code-quality/3.4.6..gitignore.md)
