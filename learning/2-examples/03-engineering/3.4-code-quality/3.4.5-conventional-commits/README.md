# 3.4.5 Conventional Commits：写清变更类型、范围与破坏性变化 — 示例运行指引

本节共享可执行实验工程 [quality-lab](../../3.5-testing-basics/quality-lab/README.md)，通过受控脚本核验教学标题子集，并对比真实仓库提交历史。

## 运行命令

```bash
cd learning/2-examples/03-engineering/3.5-testing-basics/quality-lab
pnpm install --frozen-lockfile --ignore-scripts

# 1. 运行工具核验脚本（包含提交标题正负样本断言）
pnpm verify:tools

# 2. 查看本仓库最近 10 条真实提交标题，对照 type/scope/描述写法
git log -n 10 --oneline
```

## 关键文件与行号定位

- [verify-tools.mjs](../../3.5-testing-basics/quality-lab/verify-tools.mjs)（第 232–239 行）：
  - 第 232 行定义教学标题子集正则 `/^[a-z]+(?:\([^)]+\))?!?: \S.+$/u`；
  - 第 233–234 行断言合法标题 `fix(parser)!: 修复解码契约` 与 `docs: 补充说明` 返回 `true`；
  - 第 235 行断言无结构标题 `随便提交` 返回 `false`。

## 预期输出摘要

1. `pnpm verify:tools` 输出 `Quality tool checks: 9 passed`。
2. 对应核验项 `Conventional Commit header examples` 详情明确标示：
   - `Project educational header subset only, not a full specification parser`
   - 提醒学习者：该单行正则仅演示标题结构，不解析多行正文与 `BREAKING CHANGE:` 页脚，也无法判断 `type` 是否与实际代码 diff 语义相符。

[返回理论笔记](../../../../1-notes/03-engineering/3.4-code-quality/3.4.5.conventional-commits.md) · [前往独立练习](../../../../3-exercises/03-engineering/3.4-code-quality/3.4.5.conventional-commits.md)
