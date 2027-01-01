# 3.4.4 Husky + lint-staged：在暂存文件上执行提交前检查 — 示例运行指引

本节共享可执行实验工程 [quality-lab](../../3.5-testing-basics/quality-lab/README.md)。为保护主学习仓库不被写入 `core.hooksPath` 或产生脏提交，所有 Git hook 实测都在 `verify-tools.mjs` 动态创建的临时 Git 仓库中完成并自动销毁。

## 运行命令

```bash
cd learning/2-examples/03-engineering/3.5-testing-basics/quality-lab
pnpm install --frozen-lockfile --ignore-scripts

# 1. 运行隔离临时仓库的 Husky + lint-staged 拦截与放行验证
pnpm verify:tools

# 2. 确认主学习仓库本地配置未被改写（应为空或保持你原有设置）
git config --local --get core.hooksPath || echo "(未设置本地 core.hooksPath)"
```

> 切勿在主学习仓库根目录执行 `husky init`。

## 关键文件与行号定位

- [package.json](../../3.5-testing-basics/quality-lab/package.json)（第 28、30 行）：锁定 `husky@9.1.7` 与 `lint-staged@17.6.2`，且刻意不提供自动改写主仓库的 `prepare` 脚本。
- [verify-tools.mjs](../../3.5-testing-basics/quality-lab/verify-tools.mjs)（第 144–222 行）：
  - 第 144–156 行：在临时目录 `git init`，软链 `node_modules` 并写入最小 `eslint.config.mjs`（`no-debugger: 'error'`）；
  - 第 158–173 行：生成 `lint-staged.config.mjs` 与 `.husky/pre-commit`，执行 `husky/bin.js`，断言该临时仓库的 `core.hooksPath === '.husky/_'`；
  - 第 174–202 行：暂存含 `debugger` 的 `sample.js`，尝试 `git commit` 并断言进程非零退出且输出命中 `no-debugger`；
  - 第 203–222 行：修复 `sample.js` 为 `export const ok = true`、重新 `git add` 后再次提交，断言 `git rev-list --count HEAD === '1'`。

## 预期输出摘要

1. `pnpm verify:tools` 输出 `Quality tool checks: 9 passed`。
2. 对应核验项 `Husky plus lint-staged blocks bad staged content and accepts repair` 记录 `passed`，详情注明 `Only isolated temporary repo; main hooks unchanged`。
3. 临时仓库测试通过后在 `finally` 块自动删除，主仓库工作区与 `git log` 保持干净。

[返回理论笔记](../../../../1-notes/03-engineering/3.4-code-quality/3.4.4.husky.md) · [前往独立练习](../../../../3-exercises/03-engineering/3.4-code-quality/3.4.4.husky.md)
