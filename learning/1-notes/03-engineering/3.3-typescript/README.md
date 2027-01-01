# 3.3 TypeScript 类型系统与工程边界

前置：已完成阶段 1–2 的 JavaScript 基础（对象、函数、ES 模块、异步、数据校验）以及 3.1 包管理。

本节帮你建立 TypeScript 的核心心智模型：它如何在**开发与编译期**提供静态契约，哪些语法会在编译后**彻底擦除**，以及为什么浏览器与 Node 运行时依然要靠真正的 JavaScript 逻辑守住数据边界。如果你有 Kotlin 或 Dart 经验，本节也会逐点拆解“语法长得像、但运行期保障完全不同”的关键差异。

> 实验环境说明：本节配套编译实验固定使用 TypeScript 6.0.3、Node 26（兼容 Node 24.15+ / 26+）和 Vue 3.5.46。

## 推荐学习顺序

按“编译/运行边界 → 基础与组合类型 → 泛型与守卫 → 函数与类 → 模块与配置 → Vue 桥接与移动端对照”循序推进；`3.3.11`（Vue 类型预告）可先了解或在进入阶段 4 前回读：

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

## 配套实验与练习

- [真实编译实验包](../../../2-examples/03-engineering/3.3-typescript/README.md)：运行真实 `tsc` 类型检查、编译产物核对与 12 组正反例验证。
- [独立练习目录](../../../3-exercises/03-engineering/3.3-typescript/README.md)：每点包含起手代码、编译验证步骤、排错任务与参考要点。
