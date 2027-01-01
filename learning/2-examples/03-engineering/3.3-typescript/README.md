# 3.3 TypeScript 真实编译实验

本实验包覆盖 `3.3.1`–`3.3.12` 共 12 个知识点，使用真实的 TypeScript 编译器（`tsc 6.0.3`）、Node 运行时（`Node 24.15+` / `26+`）与 Vue `3.5.46` 验证编译期诊断、JS 编译产物与运行期行为。

## 环境与运行命令

```bash
# 从仓库根目录进入本实验包
cd learning/2-examples/03-engineering/3.3-typescript

# 首次安装依赖（使用锁定版本）
pnpm install --frozen-lockfile

# 分步运行或一键全量验证
pnpm typecheck   # 仅执行 tsc --noEmit（类型检查，不生成文件）
pnpm build       # 执行 tsc，输出 dist/*.js 与 dist/*.d.ts
pnpm check       # 依次执行 typecheck → build → node verify.mjs（27 项检查）
```

## 实验包文件结构

| 文件 | 作用 |
| --- | --- |
| [src/experiments.ts](./src/experiments.ts) | 包含 12 个知识点对应的导出函数（`purpose` 到 `mobileBoundary`） |
| [src/contracts.ts](./src/contracts.ts) | 跨模块契约与纯函数（`interface Task` 与 `titleOf`） |
| [src/run.ts](./src/run.ts) | 依次执行 12 个正例函数并按行输出 JSON 结果 |
| [types/build-meta.d.ts](./types/build-meta.d.ts) | 全局类型声明示例（仅声明 `BUILD_META`，无运行时实现） |
| [tsconfig.json](./tsconfig.json) | 严格配置：`strict`、`noUncheckedIndexedAccess`、`exactOptionalPropertyTypes`、`NodeNext`、`verbatimModuleSyntax` |
| [verify.mjs](./verify.mjs) | 自动化验证脚本：12 项正例运行 + 12 项临时编译反例 + `@ts-expect-error`（有效/过期 `TS2578`）+ `paths` 别名不重写实验 + 产物边界断言（共 27 项） |

## 逐点实验指南

- [3.3.1 TypeScript 解决什么问题与类型擦除](./3.3.1.typescript-ide-demo.md)（`purpose()` · `TS2322` / `TS2578`）
- [3.3.2 基础类型、unknown、元组与 enum](./3.3.2.string-demo.md)（`basics()` · `TS18046`）
- [3.3.3 interface 与 type：结构契约和声明合并](./3.3.3.interface-demo.md)（`aliases()` · `TS2741`）
- [3.3.4 联合、交叉与可辨识状态](./3.3.4.item-3-3-4-demo.md)（`unions()` · `TS2339`）
- [3.3.5 泛型约束与常用工具类型](./3.3.5.extends-demo.md)（`generics()` · `TS2353`）
- [3.3.6 断言、类型守卫与 unknown 数据入口](./3.3.6.typeof-demo.md)（`narrowing()` · `TS18046`）
- [3.3.7 函数参数、返回值与回调契约](./3.3.7.item-3-3-7-demo.md)（`functions()` · `TS2322`）
- [3.3.8 类修饰符、readonly 与 #private 的边界](./3.3.8.public-demo.md)（`classes()` · `TS2341`）
- [3.3.9 ES 模块、type-only import 与声明文件](./3.3.9..d.ts-demo.md)（`modules()` · `TS2322`）
- [3.3.10 strict、target、module 与 paths](./3.3.10.tsconfig.json-demo.md)（`config()` · `TS2322` / `ERR_MODULE_NOT_FOUND`）
- [3.3.11 Vue Props、事件与 composable 类型预告](./3.3.11.react-vue-ts-props-demo.md)（`vue()` · 双 `TS2322`）
- [3.3.12 TypeScript、Dart 与 Kotlin：可迁移经验和边界](./3.3.12.typescript-dart-kotlin-demo.md)（`mobileBoundary()` · `TS2322`）

## 验证范围与入口

- 导航：[理论笔记目录](../../../1-notes/03-engineering/3.3-typescript/README.md) · [独立练习目录](../../../3-exercises/03-engineering/3.3-typescript/README.md)
- 边界：本包验证真实 `tsc` 诊断、输出 JS 与 Node 运行结果（含 Vue `defineComponent`/VNode/composable）；不涉及真实浏览器 DOM 挂载（见 3.5 / 阶段 4）或 Dart/Kotlin 原生编译器运行。
