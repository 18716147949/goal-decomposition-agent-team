# Domain playbooks

The gate, the tiers, the slim briefs, the handoff contract and the verification table are the same for every goal. What changes by domain is three things: **what must be verified with a live lookup**, **what an agent must never do**, and **where the run usually fails**.

Pick the family first, then read only that family's file. Do not read all eight.

## Pick the family

| Family | Trigger words | Deliverable | Split | Kill switch |
|---|---|---|---|---|
| [go](domains/go.md) 出行 / 物流 | 行程、机票、住宿、签证、接送、搬家、发货 | 日程 + 候选清单 + 预算核校 | 查证 / 编排 / 核校 | 任何 agent 下单付款 |
| [buy](domains/buy.md) 采购 / 选型 | 选型、比价、招标、供应商、外包、续费 | 评分矩阵 + 三选一 + TCO | 查证 / 评估 / 核校 | 只比首年价不算 TCO |
| [study](domains/study.md) 研究 / 调研 | 调研、竞品、市场、尽调、可行性 | 结论 + 证据链 + 反证 | 检索 / 分析 / 反证 / 成文 | 只堆资料不给结论 |
| [make](domains/make.md) 内容 / 创意 | 写稿、方案、PPT、设计、课程、视频 | 可直接用的成品文件 | 取材 / 起草 / 改稿 / 交付 | 跳过取材直接编 |
| [build](domains/build.md) 软件 / 产品 | 做一个、改功能、修 bug、接口、脚本、上线 | 可运行代码 / 页面 / 数据表 | 契约 / 实现 / 测试 | 交框架不交实现 |
| [run](domains/run.md) 运营 / 执行 | 活动、发布、投放、上架、招募、培训 | 执行清单 + 物料 + 时间线 | 查证 / 准备 / 核查 | 不经批准对外发布 |
| [audit](domains/audit.md) 审计 / 核查 | 审计、对账、复核、查错、事实核查、代码审查 | 逐项结论表 + 证据行号 | 抽取 / 核对 / 反证 | 抽样后声称全量 |
| [decide](domains/decide.md) 决策 / 评审 | 选哪个、要不要做、方案评审、投标评审 | 决策备忘 + 两案对撞 | 立场 A / 立场 B / 裁判 | 一个 agent 既提又评 |

Say the family and the reason in one line, then proceed. Two families at once is normal: run the primary split and attach the secondary as one extra agent, never as a second full team.

A goal that fits no family is usually not yet one goal. Go back to the gate instead of forcing a split.

## Four ways to cut

| Cut | When | Example |
|---|---|---|
| **By stage** 阶段切 | 后一步必须等前一步的事实 | 检索 → 分析 → 成文；契约 → 实现 → 测试 |
| **By object** 对象切 | 多个互不相干的同类对象 | 三个模块 / 三个地区 / 三家供应商 / 五个章节 |
| **By function** 职能切 | 同一批材料要不同处理 | 取材 / 起草 / 改稿 / 排版 |
| **By stance** 立场切 | 结论本身有争议，需要有人反对 | 支持案 / 反对案 / 裁判 |

Rules that survive every cut:

- 对象切最易并行，阶段切最不易。阶段切相邻两段共享未定变量，必须串行。
- 立场切必须给两边**相同的输入**，否则是假对抗。
- `checker` 与产出者永不同一人。自己写自己判等于没判。

## Sizing ladder

| Goal size | Agents | Shape |
|---|---|---|
| 一人一轮能做完 | 0，不拆 | 直接干，说明为什么不拆 |
| 两件事互不依赖 | 2 | 各做各的，主控自己收口 |
| 两件事 + 一次核校 | 3 | 产出 A、产出 B、`checker` 兼协调 |
| 有阶段依赖、有外部数字 | 3–4 | 加 `researcher` 或 `coordinator` |
| 多模块交付 + 审计 | 4–5 | 按对象切 + `checker` + `coordinator` |
| 超过 5 | 先砍范围 | 分两轮交，不拆成六个半成品 |

## What never changes across domains

- 闸门九项、九行表、缺行即没跑。
- V0 算，V1 查一次，V2 查证，V3 跳过。
- 简报九字段、共享头只写一次、单份 ≤180 字。
- 交接三行：产出 → 下游必查三项 → 退回对象。
- 合计自己重算，不信上游自报。
- 未核实项隔离并单列，附上悬着的钱/时间/风险。
- 承诺性动作（下单、付款、签约、发布、发送、部署、对外承诺）一律留给用户。
