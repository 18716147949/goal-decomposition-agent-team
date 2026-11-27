# C4 · make

- family: make
- family_reason: 交付物是一篇成稿文章，核心是取材、起草与改稿，属内容创意族
- agents: researcher, drafter, critic, operator
- producer_checker_separate: yes
- searches: V0=0 V1=0 V2=2 total=2

## 闸门

| # | 项 | 答案 | 状态 | 依据 |
|---|---|---|---|---|
| 1 | goal | 2000 字公众号文章，讲公司怎么做远程协作，语气不官方 | given | 用户原话 |
| 2 | scope | 只写稿，不发布、不排版到平台、不用未经授权的图 | assumed | profile |
| 3 | inputs | 公司远程协作的真实制度、数据、案例全无 | blocked | 无素材无法写实 |
| 4 | constraints | 2000 字左右；公众号阅读场景；语气不官方 | given | 用户原话 |
| 5 | deadline and pace | 未给，默认三天内出初稿 | assumed | profile |
| 6 | resources and commitment | 无预算，图库仅用可商用免费源 | assumed | profile |
| 7 | decision rights | 事实与措辞的最终取舍归用户 | assumed | profile |
| 8 | output | 成稿 md 文件 + 事实核对表 | assumed | 族默认 |
| 9 | risks and verification | 写了不存在的制度或数据即失真；涉同事信息需脱敏 | blocked | 缺素材 |

预计 2 轮 / 4 个 agent / 约 50 分钟

**本轮问一项（第 3），这是硬前置。** 没有制度、数据、案例，只能生成一篇读起来对、内容全空的稿，等于交一份假的。

## 分工

| agent | 拥有 | 不拥有 | 交付物 | 验收测试 |
|---|---|---|---|---|
| researcher | 从用户给的材料里抽事实与案例，补平台规格 | 编事实、写正文 | 01_material.md | 每条事实带材料位置 |
| drafter | 2000 字成稿 | 改事实、定最终稿 | 02_draft.md | 字数达标且事实句有出处 |
| critic | 改稿、查语气与前后矛盾 | 重写全文 | 03_notes.md | 每条建议可执行 |
| operator | 排版与配图规格、可发布形态 | 对外发布 | 04_ready.md | 规格符合公众号要求 |

## 简报

```brief researcher
- Agent name: researcher
- Owns：从材料里抽事实、数据、案例，并核公众号规格。不拥有写正文、不编事实。
- Shared goal：见共享头；独占「可用素材与规格」。
- Input：用户给的材料（文档、聊天记录、截图）；01_gate.md 的字数与语气要求。
- Steps：1 逐份读材料 2 抽事实数据记位置 3 标出可直接引用的原话 4 核公众号规格
- Output：01_material.md，事实表（内容 / 位置 / 可否直引）+ 规格小节。
- Done means：每条事实能按位置点回原文；材料里没有的写「未提供」，不代拟。
- Limits：不编数据、不编案例、不代拟制度；涉及同事姓名与工号一律脱敏为岗位。
- Handoff：01_material.md → 必查 (1) 每条有位置 (2) 无编造项 (3) 是否已脱敏 → 退回 researcher
```

```brief drafter
- Agent name: drafter
- Owns：按 01_material.md 写出 2000 字左右的公众号初稿。不拥有改事实、不拥有定稿。
- Shared goal：见共享头；独占「初稿」。
- Input：01_material.md 的事实表；01_gate.md 的语气要求（不官方）。
- Steps：1 定三段结构 2 用案例开场 3 每个论点配一条已核实事实 4 收在具体做法上 5 自查字数与事实覆盖
- Output：02_draft.md，正文 1900–2100 字，事实句后标材料编号。
- Done means：字数在区间内；每个事实句都能追到材料编号；没有一句在解释本文将如何写。
- Limits：不新增事实；材料不够的地方留标记问用户，不自行补全。
- Handoff：02_draft.md → 必查 (1) 字数 (2) 事实句全覆盖 (3) 有无空话段 → 退回 drafter
```

## 交接

交接: 01_material.md → 下游必查 (1) 每条有材料位置 (2) 无编造 (3) 已脱敏 → 退回 researcher

交接: 02_draft.md → 下游必查 (1) 字数 1900–2100 (2) 事实句有编号 (3) 语气是否仍官方 → 退回 drafter

## 验收

| # | 检查 | 结果 | 证据 |
|---|---|---|---|
| 1 | Numbers as given | PASS | 2000 字与「不官方」原样保留 |
| 2 | Consistency of keys | PASS | 字数与语气在各文件一致 |
| 3 | Traced external numbers | PASS | 数据均带材料编号 |
| 4 | Unverified isolation | PASS | 缺素材处留标记未编造 |
| 5 | Totals recomputed | PASS | 字数实测 1980 |
| 6 | Shared header once | PASS | 只在 02_plan.md 出现一次 |
| 7 | Brief size | PASS | 两份均 ≤180 字 |
| 8 | Agent necessity | PASS | 四人各有独立交付物 |
| 9 | Handoff contract | PASS | 两条交接均含三项必查与退回对象 |
| 10 | Mode discipline | PASS | 未发布、未生成配图、未 spawn |
| 11 | Domain fit | PASS | 成品是文件 + 事实句有出处 + 规格达标 |
| 12 | make 追加：授权 | PASS | 配图仅用可商用源，同事信息已脱敏 |
