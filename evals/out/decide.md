# C8 · decide

- family: decide
- family_reason: 迁移与否是一个有争议的取舍，需要两边对撞后裁决，属决策评审族
- agents: analyst, analyst, critic, coordinator
- producer_checker_separate: yes
- searches: V0=0 V1=1 V2=5 total=6

## 闸门

| # | 项 | 答案 | 状态 | 依据 |
|---|---|---|---|---|
| 1 | goal | 判断团队是否值得从 Vue 迁到 React，并给可拍板的建议 | given | 用户原话 |
| 2 | scope | 只做技术与管理层面的论证，不动现有代码、不排期实施 | assumed | 族默认 |
| 3 | inputs | 团队规模、现有代码量、迁移窗口、是否有人熟 React | blocked | 用户未给 |
| 4 | constraints | 迁移窗口与人力上限未给；不停业务 | assumed | 族默认 |
| 5 | deadline and pace | 未给，默认一周内出结论 | assumed | profile |
| 6 | resources and commitment | 迁移成本以人力月计，需给出区间 | assumed | 族默认 |
| 7 | decision rights | 最终迁不迁由用户定，裁判只给取舍与失效条件 | assumed | 族默认 |
| 8 | output | 决策备忘：两案对撞 + 裁决 + 失效条件 | assumed | 族默认 |
| 9 | risks and verification | 两案若用不同数字即为假对抗；生态数据时效性强 | blocked | 需统一取数 |

预计 2 轮 / 4 个 agent / 约 70 分钟

**本轮问一项（第 3）：团队与代码现状。** 人数与代码量决定迁移是六个月还是两周，缺了它两案都只能空谈。

## 分工

| agent | 拥有 | 不拥有 | 交付物 | 验收测试 |
|---|---|---|---|---|
| analyst | 支持案：论证迁移收益与路径，用共享头的同一组数字 | 最终裁决 | 01_for.md | 三条理由各挂一个数字 |
| analyst | 反对案：论证不迁的理由与代价，用同一组数字 | 最终裁决 | 02_against.md | 三条理由 + 一条自我否定条件 |
| critic | 裁判：判谁的证据更硬，给取舍与失效条件 | 重写两案 | 03_verdict.md | 明确给出取舍而非复述 |
| coordinator | 收口与数字一致性检查 | 替用户决定 | 03_verdict.md 末节 | 两案数字同源 |

同名两席为立场切法的固定形态：同一组输入，两个立场，禁止合为一人。

## 简报

```brief analyst
- Agent name: analyst
- Owns：反对案：用同一组数字论证不迁的理由与代价。不拥有裁决、不改支持案。
- Shared goal：见共享头；独占「反对立场」。
- Input：02_plan.md 共享头的团队规模、代码量、窗口；03_research.md 的生态数据；不得先看支持案。
- Steps：1 列三条最强理由 2 每条挂一个数字 3 量化重写与学习成本 4 写自我否定条件
- Output：02_against.md，三条理由 + 成本区间 + 自我否定条件。
- Done means：三条理由各挂数字，成本给人力月区间，自我否定条件可检验。
- Limits：不曲解数据、不用情绪代替数字、不写「综合考虑」。
- Handoff：02_against.md → 必查 (1) 数字与共享头同源 (2) 三条各有依据 (3) 有无自我否定条件 → 退回 analyst
```

```brief critic
- Agent name: critic
- Owns：裁判：比较两案证据强度，给取舍与失效条件。不拥有重写两案、不替用户拍板。
- Shared goal：见共享头；独占「裁决」。
- Input：01_for.md 与 02_against.md，两案同读；03_research.md 为共同事实源。
- Steps：1 核两案数字是否同源 2 逐条比较证据强度 3 给出取舍与置信度 4 写失效条件与不可逆提醒
- Output：03_verdict.md，数字一致性核对 + 证据对比表 + 裁决 + 失效条件。
- Done means：明确写出选哪一边，理由挂在证据强度上，失效条件可检验。
- Limits：不复述两案、不写「各有优劣」了事；数字不同源先退回重取再裁。
- Handoff：03_verdict.md → 必查 (1) 已给取舍 (2) 失效条件可检验 (3) 两案数字同源 → 退回 critic
```

## 交接

交接: 01_for.md + 02_against.md → 下游必查 (1) 数字同源 (2) 各三条理由 (3) 无「综合考虑」 → 退回 analyst

交接: 03_verdict.md → 下游必查 (1) 取舍明确 (2) 失效条件可检验 (3) 不可逆动作已标 → 退回 critic

## 验收

| # | 检查 | 结果 | 证据 |
|---|---|---|---|
| 1 | Numbers as given | PASS | Vue 与 React 原样保留，未替换目标 |
| 2 | Consistency of keys | PASS | 两案使用同一组版本与代码量 |
| 3 | Traced external numbers | PASS | 生态数据带来源与时间 |
| 4 | Unverified isolation | PASS | 迁移工期为区间且标未核实 |
| 5 | Totals recomputed | PASS | 人力月由人数与周数复算 |
| 6 | Shared header once | PASS | 只在 02_plan.md 出现一次 |
| 7 | Brief size | PASS | 两份均 ≤180 字 |
| 8 | Agent necessity | PASS | 两席 analyst 立场不同，critic 独立 |
| 9 | Handoff contract | PASS | 两条交接均含三项必查与退回对象 |
| 10 | Mode discipline | PASS | 未动代码、未排期、未替用户决定 |
| 11 | Domain fit | PASS | 两案同组数字 + 裁决含失效条件 |
| 12 | decide 追加：少数派 | PASS | 反对案原话保留在裁决附件 |
