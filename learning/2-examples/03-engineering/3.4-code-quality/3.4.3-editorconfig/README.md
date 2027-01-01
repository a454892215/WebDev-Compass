# 3.4.3 EditorConfig：约定编辑器缩进、换行与编码 — 示例运行指引

本节共享可执行实验工程 [quality-lab](../../3.5-testing-basics/quality-lab/README.md)，通过支持 `.editorconfig` 的工具 API 实测读取效果，避免空谈“编辑器看起来生效了”。

## 运行命令

```bash
cd learning/2-examples/03-engineering/3.5-testing-basics/quality-lab
pnpm install --frozen-lockfile --ignore-scripts

# 1. 运行工具核验脚本（在隔离临时目录验证 indent_size = 4 被 Prettier 正确读取）
pnpm verify:tools

# 2. 直接查看实验工程根目录 .editorconfig 的实际内容
cat .editorconfig
```

## 关键文件与行号定位

- [.editorconfig](../../3.5-testing-basics/quality-lab/.editorconfig)（第 1–11 行）：
  - 第 1 行 `root = true` 阻断向父目录继续查找；
  - 第 3–8 行 `[*]` 设定 UTF-8、LF、末尾换行、2 空格缩进；
  - 第 10–11 行 `[*.md]` 覆盖 `trim_trailing_whitespace = false`，保护 Markdown 行尾双空格换行语法。
- [verify-tools.mjs](../../3.5-testing-basics/quality-lab/verify-tools.mjs)（第 101–121 行）：在操作系统临时目录生成独立 `.editorconfig`（设置 `indent_size = 4`）与 `sample.js`，调用 `prettier.resolveConfig(sample, { editorconfig: true })` 断言解析出 `tabWidth === 4`，并实际格式化出 4 空格缩进代码，测试结束后清理临时目录。

## 预期输出摘要

1. `pnpm verify:tools`：终端输出 `Quality tool checks: 9 passed`。
2. 对应核验项 `EditorConfig is consumed by a supporting tool` 详情为：
   - `Prettier resolves tabWidth=4; does not prove editor plugin/UI`
   - 明确区分了“支持工具 CLI 可复现解析”与“任意个人 IDE 插件保存行为（本轮未测）”的证据边界。

[返回理论笔记](../../../../1-notes/03-engineering/3.4-code-quality/3.4.3.editorconfig.md) · [前往独立练习](../../../../3-exercises/03-engineering/3.4-code-quality/3.4.3.editorconfig.md)
