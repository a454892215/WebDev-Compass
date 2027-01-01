# 阶段 3：阅读任务板逐点综合任务

前置：先读 [项目说明](./README.md) 并运行 `pnpm check`，熟悉现有工程后再在自己的副本完成扩展。

- **主工程已有实现**：原生 Vite + TypeScript 阅读任务板（`src/domain/model.ts`、`src/domain/statistics.ts`、`src/services/load-tasks.ts`、`src/main.ts`）、失败恢复、单元/服务测试、隐藏 Source Map 产物校验（`scripts/check-build.mjs`）与 Playwright E2E。
- **独立实验支线**：pnpm workspace（`package-lab`）、HMR 计数与 Webpack 阅读（`vite-lab`）、Husky 与 Vue `TaskButton` 组件测试（`quality-lab`）保留在对应 `2-examples` 实验中，不强行塞进单包任务板。
- **推荐顺序**：`3.1 → 3.3.1–3.3.10 → 3.2 → 3.4 → 3.5`（`3.3.11` 与 `3.5.3` 为 Vue 最小桥接）。

<a id="p-3-1-1"></a>

## 3.1.1 package.json：依赖、脚本与运行环境

**查看文件**：`package.json`、`pnpm-workspace.yaml`。逐项解释任务板的 `scripts`、`dependencies`/`devDependencies`、`engines`、`packageManager` 与 `private`，并标明每个检查脚本的实际命令入口。

验收：

- [ ] 能说明 `typecheck`、`build`、`lint`、`test` 各检查哪一层问题，以及非零退出码如何阻断流程。
- [ ] 记录本机运行时与依赖版本，解释 `private: true` 防误发布但不提供秘密保护。

[理论](../../1-notes/03-engineering/3.1-package-management/3.1.1.package.json.md) · [示例](../../2-examples/03-engineering/3.1-package-management/3.1.1.package.json-demo.md) · [独立练习](../../3-exercises/03-engineering/3.1-package-management/3.1.1.package.json.md)

<a id="p-3-1-2"></a>

## 3.1.2 npm、Yarn、pnpm：安装、脚本与本地打包

**查看文件**：`package.json`、`pnpm-workspace.yaml`（多包 `--filter` 与 `pnpm pack` 在 `3.1 package-lab` 演练）。在任务板用 `pnpm` 执行安装与检查，不对 `private` 任务板执行真实 `publish`。

验收：

- [ ] 清晰区分依赖安装、脚本运行、本地归档（`pack`）与远程发布（`publish`）四个动作。
- [ ] 在 `package-lab` 验证 `--filter` 只运行目标包，且 `pack` 归档清单不含凭据、缓存或 `node_modules`。

[理论](../../1-notes/03-engineering/3.1-package-management/3.1.2.npm-yarn-pnpm.md) · [示例](../../2-examples/03-engineering/3.1-package-management/3.1.2.npm-yarn-pnpm-demo.md) · [独立练习](../../3-exercises/03-engineering/3.1-package-management/3.1.2.npm-yarn-pnpm.md)

<a id="p-3-1-3"></a>

## 3.1.3 SemVer：范围、零主版本与预发布

**查看文件**：`package.json`、`pnpm-lock.yaml`。为任务板中一项开发依赖设计升级范围策略，并说明 SemVer 范围、锁文件与回归测试各自负责什么。

验收：

- [ ] 手算 `^1.2.3`、`~1.2.3`、`^0.2.3`、`^0.0.3` 与预发布版本边界，并与 `package-lab` 核对一致。
- [ ] 说明为何“满足 SemVer 范围”不等于功能兼容或安全已验证。

[理论](../../1-notes/03-engineering/3.1-package-management/3.1.3.item-3-1-3.md) · [示例](../../2-examples/03-engineering/3.1-package-management/3.1.3.item-3-1-3-demo.md) · [独立练习](../../3-exercises/03-engineering/3.1-package-management/3.1.3.item-3-1-3.md)

<a id="p-3-1-4"></a>

## 3.1.4 锁文件：解析图与冻结安装

**查看文件**：`package.json`、`pnpm-lock.yaml`。在任务板保持 manifest 与锁文件同步；在副本制造版本漂移后运行 `pnpm install --frozen-lockfile` 验证拒绝机制。

验收：

- [ ] 原工程冻结安装退出 `0` 且 `pnpm-lock.yaml` 未被改写。
- [ ] 副本 manifest 与锁不一致时冻结安装返回非零（`ERR_PNPM_OUTDATED_LOCKFILE`），并写出正确同步步骤。

[理论](../../1-notes/03-engineering/3.1-package-management/3.1.4.package-lock.json.md) · [示例](../../2-examples/03-engineering/3.1-package-management/3.1.4.package-lock.json-demo.md) · [独立练习](../../3-exercises/03-engineering/3.1-package-management/3.1.4.package-lock.json.md)

<a id="p-3-1-5"></a>

## 3.1.5 pnpm workspace：两个包的明确依赖

**查看文件**：`pnpm-workspace.yaml`、`src/domain/model.ts`（并对照 `3.1 package-lab`）。评估当前单包任务板是否需要拆分为 workspace；如需抽出共享纯模型包，在副本显式声明单向依赖。

验收：

- [ ] 指出 `package-lab` 的 workspace 根、包入口与 `app → @compass/math` 依赖方向。
- [ ] 给出任务板当前保持单包的合理依据（或在副本中明确 `app → model` 依赖方向），不把本地链接等同于已发布包。

[理论](../../1-notes/03-engineering/3.1-package-management/3.1.5.monorepo.md) · [示例](../../2-examples/03-engineering/3.1-package-management/3.1.5.monorepo-demo.md) · [独立练习](../../3-exercises/03-engineering/3.1-package-management/3.1.5.monorepo.md)

<a id="p-3-1-6"></a>

## 3.1.6 项目目录：源码、静态资源、测试与产物

**查看文件**：`index.html`、`public/fixtures/`、`src/`、`tests/`、`dist/`。画出任务板的入口、领域模型、服务层、UI、测试与产物边界，并指出新增“按状态筛选”功能应改动哪些目录。

验收：

- [ ] 区分 `index.html` 入口、`src/` 模块打包与 `public/fixtures/` 原样拷贝的消费路径。
- [ ] 说明源码与 `dist/` 产物职责边界，确认 `node_modules/` 与 `dist/` 不提交到仓库。

[理论](../../1-notes/03-engineering/3.1-package-management/3.1.6.src.md) · [示例](../../2-examples/03-engineering/3.1-package-management/3.1.6.src-demo.md) · [独立练习](../../3-exercises/03-engineering/3.1-package-management/3.1.6.src.md)

<a id="p-3-2-1"></a>

## 3.2.1 构建工具：转换、模块图与检查边界

**查看文件**：`package.json`、`vite.config.ts`、`tsconfig.json`。梳理任务板 `typecheck`、`build`、`lint`、`test` 四道命令的分工，并在副本注入一处 TS 类型错误验证门禁行为。

验收：

- [ ] 分别说明类型检查、代码转换打包、静态规范检查与测试各自产出的证据。
- [ ] 在含类型错误的副本中验证 `vite build` 仅做类型擦除，不能替代 `tsc --noEmit`。

[理论](../../1-notes/03-engineering/3.2-build-tools/3.2.1.hmr.md) · [示例](../../2-examples/03-engineering/3.2-build-tools/3.2.1.hmr-demo.md) · [独立练习](../../3-exercises/03-engineering/3.2-build-tools/3.2.1.hmr.md)

<a id="p-3-2-2"></a>

## 3.2.2 Vite：入口、配置、alias 和公开环境变量

**查看文件**：`index.html`、`vite.config.ts`、`tsconfig.json`、`.env.example`。核对任务板的入口脚本、alias 路径映射及公开 `VITE_*` 标签注入方式。

验收：

- [ ] 确认同一路径别名在 `tsconfig.json` 与 `vite.config.ts` 保持一致，且公开 `VITE_*` 标签在构建后可见。
- [ ] 解释构建时静态替换与服务端/Nuxt 运行时配置的区别，明确不把 `VITE_*` 用于密钥。

[理论](../../1-notes/03-engineering/3.2-build-tools/3.2.2.vite.md) · [示例](../../2-examples/03-engineering/3.2-build-tools/3.2.2.vite-demo.md) · [独立练习](../../3-exercises/03-engineering/3.2-build-tools/3.2.2.vite.md)

<a id="p-3-2-3"></a>

## 3.2.3 Webpack 核心概念：按需对照

**查看文件**：`vite.config.ts`（对照 `3.2 vite-lab/webpack.config.cjs`）。假设未来接手同功能 Webpack 遗留任务板，写出 `entry / output / loader / plugin` 的对应迁移清单（当前工程保持 Vite）。

验收：

- [ ] 准确区分 Webpack 中 `entry`、`output`、`module.rules`（loader）与 `plugins` 的职责。
- [ ] 明确当前仅做配置对照与语法核对，不强行在任务板引入第二套构建器。

[理论](../../1-notes/03-engineering/3.2-build-tools/3.2.3.webpack.md) · [示例](../../2-examples/03-engineering/3.2-build-tools/3.2.3.webpack-demo.md) · [独立练习](../../3-exercises/03-engineering/3.2-build-tools/3.2.3.webpack.md)

<a id="p-3-2-4"></a>

## 3.2.4 HMR：更新边界与状态保留

**查看文件**：`src/styles.css`、`src/main.ts`（先对照 `3.2 vite-lab`）。先在 `vite-lab` 验证 `accept` 保留计数与 `document` 身份；再回任务板修改 `src/styles.css` 与 `src/main.ts`，对比 CSS 热替换与无 `accept` 边界时的整页刷新。

验收：

- [ ] 记录 `vite-lab` 中保留计数与删除 `accept` 后整页刷新的对比证据。
- [ ] 记录任务板修改 CSS 与修改 `src/main.ts` 时的实际刷新行为，不把 `vite-lab` 的状态保留误套到任务板。

[理论](../../1-notes/03-engineering/3.2-build-tools/3.2.4.hmr.md) · [示例](../../2-examples/03-engineering/3.2-build-tools/3.2.4.hmr-demo.md) · [独立练习](../../3-exercises/03-engineering/3.2-build-tools/3.2.4.hmr.md)

<a id="p-3-2-5"></a>

## 3.2.5 生产构建：动态分块、Tree Shaking 与压缩

**查看文件**：`src/domain/statistics.ts`、`src/main.ts`、`scripts/check-build.mjs`。运行 `pnpm build && pnpm verify:build`，检查统计模块的独立按需 chunk 及未用纯导出的 Tree Shaking 结果。

验收：

- [ ] 验证构建产出独立统计 chunk，且仅在首次点击统计按钮时于 Network 加载并执行。
- [ ] 确认未使用的纯导出哨兵已从产物移除，同时说明带副作用模块为何不能盲目裁剪。

[理论](../../1-notes/03-engineering/3.2-build-tools/3.2.5.code-splitting-tree-shaking.md) · [示例](../../2-examples/03-engineering/3.2-build-tools/3.2.5.code-splitting-tree-shaking-demo.md) · [独立练习](../../3-exercises/03-engineering/3.2-build-tools/3.2.5.code-splitting-tree-shaking.md)

<a id="p-3-2-6"></a>

## 3.2.6 Source Map：生成代码与源码的映射

**查看文件**：`vite.config.ts`、`scripts/check-build.mjs`。核对任务板采用的 `sourcemap: 'hidden'` 策略，说明开发与生产环境下 `.map` 文件的生成、上传与访问控制边界。

验收：

- [ ] 确认构建产出有效 `.js.map`（`mappings` 非空）且公开 JS 中不含 `sourceMappingURL=` 注释。
- [ ] 解释 `hidden` 只是去掉自动定位注释、仍需部署层阻止公开访问 `.map`。

[理论](../../1-notes/03-engineering/3.2-build-tools/3.2.6.source-map.md) · [示例](../../2-examples/03-engineering/3.2-build-tools/3.2.6.source-map-demo.md) · [独立练习](../../3-exercises/03-engineering/3.2-build-tools/3.2.6.source-map.md)

<a id="p-3-2-7"></a>

## 3.2.7 Web 构建与移动构建：职责相似，机制不同

**查看文件**：`package.json`、`vite.config.ts`、`tsconfig.json`。为任务板画出“类型 / 构建 / 质量 / 测试”四栏工具链，对照你熟悉的 Gradle / Xcode / Flutter 列出至少 3 项 Web 特有边界。

验收：

- [ ] 解释浏览器资源 URL、Vite 开发服务器与 `dist/` 静态部署产物三者的关系。
- [ ] 明确类比覆盖职责相似点与分发/运行机制差异，不将本地静态构建等同于生产发布验收。

[理论](../../1-notes/03-engineering/3.2-build-tools/3.2.7.vite-webpack-gradle-xcode-build.md) · [示例](../../2-examples/03-engineering/3.2-build-tools/3.2.7.vite-webpack-gradle-xcode-build-demo.md) · [独立练习](../../3-exercises/03-engineering/3.2-build-tools/3.2.7.vite-webpack-gradle-xcode-build.md)

<a id="p-3-3-1"></a>

## 3.3.1 TypeScript 解决什么问题与类型擦除

**查看文件**：`src/domain/model.ts`、`src/services/load-tasks.ts`、`public/fixtures/invalid.json`。审查任务板静态类型与运行时解码的分工，标明哪些错误由 `tsc` 拦截、哪些必须由运行时代码拒绝。

验收：

- [ ] 在副本中传入错误字段类型能被 `pnpm typecheck` 拒绝。
- [ ] 合法 JSON 但结构不符（如 `invalid.json`）在运行时仍被解码器拒绝，不使用 `as` 跳过校验。

[理论](../../1-notes/03-engineering/3.3-typescript/3.3.1.typescript-ide.md) · [示例](../../2-examples/03-engineering/3.3-typescript/3.3.1.typescript-ide-demo.md) · [独立练习](../../3-exercises/03-engineering/3.3-typescript/3.3.1.typescript-ide.md)

<a id="p-3-3-2"></a>

## 3.3.2 基础类型、unknown、元组与 enum

**查看文件**：`src/domain/model.ts`。审查任务板的 `id`、标题、完成状态与筛选类型定义，说明为何优先使用字面量联合而非强行引入 `enum`。

验收：

- [ ] 各字段类型与 JSON fixture 协议严格对应，坏字段被运行时守卫拦截。
- [ ] 明确区分 `null`、`undefined` 与空字符串，不靠宽松类型掩盖缺失值。

[理论](../../1-notes/03-engineering/3.3-typescript/3.3.2.string.md) · [示例](../../2-examples/03-engineering/3.3-typescript/3.3.2.string-demo.md) · [独立练习](../../3-exercises/03-engineering/3.3-typescript/3.3.2.string.md)

<a id="p-3-3-3"></a>

## 3.3.3 interface 与 type：结构契约和声明合并

**查看文件**：`src/domain/model.ts`、`src/main.ts`。梳理任务板的 `ReadingTask` 与筛选契约，区分接口返回字段与 UI 派生字段，避免把无关可选属性堆进同一个大接口。

验收：

- [ ] 清晰说明任务板中 `interface` 与 `type` 各自适用场景并通过 `pnpm typecheck`。
- [ ] 说明结构类型不会在运行时自动剔除接口返回的多余未知字段。

[理论](../../1-notes/03-engineering/3.3-typescript/3.3.3.interface.md) · [示例](../../2-examples/03-engineering/3.3-typescript/3.3.3.interface-demo.md) · [独立练习](../../3-exercises/03-engineering/3.3-typescript/3.3.3.interface.md)

<a id="p-3-3-4"></a>

## 3.3.4 联合、交叉与可辨识状态

**查看文件**：`src/main.ts`（页面加载/失败/成功状态联合）。审查任务板状态流转，并在副本新增一个状态分支验证 `switch + never` 穷尽检查。

验收：

- [ ] 每个状态分支只允许访问属于该状态的字段，杜绝 `loading: true` 与 `error: "..."` 并存。
- [ ] 新增分支时 `tsc` 能标出遗漏处理处，且运行时异常输入仍有兜底。

[理论](../../1-notes/03-engineering/3.3-typescript/3.3.4.item-3-3-4.md) · [示例](../../2-examples/03-engineering/3.3-typescript/3.3.4.item-3-3-4-demo.md) · [独立练习](../../3-exercises/03-engineering/3.3-typescript/3.3.4.item-3-3-4.md)

<a id="p-3-3-5"></a>

## 3.3.5 泛型约束与常用工具类型

**查看文件**：`src/domain/model.ts`、`src/domain/statistics.ts`。在副本中为任务板写出按 `id` 查询或摘要映射函数，合理使用泛型约束及 `Pick`/`Omit`，避免过度抽象。

验收：

- [ ] 查询不到 `id` 时返回 `T | undefined` 并由调用方显式处理，不用非空断言掩盖。
- [ ] 确认 `Partial`/`Pick`/`Omit` 只作用于类型层，真实对象裁剪或校验仍由运行代码完成。

[理论](../../1-notes/03-engineering/3.3-typescript/3.3.5.extends.md) · [示例](../../2-examples/03-engineering/3.3-typescript/3.3.5.extends-demo.md) · [独立练习](../../3-exercises/03-engineering/3.3-typescript/3.3.5.extends.md)

<a id="p-3-3-6"></a>

## 3.3.6 断言、类型守卫与 unknown 数据入口

**查看文件**：`src/services/load-tasks.ts`、`tests/integration/load-tasks.test.ts`。阅读任务板对 `fetch` 返回 `unknown` 数据的解码守卫，并在副本补一条非法字段结构测试。

验收：

- [ ] 合法 JSON 但缺失字段或类型错误的输入被守卫拒绝并给出清晰错误。
- [ ] 数据进入 UI 渲染前已完成运行时收窄，不直接写 `data as Task[]`。

[理论](../../1-notes/03-engineering/3.3-typescript/3.3.6.typeof.md) · [示例](../../2-examples/03-engineering/3.3-typescript/3.3.6.typeof-demo.md) · [独立练习](../../3-exercises/03-engineering/3.3-typescript/3.3.6.typeof.md)

<a id="p-3-3-7"></a>

## 3.3.7 函数参数、返回值与回调契约

**查看文件**：`src/domain/model.ts`、`src/services/load-tasks.ts`、`tests/integration/load-tasks.test.ts`。审查任务板筛选函数、异步加载函数与测试 `fetch` 替身的签名契约。

验收：

- [ ] 测试替身与生产 `fetch` 依赖签名保持一致，参数类型不靠 `any` 绕过。
- [ ] 异步函数正确返回并 `await Promise<T>`，失败路径不被意外吞掉。

[理论](../../1-notes/03-engineering/3.3-typescript/3.3.7.item-3-3-7.md) · [示例](../../2-examples/03-engineering/3.3-typescript/3.3.7.item-3-3-7-demo.md) · [独立练习](../../3-exercises/03-engineering/3.3-typescript/3.3.7.item-3-3-7.md)

<a id="p-3-3-8"></a>

## 3.3.8 类修饰符、readonly 与 `#private` 的边界

**查看文件**：`src/domain/model.ts`。评估任务板为何用纯函数 + `readonly` 数据建模而非 `class`，对比 TS `private` 编译期约束与 JS `#private` 运行期封装的差异。

验收：

- [ ] 准确列出 `private`、`readonly`（编译期）与 `#private`（运行期）的边界差异。
- [ ] 确认任务板未把类型修饰符当作权限校验或防篡改手段。

[理论](../../1-notes/03-engineering/3.3-typescript/3.3.8.public.md) · [示例](../../2-examples/03-engineering/3.3-typescript/3.3.8.public-demo.md) · [独立练习](../../3-exercises/03-engineering/3.3-typescript/3.3.8.public.md)

<a id="p-3-3-9"></a>

## 3.3.9 ES 模块、type-only import 与声明文件

**查看文件**：`src/main.ts`、`src/services/load-tasks.ts`、`tsconfig.json`。审查任务板中的 `import type` 与值导入区分，检查 `verbatimModuleSyntax` 下的产物行为。

验收：

- [ ] 纯类型导入使用 `import type`，构建产物中不残留无效运行时导入。
- [ ] 说明编写第三方 `.d.ts` 前必须核对真实运行模块存在对应导出。

[理论](../../1-notes/03-engineering/3.3-typescript/3.3.9..d.ts.md) · [示例](../../2-examples/03-engineering/3.3-typescript/3.3.9..d.ts-demo.md) · [独立练习](../../3-exercises/03-engineering/3.3-typescript/3.3.9..d.ts.md)

<a id="p-3-3-10"></a>

## 3.3.10 strict、target、module 与 paths

**查看文件**：`tsconfig.json`、`tsconfig.node.json`、`vite.config.ts`。核对任务板浏览器源码与 Node 配置文件拆分两套 `tsconfig` 的原因，以及别名解析的一致性。

验收：

- [ ] 确认同一 alias 在 `tsconfig.json` 与 `vite.config.ts` 中解析一致，`pnpm typecheck` 与 `pnpm build` 均通过。
- [ ] 解释 `target` 与运行期 polyfill 的区别，以及为何不把 `vite build` 当作类型检查。

[理论](../../1-notes/03-engineering/3.3-typescript/3.3.10.tsconfig.json.md) · [示例](../../2-examples/03-engineering/3.3-typescript/3.3.10.tsconfig.json-demo.md) · [独立练习](../../3-exercises/03-engineering/3.3-typescript/3.3.10.tsconfig.json.md)

<a id="p-3-3-11"></a>

## 3.3.11 Vue Props、事件与 composable 类型预告

**查看文件**：`src/domain/model.ts`（并对照 `3.3-typescript/src/experiments.ts`）。主任务板采用原生 TS；在独立副本基于任务板 `ReadingTask` 模型定义 Vue 卡片 Props/Emits 与 composable 返回类型，为阶段 4 迁移做桥接。

验收：

- [ ] 卡片 Props、`toggle` 事件和 composable 返回类型均通过 `tsc` 检查，错误传参被拒绝。
- [ ] 明确该片段为阶段 4 Vue 迁移桥接，不虚构主任务板已接入 Vue UI。

[理论](../../1-notes/03-engineering/3.3-typescript/3.3.11.react-vue-ts-props.md) · [示例](../../2-examples/03-engineering/3.3-typescript/3.3.11.react-vue-ts-props-demo.md) · [独立练习](../../3-exercises/03-engineering/3.3-typescript/3.3.11.react-vue-ts-props.md)

<a id="p-3-3-12"></a>

## 3.3.12 TypeScript、Dart 与 Kotlin：可迁移经验和边界

**查看文件**：`src/services/load-tasks.ts`、`src/main.ts`、`tsconfig.json`。结合任务板源码写出 3 条从 Dart/Kotlin 迁移到 TypeScript 的核心注意点，每条指向具体文件与代码行。

验收：

- [ ] 每条差异均给出任务板中的具体代码或测试输入作为依据（如运行时解码、判别联合、`strict` 配置）。
- [ ] 明确区分前端类型检查、本地存储与后端可信授权边界。

[理论](../../1-notes/03-engineering/3.3-typescript/3.3.12.typescript-dart-kotlin.md) · [示例](../../2-examples/03-engineering/3.3-typescript/3.3.12.typescript-dart-kotlin-demo.md) · [独立练习](../../3-exercises/03-engineering/3.3-typescript/3.3.12.typescript-dart-kotlin.md)

<a id="p-3-4-1"></a>

## 3.4.1 ESLint：用 flat config 检查代码质量

**查看文件**：`eslint.config.mjs`、`package.json`。在任务板副本的 `src/` 中临时插入 `debugger;`，验证 `pnpm lint` 按规则名报错并阻止通过，移除后复验。

验收：

- [ ] `pnpm lint` 对 `debugger` 返回非零退出码并明确指出 `no-debugger` 规则名。
- [ ] 清理后 `pnpm lint` 与 `pnpm typecheck` 均通过。

[理论](../../1-notes/03-engineering/3.4-code-quality/3.4.1.eslint.md) · [示例](../../2-examples/03-engineering/3.4-code-quality/3.4.1-eslint/README.md) · [独立练习](../../3-exercises/03-engineering/3.4-code-quality/3.4.1.eslint.md)

<a id="p-3-4-2"></a>

## 3.4.2 Prettier：统一排版并用 check 阻止漂移

**查看文件**：`.prettierrc.json`、`.prettierignore`、`package.json`。在副本制造一处排版漂移，验证 `pnpm format:check` 只报错不改文件，再格式化并重跑测试。

验收：

- [ ] `format:check` 首次返回非零且源码内容保持原样未被改写。
- [ ] 执行格式化后 `format:check` 与业务测试全部通过。

[理论](../../1-notes/03-engineering/3.4-code-quality/3.4.2.prettier.md) · [示例](../../2-examples/03-engineering/3.4-code-quality/3.4.2-prettier/README.md) · [独立练习](../../3-exercises/03-engineering/3.4-code-quality/3.4.2.prettier.md)

<a id="p-3-4-3"></a>

## 3.4.3 EditorConfig：约定编辑器缩进、换行与编码

**查看文件**：`.editorconfig`、`.prettierrc.json`。在副本为 `.editorconfig` 增加 `[*.md]` 段落，解释代码文件与 Markdown 尾随空格策略差异以及与 Prettier 的配合次序。

验收：

- [ ] 能说清 `root = true` 与各节（`[*]`、`[*.md]`）自上而下的覆盖顺序。
- [ ] 验证配置与 Prettier 无冲突且 `pnpm format:check` 通过。

[理论](../../1-notes/03-engineering/3.4-code-quality/3.4.3.editorconfig.md) · [示例](../../2-examples/03-engineering/3.4-code-quality/3.4.3-editorconfig/README.md) · [独立练习](../../3-exercises/03-engineering/3.4-code-quality/3.4.3.editorconfig.md)

<a id="p-3-4-4"></a>

## 3.4.4 Husky + lint-staged：在暂存文件上执行提交前检查

**查看文件**：对照 `3.5 quality-lab/verify-tools.mjs`。主任务板不修改本仓库 Git hooks；在独立临时 Git 仓库完整演练“暂存错误文件 → `pre-commit` 拦截 → 修复重暂存 → 提交成功”。

验收：

- [ ] 错误暂存代码成功阻断提交并输出具体 ESLint 规则名。
- [ ] 修复后重新 `git add` 可顺利提交，且本知识库 `core.hooksPath` 未被改动。

[理论](../../1-notes/03-engineering/3.4-code-quality/3.4.4.husky.md) · [示例](../../2-examples/03-engineering/3.4-code-quality/3.4.4-husky/README.md) · [独立练习](../../3-exercises/03-engineering/3.4-code-quality/3.4.4.husky.md)

<a id="p-3-4-5"></a>

## 3.4.5 Conventional Commits：写清变更类型、范围与破坏性变化

**查看文件**：围绕任务板一次副本功能或修复改动，撰写符合 Conventional Commits 规范的提交消息，并另写一条包含 `!` 与 `BREAKING CHANGE:` 迁移说明的 JSON 协议破坏性变更示范。

验收：

- [ ] `feat`/`fix` 等类型与实际改动范围一致，主题简洁描述结果。
- [ ] 破坏性变更正确标注 `!` 或 `BREAKING CHANGE:` 并给出调用方迁移步骤。

[理论](../../1-notes/03-engineering/3.4-code-quality/3.4.5.conventional-commits.md) · [示例](../../2-examples/03-engineering/3.4-code-quality/3.4.5-conventional-commits/README.md) · [独立练习](../../3-exercises/03-engineering/3.4-code-quality/3.4.5.conventional-commits.md)

<a id="p-3-4-6"></a>

## 3.4.6 Git ignore 与 npm 打包：分别核对跟踪范围和发布产物

**查看文件**：`.gitignore`、`package.json`（并对照 `3.4.6` 打包示例）。任务板为 `private` 应用，在隔离副本建一个无敏感数据的最小包，用 `npm pack --dry-run` 核对 `"files"` 白名单与 `.gitignore` 的分工。

验收：

- [ ] 说明已被 Git 跟踪的文件为何加入 `.gitignore` 后仍会出现在 `git ls-files`，并给出 `git rm --cached` 处理方法。
- [ ] `dry-run` 产物清单严格符合 `"files"` 白名单，不含本地演示配置、源码测试缓存或敏感文件。

[理论](../../1-notes/03-engineering/3.4-code-quality/3.4.6..gitignore.md) · [示例](../../2-examples/03-engineering/3.4-code-quality/3.4.6-.gitignore/README.md) · [独立练习](../../3-exercises/03-engineering/3.4-code-quality/3.4.6..gitignore.md)

<a id="p-3-5-1"></a>

## 3.5.1 测试分层：单元、组件与端到端如何配合

**查看文件**：`tests/unit/model.test.ts`、`tests/integration/load-tasks.test.ts`、`tests/e2e/board.spec.ts`。为任务板写一份“核心风险 → 测试层级”映射表，标明哪些风险由单元/E2E 覆盖、哪些尚未接入真实后端。

验收：

- [ ] 至少列出 1 项必须由真实浏览器 E2E 验证、jsdom 无法替代的行为（如真实布局溢出或网络失败恢复）。
- [ ] 清晰区分 mock 契约测试与真实后端、桌面/窄视口模拟与真机测试的证据边界。

[理论](../../1-notes/03-engineering/3.5-testing-basics/3.5.1.e2e.md) · [示例](../../2-examples/03-engineering/3.5-testing-basics/3.5.1-e2e/README.md) · [独立练习](../../3-exercises/03-engineering/3.5-testing-basics/3.5.1.e2e.md)

<a id="p-3-5-2"></a>

## 3.5.2 Vitest：边界断言、异步失败和依赖替身

**查看文件**：`tests/unit/model.test.ts`、`tests/integration/load-tasks.test.ts`、`src/services/load-tasks.ts`。在副本新增一个未覆盖的边界用例（先红后绿），测试异步异常捕获与 `fetch` 替身调用约束。

验收：

- [ ] 异步失败分支使用 `await expect(...).rejects.toThrow(...)` 正确等待并断言。
- [ ] 验证 HTTP 非 2xx 时不会调用 `res.json()`，且成功路径契约保持不变。

[理论](../../1-notes/03-engineering/3.5-testing-basics/3.5.2.vitest.md) · [示例](../../2-examples/03-engineering/3.5-testing-basics/3.5.2-vitest/README.md) · [独立练习](../../3-exercises/03-engineering/3.5-testing-basics/3.5.2.vitest.md)

<a id="p-3-5-3"></a>

## 3.5.3 Vue Test Utils：挂载 Vue 3 组件并验证 props/emits

**查看文件**：对照 `3.5 quality-lab/src/TaskButton.ts` 与 `tests/component.test.ts`。主任务板无 Vue UI；在 `quality-lab` 副本为 `TaskButton` 扩展 `disabled` 契约并编写正常点击与禁用态测试。

验收：

- [ ] 正常点击触发一次带合法 `id` 的事件，禁用态点击不触发事件。
- [ ] `setProps` 更新后 `aria-pressed` 同步更新，且挂载实例在用例结束后自动清理。

[理论](../../1-notes/03-engineering/3.5-testing-basics/3.5.3.react-testing-library.md) · [示例](../../2-examples/03-engineering/3.5-testing-basics/3.5.3-react-testing-library/README.md) · [独立练习](../../3-exercises/03-engineering/3.5-testing-basics/3.5.3.react-testing-library.md)

<a id="p-3-5-4"></a>

## 3.5.4 Playwright：用可访问定位和条件等待验收用户流程

**查看文件**：`playwright.config.ts`、`tests/e2e/board.spec.ts`。在任务板副本中用 `getByRole`/`getByLabel` 增加一条“触发失败 → 纠正并成功恢复”的端到端用例，并在 390px 与 1440px 两视口跑通。

验收：

- [ ] 全程使用语义定位（`role`/`label`）与 Web-First 自动等待断言，不使用固定 `waitForTimeout`。
- [ ] 在 `390px` 与 `1440px` 视口下均可稳定独立重跑通过。

[理论](../../1-notes/03-engineering/3.5-testing-basics/3.5.4.playwright.md) · [示例](../../2-examples/03-engineering/3.5-testing-basics/3.5.4-playwright/README.md) · [独立练习](../../3-exercises/03-engineering/3.5-testing-basics/3.5.4.playwright.md)

<a id="p-3-5-5"></a>

## 3.5.5 覆盖率与测试边界：用报告发现遗漏而非追逐数字

**查看文件**：`vitest.config.ts`、`src/domain/model.ts`、`src/services/load-tasks.ts`。运行任务板覆盖率检查，核对 `coverage.include` 分母范围，并在副本补充一条真实漏测边界用例。

验收：

- [ ] 说明 `coverage.include` 如何影响分母（确保未被 `import` 的目标源文件也计入分母）。
- [ ] 结合具体代码指出一个“高行覆盖率但漏掉分支或断言无效”的反例。

[理论](../../1-notes/03-engineering/3.5-testing-basics/3.5.5.item-3-5-5.md) · [示例](../../2-examples/03-engineering/3.5-testing-basics/3.5.5-item-3-5-5/README.md) · [独立练习](../../3-exercises/03-engineering/3.5-testing-basics/3.5.5.item-3-5-5.md)
