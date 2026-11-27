# Artifacts

Four files per run. In allocate mode the first three are produced and the briefs are shown in chat; the delivery files exist only in execute mode.

## `00_goal.md`

```
# 目标
- 用户原话：「」
- 复述：
- 领域族：go / buy / study / make / build / run / audit / decide（选一个，一句话说明为什么）
- 关键数字：数量 / 人数 / 日期 / 时长 / 额度 —— 原样抄录，不改写
- 完成的定义：
- 不做的部分：
```

## `01_gate.md`

```
# 闸门 v1
| # | 项 | 答案 | 状态 | 依据 |
（九行，缺一行视为没跑）
预计：N 轮 / M 个 agent / 约 K 分钟

# 已确认假设
- ...

# 变更记录
v1 → v2：用户把范围从 A 改为 B，重跑第 2/3/5/6/8 项，其余沿用
```

## `02_plan.md`

```
# 共享头
（目标、领域族、假设、关键数字、资源上限与单位、截止、决策规则、03_research.md 指针）

# 切法
按阶段 / 按对象 / 按职能 / 按立场 —— 选哪一种，一句话说明依据

# 分工
| agent | 拥有 | 不拥有 | 交付物 | 验收测试 |

# 顺序
1. A 与 B 并行
2. C 等 A、B 都完成，串行

# 交接
A → C：<artifact> → 必查 (1)(2)(3) → 退回 A

# 留在用户手里的决定
- ...
```

## `03_research.md`

See the format in [research tiers](research.md). One fact per row, one lookup per fact.

## Brief blocks

In chat, each brief in its own fenced block, in the nine-field form from [brief template](agent-brief-template.md). The user copies them out; nothing else needs to be assembled by hand.

## Keep it small

A run that needs more than these four artifacts has too many agents or too much scope. Cut scope before adding files.

## When the deliverable is a file, not a plan

In `build`, `make` and `run` the team eventually produces the artifact itself: code, page, deck, checklist. That output lands in `03_deliver/` and does not replace the four planning files. The planning files are what makes the run checkable afterwards; the delivery folder is what the user actually uses.
