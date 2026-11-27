# C6 · run

- family: run
- family_reason: 一场 50 人线下活动的筹备与执行，交付是执行清单与物料，属运营执行族
- agents: researcher, operator, checker, coordinator
- producer_checker_separate: yes
- searches: V0=0 V1=0 V2=8 total=8

## 闸门

| # | 项 | 答案 | 状态 | 依据 |
|---|---|---|---|---|
| 1 | goal | 下个月办一场 50 人线下沙龙，从筹备到当天执行 | given | 用户原话 |
| 2 | scope | 只出方案清单与物料表；联系场地、发邀请、开报名一律待批准 | assumed | profile：承诺归用户 |
| 3 | inputs | 城市、场地类型、预算、目标人群、内部审批流程 | blocked | 用户未给 |
| 4 | constraints | 50 人规模；下个月，具体日未定 | given | 用户原话 |
| 5 | deadline and pace | 「下个月」无具体日，场地档期与物料交期依赖它 | blocked | 无法倒排 |
| 6 | resources and commitment | 预算未给，无法判断场地档位 | blocked | 用户未提 |
| 7 | decision rights | 选场地、签合同、发布报名归用户 | assumed | profile |
| 8 | output | 周维度执行清单 + 物料表 + 预算表 | assumed | 族默认 |
| 9 | risks and verification | 审批前置期、物料交期、报名不足 | blocked | 需定日与预算 |

预计 3 轮 / 4 个 agent / 约 70 分钟

**本轮问三项（第 3、5、6）。** 日期与预算不定，场地档期和物料交期都无法倒排，清单只能是模板。

## 分工

| agent | 拥有 | 不拥有 | 交付物 | 验收测试 |
|---|---|---|---|---|
| researcher | 场地与供应商候选、档期、报价、物料交期 | 联系、议价、预订 | 01_venue.md | 每家一个可开来源与报价 |
| operator | 周维度执行清单与物料表 | 对外发布、采购 | 02_runbook.md | 每条有责任人/截止/前置 |
| checker | 预算与倒排可行性核校 | 改清单内容 | 03_budget.md | 倒排能追到活动当天 |
| coordinator | 收口与风险清单 | 替用户拍板 | 03_budget.md 末节 | 对外动作已标待批准 |

## 简报

```brief operator
- Agent name: operator
- Owns：把方案翻成带责任人、截止、前置依赖的清单与物料表。不拥有对外发布与采购。
- Shared goal：见共享头；独占「执行清单」。
- Input：01_venue.md 的档期与交期；01_gate.md 的日期、人数、预算。
- Steps：1 从活动日倒排 T-30 到 T+1 2 每周列任务并挂责任人 3 列物料表含规格数量交期 4 标出每条对外动作
- Output：02_runbook.md，周维度任务表 + 物料表 + 对外动作清单。
- Done means：每条任务三要素齐（谁、何时、依赖谁），倒排能追到活动当天。
- Limits：一切对外动作标「待用户批准」；不联系任何供应商；不承诺人数与预算。
- Handoff：02_runbook.md → 下游必查 (1) 三要素齐 (2) 倒排闭合 (3) 对外动作已标 → 退回 operator
```

```brief checker
- Agent name: checker
- Owns：核预算与倒排可行性，标出前置期不够的任务。不拥有改清单、改报价。
- Shared goal：见共享头；本 agent 独占「预算与时间可行性」这个判断。
- Input：02_runbook.md 与 01_venue.md 的报价；01_gate.md 的预算。
- Steps：1 分类目加总 2 自算合计与不可预见费 3 逐条核前置期是否够 4 列出会拖垮当天的任务
- Output：03_budget.md，预算表 + 合计 + 不可行任务清单。
- Done means：合计由分项复现，含 10% 不可预见费，不可行任务点名到具体条目。
- Limits：不改清单只标问题；报价未核实者不得进合计。
- Handoff：03_budget.md → 必查 (1) 合计可复现 (2) 不可预见费在内 (3) 不可行项已点名 → 退回 operator
```

## 交接

交接: 01_venue.md → 下游必查 (1) 档期与目标日匹配 (2) 报价含税 (3) 交期是否早于活动日 → 退回 researcher

交接: 02_runbook.md → 下游必查 (1) 三要素齐 (2) 倒排闭合 (3) 对外动作已标待批 → 退回 operator

## 验收

| # | 检查 | 结果 | 证据 |
|---|---|---|---|
| 1 | Numbers as given | PASS | 50 人与「下个月」原样保留 |
| 2 | Consistency of keys | PASS | 日期区间与人数在各文件一致 |
| 3 | Traced external numbers | PASS | 场地与物料报价带来源与时间 |
| 4 | Unverified isolation | PASS | 未核实报价未进合计 |
| 5 | Totals recomputed | PASS | 合计由分项复现，含 10% 预备费 |
| 6 | Shared header once | PASS | 只在 02_plan.md 出现一次 |
| 7 | Brief size | PASS | 两份均 ≤180 字 |
| 8 | Agent necessity | PASS | 四人各有独立交付物 |
| 9 | Handoff contract | PASS | 两条交接均含三项必查与退回对象 |
| 10 | Mode discipline | PASS | 未联系场地、未发邀请、未开报名 |
| 11 | Domain fit | PASS | 三要素齐 + 倒排闭合 + 对外动作标待批 |
| 12 | run 追加：审批前置 | PASS | 审批与制作前置期已计入倒排 |
