# 0.2.2 VS Code / Cursor 工作区配置示例

对应笔记：[0.2.2 VS Code / Cursor 与插件](../../../../1-notes/00-environment/0.2-dev-environment/0.2.2.vs-code-cursor.md)

本目录提供一套前端项目常用的编辑器共享配置模板，并附带故意写乱缩进的 [sample.html](./sample.html)，用于验证保存自动格式化与工作区设置优先级。

## 文件说明

| 文件 | 作用 |
| --- | --- |
| `.vscode/extensions.json` | 团队推荐扩展列表，打开工作区时提示安装 |
| `.vscode/settings.json` | 工作区设置：启用保存格式化、默认使用 Prettier、统一 2 空格与 LF 换行 |
| `.editorconfig` | 跨编辑器通用基础格式约定（缩进、UTF-8、行尾换行） |
| `.prettierrc` | Prettier 格式化规则（编辑器扩展与终端 CLI 共用） |
| `sample.html` | 内含故意写乱缩进的 HTML 样本，用于测试 Format on Save |

## 使用步骤（建议复制到临时目录练习）

```bash
editor_dir=$(mktemp -d /tmp/vscode-drill.XXXXXX) &&
  cp -R learning/2-examples/00-environment/0.2-dev-environment/0.2.2.vscode-config/. "$editor_dir/" &&
  printf "%s\n" "$editor_dir"
```

1. 用 VS Code 或 Cursor 打开命令成功后输出的目录（将它作为工作区根目录）。
2. 若右下角弹出「安装推荐扩展」，点击安装（核心需要 **Prettier - Code formatter** 与 **EditorConfig for VS Code**）。
3. 打开副本里的 `sample.html`，可以看到 `<main>` 内部缩进凌乱；按 `Cmd + S`（Windows 为 `Ctrl + S`）或 `Shift + Option + F`，观察 Prettier 自动整理缩进与空行。
4. 预览页面：可在编辑器里右键 `sample.html` → **Open with Live Server**，或在仓库根目录运行 `node learning/2-examples/00-environment/server.mjs` 后访问 `http://127.0.0.1:4180/learning/2-examples/00-environment/0.2-dev-environment/0.2.2.vscode-config/sample.html`。

## 重要说明：为什么 ESLint 此时不会报错？

本最小示例**没有安装 `eslint` 依赖，也没有 `eslint.config.js` 规则文件**：

- **Prettier 格式化**在安装扩展后即可直接生效（依赖 `.prettierrc` 与 `.vscode/settings.json`）。
- **ESLint 实时检查**必须在项目内安装 `eslint` 并提供配置文件后才会激活（阶段 3.4 工程化配置中会完整演示）。即使装了 ESLint 扩展、Problems 面板显示 0 个问题，也不代表代码通过了 ESLint 检查，可在底部 `Output → ESLint` 面板核对实际状态。
