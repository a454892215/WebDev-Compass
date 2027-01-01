# 0.2.1 package-demo

对应笔记：[0.2.1 Node.js 与包管理器](../../../../1-notes/00-environment/0.2-dev-environment/0.2.1.node.js.md)

这是一个不依赖浏览器、也不需要 Vite 的最小 Node.js 示例，用来直观理解 `package.json`、`package-lock.json`、`node_modules/` 与 `npm scripts` 的关系。

## 运行步骤

```bash
cd learning/2-examples/00-environment/0.2-dev-environment/0.2.1.package-demo
npm ci          # 若 node_modules 尚未安装，按锁文件严格安装；已存在时可跳过
npm start       # 执行 scripts.start（node index.js）
npm run info    # 执行 scripts.info，打印 Node 版本与系统平台
npm run hello   # 执行 scripts.hello，观察 shell 命令脚本
```

## 观察要点

1. **`npm ci` vs `npm install`**：
   - `npm ci` 严格按照 `package-lock.json` 还原精确版本（要求锁文件存在，且不会改写它），适合团队协作与 CI 干净复现。
   - `npm install` 会依据 `package.json` 解析并安装依赖（默认包含 `dependencies` 和 `devDependencies`），在版本声明变动时可能更新 `package-lock.json`。
2. **`scripts` 如何工作**：
   - `npm start` 是 `npm run start` 的简写，底层调用 `node index.js`。
   - `npm run hello` 会把 `"echo hello from npm script"` 交给系统 shell 执行。
3. **`dependencies` vs `devDependencies`**：
   - 本示例的 `chalk`（终端彩色输出）与 `dayjs`（时间格式化）都是 `index.js` 运行时直接 `import` 的包，因此写在 `dependencies` 中。
   - 后续阶段 3 引入的 `vite`、`eslint`、`prettier` 仅在开发、检查和构建阶段使用，会写在 `devDependencies` 中。
4. **`engines` 字段边界**：
   - 本示例 `package.json` 中的 `"node": ">=18"` 只表示代码最低兼容下限，不代表团队当前推荐版本；实际开发请使用官方维护中的 LTS 版本。

## 动手尝试（建议在副本目录操作）

- 打开 `index.js`，把 `dayjs().format('YYYY-MM-DD HH:mm:ss')` 改为其他格式（例如 `'YYYY/MM/DD HH:mm'`），重新运行 `npm start` 观察输出变化。
- 在 `package.json` 的 `scripts` 中新增一条命令，例如 `"greet": "echo ready for Stage 1"`，然后运行 `npm run greet` 验证。
