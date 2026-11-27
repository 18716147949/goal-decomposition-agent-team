# Worked example · go 族（出行）, allocate mode

领域族 `go` 的完整走法。build / study / buy / audit / decide 族的例子见 [example-build](example-build.md)。

The case is real: one person, 7 nights, Japan, departing 2027-01-25. It was run twice, and the second run is the one worth copying.

## What the first run got wrong

- It spawned three agents and produced delivery files. The user wanted the briefs, not the work.
- It searched before deciding anything structural, so it spent searches on questions arithmetic could answer.
- It reported a fare whose return date was one day off the goal, and let it sit in a total.

Each of those is now blocked by a rule: mode, tier, and the recompute check.

## Gate, nine rows

```
| # | 项 | 答案 | 状态 | 依据 |
| 1 | goal | 1 人 7 晚，2027-01-25 出发 02-01 回 | given | 用户原话 |
| 2 | scope | 只出分工与简报，不代订不付款不办签 | assumed | profile |
| 3 | inputs | 出发城市/预算/目的地构成/签证状态 缺 4 项 | blocked | 无 |
| 4 | constraints | 单人、冬季、8 天 7 晚、硬出发日 | given | 用户原话 |
| 5 | deadline | 距出发 59 天，签证窗口偏紧 | given | 算得，V0 |
| 6 | budget | 未给 | blocked | 无 |
| 7 | decision rights | 订哪班、住哪家、是否付款归用户 | assumed | profile |
| 8 | output | 4 个产物 + 3 份简报文本块 | assumed | 本技能默认 |
| 9 | risks | 价格与房态需核，核不到给复核单 | assumed | research.md |
```
`预计 2 轮 / 3 个 agent / 约 15 分钟`

Rows 3 and 6 are the only blockers. They go out in one round, four questions at most, two options each.

## Research, tiered

- V0, computed with no search: 2027-01-25 is a Monday, 7 nights means 8 days, the trip spans 01-25 to 02-01, CNY 2027 falls on 02-06 so the return sits four days before it.
- V1, one search each: JPY to CNY rate, visa fee and processing time.
- V2, searched with a cap: live fares for the exact dates, capsule availability for the exact nights.
- V3, not searched: January is cold, Namba connects to Nara and Kyoto directly.

The fares were the failure case. Seven sites returned nothing usable: three JS-rendered, two bot-blocked, one dropped the query, one failed outright. Three route changes per number were spent, then capture stopped for that category and a manual check sheet went into the delivery instead of an invented range.

## Split, three agents

| agent | owns | does not own |
|---|---|---|
| researcher | live fares and 7-night availability, with links and check times | choosing, booking, paying |
| drafter | the day-by-day plan, 1-2 stops a day, outdoor stops before 16:30 | prices, totals |
| checker + coordinator | recomputes totals, lists unverified items, runs verification.md | editing the plan or the candidates |

Parallel: researcher and drafter, because neither needs the other's undecided variable. Serial: checker, after both.

## One brief, at 178 characters

```
## 行程编排 / drafter
- Owns：排 8 天逐日行程，每天 1-2 点，含京都奈良各一天往返。不拥有价格与总额。
- Shared goal：见共享头；本 agent 独占"每天怎么排"这个未定变量。
- Input：01_gate.md 的日期与节奏；03_research.md 的日落与票价常量。
- Steps：1 定骨架 2 每天 1-2 点并写清季节理由 3 每段交通给线路票价 4 自查户外点是否 16:30 前收
- Output：02_itinerary.md，逐日小节 + 地面开销汇总 + 可替换项。
- Done means：8 天可照表走完，每天不超 2 点，地面开销有数字。
- Limits：不查价不算总额；核不准标需现场确认；不排需抽签的项目。
- Handoff：02_itinerary.md → 必查 (1) 每日小计之和 (2) 有没有漏门票 (3) 返程日是否撞航班 → 退回 drafter
```

## What this example teaches

- The gate is what makes the team work. Without a budget and a base city, two agents aim at different trips.
- The tier decides the search count. Most of this run needed no search at all.
- A manual check sheet is a deliverable. An invented range is not.
- allocate mode stops at the briefs. Nothing runs until the user says so.
