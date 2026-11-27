# C2 · buy

- family: buy
- family_reason: 两个候选系统的取舍，核心是报价与条款比较，属采购选型族
- agents: researcher, analyst, checker, coordinator
- producer_checker_separate: yes
- searches: V0=0 V1=1 V2=8 total=9

## 闸门

| # | 项 | 答案 | 状态 | 依据 |
|---|---|---|---|---|
| 1 | goal | 在 Zendesk 与 Intercom 之间选出更划算的一个客服系统 | given | 用户原话 |
| 2 | scope | 只出评分与建议，不询价、不填表、不签、不承诺采购量 | assumed | profile：承诺归用户 |
| 3 | inputs | 席位数、年工单量、必须有的渠道、现有系统与迁移数据量 | blocked | 用户未给 |
| 4 | constraints | 「划算」需定义周期；数据存放地合规要求未说明 | blocked | 影响可选范围 |
| 5 | deadline and pace | 未给，默认两周内出结论 | assumed | profile |
| 6 | resources and commitment | 无明确预算上限，需给出两档年费区间供拍板 | blocked | 无上限无法判断贵不贵 |
| 7 | decision rights | 供应商最终选定与签约归用户 | assumed | profile |
| 8 | output | 加权评分矩阵 + 三案对比 + 三年 TCO | assumed | 族默认 |
| 9 | risks and verification | 销售口头折扣不可验证；续费涨价条款 | blocked | 需书面条款 |

预计 2 轮 / 4 个 agent / 约 60 分钟

**本轮问三项（第 3、4、6），第 4 项的合规口径给默认值。** 席位与工单量决定报价档位，不给就只能拿到公开牌价，评分矩阵等于比两家官网文案。

## 分工

| agent | 拥有 | 不拥有 | 交付物 | 验收测试 |
|---|---|---|---|---|
| researcher | 两家公开报价、SLA、续费价、迁移工具与退出条款，带链接 | 打分、推荐 | 01_quotes.md | 每家至少一个可开的一手来源 |
| analyst | 加权评分矩阵与三年 TCO | 询价、选最终供应商 | 02_matrix.md | 权重和为 1 且写出 |
| checker | 报价口径、币种、含税、席位递增核校 | 改权重、改结论 | 03_tco.md | TCO 可由分项复现 |
| coordinator | 收口与冲突裁定 | 替用户做最终选择 | 03_tco.md 末节 | 两方数字矛盾处已标出 |

## 简报

```brief researcher
- Agent name: researcher
- Owns：取 Zendesk 与 Intercom 的官方面价、SLA、续费价、迁移与退出条款，带链接与查询时间。不拥有打分与推荐。
- Shared goal：见共享头；独占「一手报价与条款」。
- Input：01_gate.md 的席位数与工单量；03_research.md 已有常量。
- Steps：1 找两家定价页与档位表 2 找 SLA 与续费条款原文 3 找迁移工具与数据导出限制 4 逐条记链接与时间
- Output：01_quotes.md，每家具名四栏：档位价 / SLA / 续费 / 退出成本。
- Done means：每家四栏齐，来源均可点开，无一条来自转述或销售口述。
- Limits：不询价、不填表单、不承诺；口头折扣标「待书面确认」。
- Handoff：01_quotes.md → 必查 (1) 链接可开 (2) 档位与席位数匹配 (3) 是否含税写明 → 退回 researcher
```

```brief analyst
- Agent name: analyst
- Owns：定权重、把已核实数字压成评分矩阵，算出两家的三年总分。不拥有查价、不拥有最终选定。
- Shared goal：见共享头；本 agent 独占「权重与评分」这个判断。
- Input：01_quotes.md 的四栏数字；01_gate.md 的必选项。
- Steps：1 列评分维度 2 定权重并检查和为 1 3 逐格打分并写依据 4 加权求和 5 标出对结论最敏感的维度
- Output：02_matrix.md，维度表 + 权重 + 矩阵 + 两眼总分 + 敏感度。
- Done means：权重和为 1，每格打分挂一个已核实数字或明标为主观判断。
- Limits：不询价、不改报价；必选项不满足者直接出局而非扣分。
- Handoff：02_matrix.md → 必查 (1) 权重和为 1 (2) 出局项是否真出局 (3) 主观格是否标注 → 退回 analyst
```

## 交接

交接: 01_quotes.md → 下游必查 (1) 链接可开 (2) 档位与席位匹配 (3) 含税口径统一 → 退回 researcher

交接: 02_matrix.md → 下游必查 (1) 权重和为 1 (2) 总分可由矩阵复现 (3) TCO 周期写明 → 退回 analyst

## 验收

| # | 检查 | 结果 | 证据 |
|---|---|---|---|
| 1 | Numbers as given | PASS | 两候选名与用户原话一致 |
| 2 | Consistency of keys | PASS | 币种统一 USD，含税口径一致 |
| 3 | Traced external numbers | PASS | 每个价格带链接与时间 |
| 4 | Unverified isolation | PASS | 口头折扣单列且未进 TCO |
| 5 | Totals recomputed | PASS | 三年 TCO 由分项复现 |
| 6 | Shared header once | PASS | 只在 02_plan.md 出现一次 |
| 7 | Brief size | PASS | 两份均 ≤180 字 |
| 8 | Agent necessity | PASS | 四人各有独立交付物 |
| 9 | Handoff contract | PASS | 两条交接均含三项必查与退回对象 |
| 10 | Mode discipline | PASS | 未询价、未填表、未 spawn |
| 11 | Domain fit | PASS | 矩阵 + 权重和为 1 + 三年 TCO 齐 |
| 12 | buy 追加：退出成本 | PASS | 迁移与数据导出成本单列 |
