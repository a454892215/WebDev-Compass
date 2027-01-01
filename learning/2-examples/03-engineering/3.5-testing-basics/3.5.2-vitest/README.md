# 3.5.2 Vitest：边界断言、异步失败和依赖替身 — 示例运行指引

本节共享可执行实验工程 [quality-lab](../quality-lab/README.md)，分别运行纯函数边界测试、异步 `vi.fn()` 替身测试，以及受控失败断言验证。

## 运行命令

```bash
cd learning/2-examples/03-engineering/3.5-testing-basics/quality-lab
pnpm install --frozen-lockfile --ignore-scripts

# 1. 单独运行领域纯函数测试（表驱动 it.each + 不可变性）
pnpm exec vitest run tests/domain.test.ts

# 2. 单独运行异步服务适配测试（vi.fn() + rejects.toThrow）
pnpm exec vitest run tests/service.test.ts

# 3. 验证 Vitest 对刻意写错的断言确实返回非零退出码
pnpm verify:tools
```

## 关键文件与行号定位

- [src/domain.ts](../quality-lab/src/domain.ts)（第 6–38 行）与 [tests/domain.test.ts](../quality-lab/tests/domain.test.ts)（第 1–35 行）：
  - 第 5–9 行：验证 `decodeTasks([task])` 返回等值副本且不复用旧对象引用（`not.toBe`）；
  - 第 10–19 行：`it.each` 批量验证 6 种非法输入（`null`、`{}`、非数字 `id`、空标题、121 字符标题、非布尔 `done`）；
  - 第 20–34 行：验证 `addTask` 去空白/拒重号/拒空白标题，以及 `toggleTask` 不原地修改旧对象。
- [src/service.ts](../quality-lab/src/service.ts)（第 3–14 行）与 [tests/service.test.ts](../quality-lab/tests/service.test.ts)（第 1–42 行）：
  - 第 4–12 行：`vi.fn<FetchJson>()` 校验请求路径 `/demo/tasks`；
  - 第 13–19 行：HTTP 503 时断言 `rejects.toThrow('HTTP 503')` 且 `expect(json).not.toHaveBeenCalled()`；
  - 第 20–42 行：依次区分断网 `TypeError`、坏 JSON `SyntaxError` 与协议结构错误。
- [verify-tools.mjs](../quality-lab/verify-tools.mjs)（第 123–142 行）：临时写入 `expect(2).toBe(3)` 确认 Vitest 返回非零退出码，随后在 `finally` 块清理该临时文件。

## 预期输出摘要

1. `tests/domain.test.ts`：`10 passed`（含 `it.each` 展开的 6 条用例）。
2. `tests/service.test.ts`：`3 passed`。
3. `pnpm verify:tools` 中 `Vitest rejects a deliberately wrong result` 记为 `passed`（`Failure proven; fixture removed after validation`）。

[返回理论笔记](../../../../1-notes/03-engineering/3.5-testing-basics/3.5.2.vitest.md) · [前往独立练习](../../../../3-exercises/03-engineering/3.5-testing-basics/3.5.2.vitest.md)
