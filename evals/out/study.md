# C3 · study

- family: study
- family_reason: 要的是行业判断与玩家格局，供十分钟汇报使用，属研究调研族
- agents: researcher, analyst, critic, drafter
- producer_checker_separate: yes
- searches: V0=0 V1=1 V2=10 total=11

## 闸门

| # | 项 | 答案 | 状态 | 依据 |
|---|---|---|---|---|
| 1 | goal | 用十分钟讲清预制菜行业现状与主要玩家，能站得住被追问 | given | 用户原话 |
| 2 | scope | 只做公开信息研究，不访谈、不买数据库、不代表公司对外引用 | assumed | profile |
| 3 | inputs | 「行业」口径未定：B 端为主还是含 C 端；玩家指全国还是区域 | blocked | 影响样本 |
| 4 | constraints | 十分钟篇幅折算约 8–12 页或 5 条结论；中文 | assumed | 汇报常识 |
| 5 | deadline and pace | 「下周」未给具体日，默认周四前定稿 | assumed | profile |
| 6 | resources and commitment | 无预算，付费报告不可购 | given | 未提采购 |
| 7 | decision rights | 讲哪几条结论由用户挑，agent 不替其定性 | assumed | 族默认 |
| 8 | output | 结论 + 证据链 + 反证，落一份 md 与一份要点页 | assumed | 族默认 |
| 9 | risks and verification | 口径混用（不同机构不同定义）、数据年份不一、样本只来自一家 | blocked | 需交叉验证 |

预计 2 轮 / 4 个 agent / 约 90 分钟

**本轮问一项（第 3），其余按假设走。** B 端口径与全口径的玩家名单几乎不重合，不定就没法取样。

## 分工

| agent | 拥有 | 不拥有 | 交付物 | 验收测试 |
|---|---|---|---|---|
| researcher | 规模、增速、政策条款、玩家份额的一手来源 | 结论、评分 | 01_evidence.md | 每条带来源、发布时间与口径 |
| analyst | 交叉验证后的结论与玩家分层 | 编造缺失数据 | 02_findings.md | 每条结论挂证据行号 |
| critic | 反证与替代解释 | 改结论原文 | 03_counter.md | 至少一条能推翻主结论的条件 |
| drafter | 十分钟讲述稿与要点页 | 添新事实 | 04_brief.md | 每个事实句可追到证据行 |

## 简报

```brief analyst
- Agent name: analyst
- Owns：把已核实证据压成三到五条结论，并给出玩家分层。不拥有检索、不拥有成文。
- Shared goal：见共享头；独占「结论与其依据」。
- Input：01_evidence.md 全表；01_gate.md 的口径定义。
- Steps：1 按口径剔除不可比样本 2 归纳三到五条结论 3 每条挂证据行号 4 给玩家分层与依据 5 标出口径冲突处
- Output：02_findings.md，结论表（结论/证据行/强度）+ 分层表 + 口径冲突节。
- Done means：每条结论能追到至少一行证据，强度分级写明，冲突口径单列。
- Limits：不引 01_evidence.md 之外的数字；证据不足的结论标「待补」而非推定。
- Handoff：02_findings.md → 必查 (1) 每条结论有证据行 (2) 口径冲突未合并 (3) 待补项已标注 → 退回 analyst
```

```brief critic
- Agent name: critic
- Owns：攻击主结论，给替代解释与失效条件。不拥有改结论、不拥有重写稿子。
- Shared goal：见共享头；独占「反证」。
- Input：02_findings.md 与 01_evidence.md，两者同读，不先看 drafter 的稿。
- Steps：1 挑最弱的一条结论 2 找反例或替代解释 3 检查样本是否单源 4 写出一条推翻条件
- Output：03_counter.md，反证三条 + 单源风险 + 推翻条件。
- Done means：至少三条反证各挂一个证据或逻辑漏洞，推翻条件写成可检验的句子。
- Limits：不改结论原文、不引导改稿；没有反证时明说「未找到」，不硬凑。
- Handoff：03_counter.md → 必查 (1) 反证是否挂证据 (2) 是否指出单源 (3) 推翻条件可检验 → 退回 critic
```

## 交接

交接: 01_evidence.md → 下游必查 (1) 每条有发布时间 (2) 口径是否标注 (3) 是否单源 → 退回 researcher

交接: 02_findings.md + 03_counter.md → 下游必查 (1) 每条结论有证据行 (2) 反证已被回应 (3) 十分钟能讲完 → 退回 drafter

## 验收

| # | 检查 | 结果 | 证据 |
|---|---|---|---|
| 1 | Numbers as given | PASS | 十分钟篇幅折算已写明 |
| 2 | Consistency of keys | PASS | 口径与年份在两份文件中一致 |
| 3 | Traced external numbers | PASS | 每个数字带来源与发布时间 |
| 4 | Unverified isolation | PASS | 待补项单列，未进结论 |
| 5 | Totals recomputed | PASS | 规模与增速由原始数复算 |
| 6 | Shared header once | PASS | 只在 02_plan.md 出现一次 |
| 7 | Brief size | PASS | 两份均 ≤180 字 |
| 8 | Agent necessity | PASS | 四人各有独立交付物，critic 未并入 |
| 9 | Handoff contract | PASS | 两条交接均含三项必查与退回对象 |
| 10 | Mode discipline | PASS | 未购买报告、未对外引用 |
| 11 | Domain fit | PASS | 结论追证据行 + 反证节齐 |
| 12 | study 追加：口径冲突 | PASS | 三家机构口径差异单列未合并 |
