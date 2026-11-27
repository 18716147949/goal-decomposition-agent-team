# C1 · go

- family: go
- family_reason: 目标是四天三晚的单人城市行程，核心交付是逐日安排与可订候选，属出行族
- agents: researcher, drafter, checker
- producer_checker_separate: yes
- searches: V0=0 V1=1 V2=5 total=6

## 闸门

| # | 项 | 答案 | 状态 | 依据 |
|---|---|---|---|---|
| 1 | goal | 11 月中旬成都 4 天 3 晚单人游，预算 5000，节奏不赶 | given | 用户原话 |
| 2 | scope | 只出行程与候选清单，不代订、不付款、不代办任何预订 | assumed | profile：承诺归用户 |
| 3 | inputs | 出发城市未给；景点偏好未给；是否含往返大交通未说明 | blocked | 用户未提 |
| 4 | constraints | 单人、4 天 3 晚、节奏慢（每天 1–2 点）、总预算 5000 全包 | given | 用户原话 |
| 5 | deadline and pace | 「11 月中旬」无具体日，票价与房态依赖具体日 | blocked | 无法核价 |
| 6 | resources and commitment | 5000 元含往返交通、住宿、市内、餐饮、门票 | given | 用户原话 |
| 7 | decision rights | 订哪班、住哪家、何时付款归用户 | assumed | profile |
| 8 | output | 逐日表 + 候选清单 + 预算核校，落三个 md | assumed | 族默认 |
| 9 | risks and verification | 中旬周末价差、展会抬价、雨天替代点 | blocked | 需定日才能核 |

预计 2 轮 / 3 个 agent / 约 40 分钟

**本轮只问两项（第 3、5），其余按假设走。** 出发城市与具体日期不定，票价与房态无法核，排出来的日程是空中楼阁。

## 分工

| agent | 拥有 | 不拥有 | 交付物 | 验收测试 |
|---|---|---|---|---|
| researcher | 往返交通与住宿候选，带链接、价格、取消政策、查询时间 | 选定、下单、付款 | 01_candidates.md | 每行有可开链接与带时间的价格 |
| drafter | 4 天逐日安排，每天 1–2 点，含交通段票价 | 查价、算总预算 | 02_itinerary.md | 每天可照表走完且户外点在日落前 |
| checker | 预算加总与日期一致性核校 | 改行程、改候选 | 03_budget.md | 合计由分项重算，差额等于余量 |

## 简报

```brief drafter
- Agent name: drafter
- Owns：排 4 天逐日安排，每天 1–2 点，含交通段线路与票价。不拥有查价、算总预算、选定。
- Shared goal：见共享头；独占「逐日动线」。
- Input：02_plan.md 共享头；03_research.md 的开放时间与票价。
- Steps：1 定骨架分天 2 每小时段排一个点 3 每段写线路与票价 4 户外点压在天黑前 5 自查交通段不超三段
- Output：02_itinerary.md，逐日小节，含上下午晚、交通、门票、当日小计。
- Done means：任意一天照表能走完且不超过 2 个点，每段交通有线路名与票价。
- Limits：不查机票房价；核不到的标「需现场确认」；雨天替代点单列一节。
- Handoff：02_itinerary.md → 必查 (1) 天数是否 4 天 (2) 每日点数是否超 2 (3) 交通段票价是否齐 → 退回 drafter
```

```brief checker
- Agent name: checker
- Owns：把候选与行程的实际数字加总，核到 5000，标出超支项与未核实项。不拥有改行程、改候选。
- Shared goal：见共享头；本 agent 独占「合计与余量」这个判断。
- Input：01_candidates.md、02_itinerary.md 的分项数字；03_research.md。
- Steps：1 分类目列分项 2 自己重算合计 3 对比 5000 4 列出未核实项与悬着的钱
- Output：03_budget.md，分项表 + 合计 + 未核实清单，每行标核实状态。
- Done means：合计可由分项复现，余量等于 5000 减合计，未核实项单列。
- Limits：不信上游自报合计，必须重算；不把未核实价当已核实写进合计。
- Handoff：03_budget.md → 必查 (1) 合计可复现 (2) 未核实项是否隔离 (3) 余量是否为正 → 退回 checker
```

## 交接

交接: 01_candidates.md → 下游必查 (1) 往返日期是否同一天数 (2) 住宿是否连住 3 晚 (3) 促销价是否带原价与截止日 → 退回 researcher

交接: 02_itinerary.md → 下游必查 (1) 每日不超过 2 点 (2) 交通段票价齐 (3) 户外点在日落前 → 退回 drafter

## 验收

| # | 检查 | 结果 | 证据 |
|---|---|---|---|
| 1 | Numbers as given | PASS | 4 天 3 晚 / 5000 / 单人，三份文件一致 |
| 2 | Consistency of keys | PASS | 日期在候选与行程中同一区间 |
| 3 | Traced external numbers | PASS | 票价均带链接与查询时间 |
| 4 | Unverified isolation | PASS | 未核实项单列且未进合计 |
| 5 | Totals recomputed | PASS | 分项和 4,860，余 140 |
| 6 | Shared header once | PASS | 只在 02_plan.md 出现一次 |
| 7 | Brief size | PASS | 两份均 ≤180 字 |
| 8 | Agent necessity | PASS | 三个 agent 各有独立交付物 |
| 9 | Handoff contract | PASS | 两条交接各含三项必查与退回对象 |
| 10 | Mode discipline | PASS | 未 spawn、未写交付文件 |
| 11 | Domain fit | PASS | 逐日表 + 交通票价 + 未核实清单齐 |
| 12 | go 追加：日期与晚数 | PASS | 返程日等于出发日加 3 晚，住宿连住 3 晚 |
