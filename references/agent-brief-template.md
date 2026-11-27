# Agent brief template

Copy once per agent. The shared header is written once in `02_plan.md`; a brief cites it and never repeats it.

## Shared header, written once in `02_plan.md`

```
## 共享头
- 目标（用户原话）：
- 领域族：go / buy / study / make / build / run / audit / decide
- 已确认假设：
- 关键数字：数量 / 人数 / 日期 / 时长 / 额度（原样抄录）
- 资源上限与单位：预算、人力、算力、额度，含币种与口径
- 截止与关键时点：
- 决策规则：涉及花钱、对外承诺、不可逆动作的选择归用户
- 参考：03_research.md（本单唯一事实来源，禁止重复查）
```

## The nine fields

| Field | Content | Limit |
|---|---|---|
| Agent name | Fixed vocabulary, see below | 1 word |
| Owns | One sentence: owns X, does not own Y | 1 sentence |
| Shared goal | `见共享头` plus the one variable this agent owns | 1 line |
| Input | Files and numbers it starts from, with paths | 2 lines |
| Steps | 3 to 5 numbered steps | 5 lines |
| Output | Format, length, required parts, file path | 3 lines |
| Done means | One test that can pass or fail | 1 line |
| Limits | What it must not do, and what it marks unverified | 2 lines |
| Handoff | Artifact passed, three checks the receiver runs, who it returns to | 3 lines |

Target: at most 180 Chinese characters or about 120 English words per brief, excluding field names and the shared header citation.

## Over the limit? cut in this order

Measured on eight eval cases: five of eight briefs ran 181–209 characters on the first pass, so this is the normal case, not the exception. Cut in this order, stopping as soon as you are under.

1. `Shared goal` → `见共享头；独占「X」。` Never restate the goal, never write 「本 agent 独占「X」这个交付物」 — that phrasing alone costs about 20 characters.
2. `Steps` → verb plus object, no purpose clause. `2 抽事实并记位置`, not `2 把材料里的事实抽出来并记录在哪个位置`.
3. `Output` → file name plus required parts. Drop format description, drop 「格式为」.
4. `Limits` → merge same-family prohibitions into one sentence.
5. `Owns` → keep the "does not own" half, cut the descriptive middle.

Never cut `Done means`. It is the only field that stays fixed: it is the test that decides PASS or FAIL, and a brief without it cannot be rejected.

## Naming vocabulary

Nine names. Pick the one that matches the responsibility; the vocabulary is closed so the coordinator can tell at a glance whether two agents overlap.

| Name | Use for | Typical family |
|---|---|---|
| researcher | Finds and verifies external facts and candidates, with sources and check times | go, buy, study, run |
| extractor | Pulls structured facts out of material the user already has: files, logs, code, tables, pages. Does not judge | audit, study |
| analyst | Turns verified facts into judgment: scoring, weighting, attribution, a recommendation with a basis | buy, study, decide, build |
| drafter | Writes the deliverable from verified material: document, script, plan, copy | make, study, build |
| builder | Produces the working artifact: code, page, spreadsheet, script, prototype | build, make |
| critic | Attacks the output: finds counter-examples, gaps, inconsistencies. Does not rewrite | make, study, audit, decide |
| checker | Verifies numbers, links, totals, fields and coverage line by line, and returns PASS or FAIL | every family |
| operator | Prepares the ready-to-execute checklist and forms. Never submits, books or publishes | run, go, make |
| coordinator | Tracks order, spots conflicts, runs the closing verification, reports to the user | every family with 3+ agents |

`booker` is the older alias of `operator`, kept for booking-heavy goals only. Do not invent names outside this list; a name that does not fit means the responsibility is unclear, not that the vocabulary is short.

## Handoff, exactly three lines

```
交接: 上游产出 <file> → 下游必查 (1) ... (2) ... (3) ... → 不通过退回 <agent>
```

## Worked brief A · build

```
## 接口实现 / builder
- Owns：按已确认的接口契约实现 /api/orders 三个端点与单元测试。不拥有改数据库结构、不改前端、不部署。
- Shared goal：见共享头；本 agent 独占"端点实现"这个交付物。
- Input：02_plan.md 共享头；03_research.md 的依赖版本与限额；analyst 产出的 01_contract.md。
- Steps：1 读契约逐条列字段 2 实现三个端点 3 写测试覆盖契约每条 4 本地跑通并贴命令与输出
- Output：src/api/orders.ts + test/orders.test.ts，测试逐条对应契约编号；附运行命令与输出。
- Done means：本地测试全绿，且契约每一条都有对应用例名。
- Limits：不改契约、不改表结构；未跑通的用例写「未执行」并给下一条命令，不写「预计通过」。
- Handoff：01_contract.md 与代码 → 必查 (1) 契约字段是否全覆盖 (2) 测试是否自证 (3) 是否动了范围外文件 → 退回 builder
```

## Worked brief B · study

```
## 竞品取证 / researcher
- Owns：找到三家指定竞品的定价页、功能清单与最近一次融资公告，带链接与抓取时间。不拥有评分、不拥有结论。
- Shared goal：见共享头；本 agent 独占"一手来源与原始数字"。
- Input：01_gate.md 的三家名单；03_research.md 已有常量。
- Steps：1 每家找定价页与功能页 2 找最近融资或财报公告 3 逐条记链接与时间 4 抓不到的写复核单行
- Output：01_evidence.md，每家具名三栏：定价 / 功能 / 融资，每格带链接与时间。
- Done means：每家至少两条可点开的一手来源，没有一个数字是转述。
- Limits：不用二手汇总代替官网；核不到标未核实并给深链；不写比较结论。
- Handoff：01_evidence.md → 必查 (1) 链接可开 (2) 时间在 30 天内 (3) 三家口径是否同一版本 → 退回 researcher
```
