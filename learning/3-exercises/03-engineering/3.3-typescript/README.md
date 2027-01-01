# 3.3 TypeScript 独立练习

按[理论目录](../../../1-notes/03-engineering/3.3-typescript/README.md)顺序完成以下 12 个独立练习。每篇练习都包含**起手代码**、**严格模式验证命令**、**可复现排错任务**和**参考要点**。

## 练习工作区约定

本节以实验包锁定的 TypeScript 6.0.3 为准。在有 `tsconfig.json` 的目录直接传入文件名会报 `TS5112`。单文件命令使用 `--ignoreConfig`，项目命令使用 `-p`。旧版编译器若不支持该参数，请先切换到实验包的版本。

为避免弄脏[实验包](../../../2-examples/03-engineering/3.3-typescript/README.md)的 `src/` 文件，建议在实验包外建立个人临时目录（例如 `/tmp/ts-3-3-practice`），复用实验包内已安装的 `tsc 6.0.3` 进行类型检查与编译：

```bash
# 示例：在个人副本目录中用实验包的 tsc 检查单个练习文件
mkdir -p /tmp/ts-3-3-practice
# 先把 3.3.1 的练习代码保存到 /tmp/ts-3-3-practice/ex331.ts
cd learning/2-examples/03-engineering/3.3-typescript

# 仅做严格类型检查（不输出文件）
pnpm exec tsc --ignoreConfig --noEmit --strict --noUncheckedIndexedAccess --target ES2022 --module NodeNext --moduleResolution NodeNext /tmp/ts-3-3-practice/ex331.ts

# 需要运行产物时编译到临时目录再用 node 执行
pnpm exec tsc --ignoreConfig --strict --noUncheckedIndexedAccess --target ES2022 --module NodeNext --moduleResolution NodeNext --outDir /tmp/ts-3-3-practice/dist /tmp/ts-3-3-practice/ex331.ts
node /tmp/ts-3-3-practice/dist/ex331.js
```

> 提示：每题都建议**先预测编译器报错码或运行输出，再执行命令核对**，最后对照参考要点复盘。

## 练习清单

1. [3.3.1 TypeScript 解决什么问题与类型擦除](./3.3.1.typescript-ide.md)
2. [3.3.2 基础类型、unknown、元组与 enum](./3.3.2.string.md)
3. [3.3.3 interface 与 type：结构契约和声明合并](./3.3.3.interface.md)
4. [3.3.4 联合、交叉与可辨识状态](./3.3.4.item-3-3-4.md)
5. [3.3.5 泛型约束与常用工具类型](./3.3.5.extends.md)
6. [3.3.6 断言、类型守卫与 unknown 数据入口](./3.3.6.typeof.md)
7. [3.3.7 函数参数、返回值与回调契约](./3.3.7.item-3-3-7.md)
8. [3.3.8 类修饰符、readonly 与 #private 的边界](./3.3.8.public.md)
9. [3.3.9 ES 模块、type-only import 与声明文件](./3.3.9..d.ts.md)
10. [3.3.10 strict、target、module 与 paths](./3.3.10.tsconfig.json.md)
11. [3.3.11 Vue Props、事件与 composable 类型预告](./3.3.11.react-vue-ts-props.md)
12. [3.3.12 TypeScript、Dart 与 Kotlin：可迁移经验和边界](./3.3.12.typescript-dart-kotlin.md)
