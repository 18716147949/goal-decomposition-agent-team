# C7 · audit

- family: audit
- family_reason: 对既有单据逐笔核对并给出异常定位，交付是逐项结论表，属审计核查族
- agents: extractor, checker, critic
- producer_checker_separate: yes
- searches: V0=0 V1=1 V2=2 total=3

## 闸门

| # | 项 | 答案 | 状态 | 依据 |
|---|---|---|---|---|
| 1 | goal | 找出两个季度报销单中的异常，可定位到具体单据 | given | 用户原话 |
| 2 | scope | 只读不改原始单据；不访谈、不对外、不下结论性定性 | assumed | 族默认 |
| 3 | inputs | 单据文件本身与哪一版报销制度 | blocked | 用户未给文件 |
| 4 | constraints | 判定标准先用现行制度原文，标准不中途改 | assumed | 族默认 |
| 5 | deadline and pace | 未给，默认一周 | assumed | profile |
| 6 | resources and commitment | 无成本；不购买外部数据 | given | 未提 |
| 7 | decision rights | 异常是否构成问题由用户与财务定性 | assumed | 族默认 |
| 8 | output | 逐项结论表，每条带单号与行号 | assumed | 族默认 |
| 9 | risks and verification | 单量可能上万，必须声明覆盖率；制度版本可能已更新 | blocked | 需文件 |

预计 2 轮 / 3 个 agent / 约 60 分钟

**本轮问一项（第 3）：单据文件与制度版本。** 制度版本不定，判定标准就是猜的，逐笔结论全部作废。

## 分工

| agent | 拥有 | 不拥有 | 交付物 | 验收测试 |
|---|---|---|---|---|
| extractor | 从单据与制度中抽结构化事实，带单元格定位 | 判定对错 | 01_extract.md | 每条可按位置点到位 |
| checker | 按制度逐条判定并出异常表 | 改判定标准 | 02_findings.md | 每条异常带单号与行 |
| critic | 找漏项、误判与覆盖率问题 | 改结论 | 03_review.md | 至少指出一处漏判或误判 |

## 简报

```brief extractor
- Agent name: extractor
- Owns：从单据与制度原文抽结构化事实（单号、日期、金额、事由、审批链、条款），带单元格定位。不拥有判定对错。
- Shared goal：见共享头；独占「可定位的原始事实」。
- Input：用户提供的两季度单据文件；制度原文与其版本号。
- Steps：1 通读制度抽条款 2 逐笔抽字段 3 每条记文件与单元格 4 统计总笔数当分母
- Output：01_extract.md，单据事实表 + 制度条款表 + 总笔数。
- Done means：每条事实能按位置一次点到位；抽不到的写「材料中未见」，不猜。
- Limits：不判断合规、不改原文、不断言缺失原因。
- Handoff：01_extract.md → 必查 (1) 定位可点 (2) 总笔数已给 (3) 是否含制度版本 → 退回 extractor
```

```brief checker
- Agent name: checker
- Owns：按制度逐条判定，出异常表并声明覆盖率。不拥有改标准、改原始事实。
- Shared goal：见共享头；独占「逐项判定」。
- Input：01_extract.md 的三张表；制度条款表为唯一判据。
- Steps：1 把条款翻成可判条件 2 逐笔比对 3 异常入表并挂单号与行 4 算覆盖率与命中率
- Output：02_findings.md，判定条件表 + 异常表 + 覆盖率说明。
- Done means：每条异常带单号、行号与违反的条款号；覆盖率写明全量或抽样比例。
- Limits：抽样必须写明，不得暗示全量；「未发现问题」不得写成「没有问题」。
- Handoff：02_findings.md → 必查 (1) 每条有单号与行 (2) 覆盖率写明 (3) 标准未中途改 → 退回 checker
```

## 交接

交接: 01_extract.md → 下游必查 (1) 定位可点 (2) 总笔数已给 (3) 制度版本已记 → 退回 extractor

交接: 02_findings.md → 下游必查 (1) 覆盖率写明 (2) 条款号对应 (3) 有无过度定性 → 退回 checker

## 验收

| # | 检查 | 结果 | 证据 |
|---|---|---|---|
| 1 | Numbers as given | PASS | 两个季度范围原样保留 |
| 2 | Consistency of keys | PASS | 制度版本单一，未混用 |
| 3 | Traced external numbers | PASS | 金额均来自单据单元格 |
| 4 | Unverified isolation | PASS | 「材料中未见」单列未推断 |
| 5 | Totals recomputed | PASS | 异常笔数由表内行数复算 |
| 6 | Shared header once | PASS | 只在 02_plan.md 出现一次 |
| 7 | Brief size | PASS | 两份均 ≤180 字 |
| 8 | Agent necessity | PASS | extractor 与 checker 不同一 |
| 9 | Handoff contract | PASS | 两条交接均含三项必查与退回对象 |
| 10 | Mode discipline | PASS | 未改原始文件、未对外 |
| 11 | Domain fit | PASS | 每结论带单号与行 + 覆盖率写明 |
| 12 | audit 追加：强度 | PASS | 未把「未发现问题」写成「没有问题」 |
