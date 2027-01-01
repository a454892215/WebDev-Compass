# 3.4.2 Prettier：统一排版并用 check 阻止漂移 — 示例运行指引

本节共享可执行实验工程 [quality-lab](../../3.5-testing-basics/quality-lab/README.md)，演示 `--check` 只读校验、`--write` 本地修复与忽略清单的真实 CLI 行为。

## 运行命令

```bash
cd learning/2-examples/03-engineering/3.5-testing-basics/quality-lab
pnpm install --frozen-lockfile --ignore-scripts

# 1. 只读格式门禁（不会改动磁盘文件）
pnpm format:check

# 2. 查看单个文件是否被忽略或匹配到的解析器
pnpm exec prettier --file-info src/domain.ts

# 3. 运行含未格式化负例的工具核验脚本
pnpm verify:tools
```

如需体验 `--write`，请先对副本文件操作，避免在主实验工程留下无关改动：

```bash
pnpm exec prettier --write .cache/format-error.ts
```

## 关键文件与行号定位

- [.prettierrc.json](../../3.5-testing-basics/quality-lab/.prettierrc.json)（第 1 行）：声明 `"semi": false`、`"singleQuote": true`、`"trailingComma": "all"`。
- [package.json](../../3.5-testing-basics/quality-lab/package.json)（第 13、31 行）：`format:check` 脚本显式列明检查路径 `src tests e2e *.ts *.mjs *.json index.html`，版本锁定 `prettier@3.10.1`。
- [verify-tools.mjs](../../3.5-testing-basics/quality-lab/verify-tools.mjs)（第 82–99 行）：向 `.cache/format-error.ts` 写入未排版的 `const value={title:"demo"};`，使用 `--ignore-path /dev/null --check` 显式绕过 `.gitignore` 对 `.cache/` 的忽略，验证退出码非零且原文件内容未被改写。

## 预期输出摘要

1. `pnpm format:check`：逐项列出检查路径后输出：
   ```text
   Checking formatting...
   All matched files use Prettier code style!
   ```
2. `pnpm exec prettier --file-info src/domain.ts`：返回 `{ "ignored": false, "inferredParser": "typescript" }`。
3. `pnpm verify:tools`：输出 `Quality tool checks: 9 passed`，本节对应条目 `Prettier check rejects format without rewriting` 记录原文 `const value={title:"demo"};` 未被修改。

[返回理论笔记](../../../../1-notes/03-engineering/3.4-code-quality/3.4.2.prettier.md) · [前往独立练习](../../../../3-exercises/03-engineering/3.4-code-quality/3.4.2.prettier.md)
