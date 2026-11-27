# 安装记录 · goal-decomposition-agent-team（群流）v2.1.1

v2.0.0 起，本地这份**是 fork，不是「上游 + 补丁」**。同步脚本已降级为只读比对，不再写盘。

v2.1.0 的变化是**去旅行化**：把正文里所有把技能钉死在出行场景的措辞（机票、酒店、晚数、订房）换成领域无关表述，并新增领域族判定层。

## 来源

| 项 | 值 |
|---|---|
| 上游仓库 | https://github.com/18716147949/goal-decomposition-agent-team |
| 最后一次对齐的上游 commit | `a15421d`（2026-11-27 20:39 +08） |
| 安装位置 | `~/.workbuddy/skills/goal-decomposition-agent-team`（用户级） |
| 本地版本 | 2.0.0（2026-11-27 21:48） |
| 上游 SKILL.md | 201 行 |
| 本地 SKILL.md | 约 100 行（重写，非改写） |

## 为什么改成 fork

v1 的做法是「拉上游 + 打 7 个补丁」，因为差异只有 frontmatter、Muse 调用、死链这几处。v2 改的是结构：加了模式判定（allocate / execute）、研究分级（V0–V3）、检索预算、简报瘦身、四个产物文件、验收表。这些改动渗透在每一节里，补丁式同步已经不可维护，而且旧脚本会直接把重写后的 SKILL.md 覆盖掉。

## 同步方式（只读）

```bash
cd ~/.workbuddy/skills/goal-decomposition-agent-team
python scripts/sync.py            # 拉上游到临时目录，打印每个文件的行数差
python scripts/sync.py --show     # additionally 打印上游 SKILL.md 的标题
```

脚本不写任何文件。看到上游有新东西，人工判断要不要移植，移植后重跑验证。

## 本地相对上游的结构变化

| # | 变化 | 理由 |
|---|---|---|
| 1 | 新增 `Mode` 节：allocate 默认 / execute 显式 | 用户要的是角色分配与提示词，不是直接派 agent 干活 |
| 2 | 研究分级 V0–V3 + 检索预算（每类 ≤3 次、全单 ≤12 次） | 日期、星期、换算、合计都是算术，不该花检索；旧版要求「每个数字两个来源」等于把检索量翻倍 |
| 3 | 新增 `03_research.md` 落盘复用 | 同一事实只查一次，所有 agent 读文件，不重查 |
| 3b | 新增 `references/domains.md` 八族判定层（go / buy / study / make / build / run / audit / decide） | v2.0 的闸门第 6 项叫 budget and payment、研究例子全是机票汇率、Never 只写 book/pay，技能事实上只适配出行。八族各自定义 V2 清单、禁做动作、常用切法、追加验收、典型塌方点 |
| 3c | 拆分节加四种切法（阶段/对象/职能/立场）+ 5 人上限拆分梯 | 旧版只给「2–5 个」这个数字，不说按什么切；换到软件、审计、评审场景时无从下手 |
| 3d | 闸门第 6 项 `budget and payment` → `resources and commitment` | 预算只是资源的一种；人力、算力、额度、credits 同样是约束，承诺性动作也不止下单付款 |
| 3e | 命名词表从 5 个扩到 9 个（加 extractor / analyst / builder / critic / operator 的定位，booker 降为 operator 别名） | 原词表只有 researcher/checker/drafter/booker/coordinator，做软件、做审计、做对抗评审时无词可用，只能自造 |
| 3f | 验收十条 → 十一条 + 「按族追加」表 | 新增第 11 条「领域匹配」：交付物形态必须符合该族要求（build 要可运行产物、audit 要逐项带行号、study 要结论追得到证据） |
| 3g | 新增 `references/example-build.md` | 原有两个例子一个是行程、一个是纽约发布会（run 族），缺 build / study / buy / audit / decide 的完整走法 |
| 4 | 研究失败协议 + 人工复核单 | 旧版没写抓不到怎么办，实测 7 个机票平台全拦后交付整列空着 |
| 5 | 简报瘦身：共享头只写一次，单份 ≤180 字 | 三份简报各带一遍目标/预算/汇率，纯浪费 |
| 6 | 交接契约三段式（产出 → 必查 3 项 → 退回对象） | 下游需要拒收标准 |
| 7 | 验收十条固化为 `references/verification.md` | 旧版验收是散文，无法证伪 |
| 8 | 闸门输出固定九行表 | 旧版只写 Blocker 判据，不给输出形态，每次松紧不一 |
| 9 | 目标变更映射表（改预算只重跑第 6/8/9 项） | 旧版一句 re-run the gate，用户改一个数要重答九项 |
| 10 | 平台映射移出正文 → `references/platform-workbuddy.md` | 正文瘦身，换平台只改一个文件 |
| 11 | `references/profile.md` 长期偏好 | 同类问题不重复问 |
| 12 | `references/example-trip.md` 行程类案例（含翻车） | 原 example.md 只有纽约发布会，与最高频场景隔得远 |
| 13 | frontmatter description 压到两句 | description 是路由依据，太长会稀释匹配 |

## 文件清单

```
SKILL.md                      ~110 行：模式、闸门、领域族判定、研究分级、拆分、简报、交接、交付、验收、Never
skill.yaml                    含 version 2.1.0
INSTALL.md                    本文件
scripts/sync.py               只读比对
references/
├── domains.md                判族表 + 四种切法 + 拆分梯 + 跨族不变项（必读，~1.5k tokens）
├── domains/                  八族各一文件，按需只读命中的那一个（~600 tokens/族）
│   ├── go.md  buy.md  study.md  make.md
│   └── build.md  run.md  audit.md  decide.md
├── gate-checklist.md         九行表模板 + 提问分批 + 按族选项形状 + 变更映射表
├── research.md               V0–V3 + 预算 + 失败协议 + 复核单格式（跨族例子）
├── agent-brief-template.md   九字段瘦身版 + 共享头 + 交接三行 + 九个固定名 + 两份范例简报
├── verification.md           十一条验收表 + 按族追加项 + 重算规则 + 禁止自评自判
├── artifacts.md              四个产物文件模板 + 03_deliver/ 约定
├── platform-workbuddy.md     提问工具 4 问上限、subagent 派发、单 agent 降级
├── profile.md                长期偏好（一次性写入，跨单复用）
├── example-trip.md           go 族案例（allocate 模式、机票全空的处理）
├── example-build.md          build 族完整案例 + 其余五族切换骨架
└── example.md                run 族样例（上游原文，保留）

evals/                        回归基线，改完技能必跑
├── cases.md                  八族各一例，每例埋一个该族 kill switch 当坑
├── rubric.md                 八条合格判据（六条硬门）+ F7 按族最低形态
├── check.py                  机器可判部分：闸门行数/状态、词表、检索账、简报字数、交接三行
├── baseline.md               2.1.0 基线：8/8，附三个真实缺陷与未覆盖项
└── out/<family>.md           八例的实际 allocate 产出（可复跑比对）
```

## 回滚

```bash
ls ~/.workbuddy/.skill-backups/
rm -rf ~/.workbuddy/skills/goal-decomposition-agent-team
cp -r ~/.workbuddy/.skill-backups/goal-decomposition-agent-team-20261127-214818-pre-v2 \
      ~/.workbuddy/skills/goal-decomposition-agent-team
```

该快照是 v1.0 完整内容（8 个文件），含旧版 sync.py 与七补丁清单。

## 验证

1. `name` 三处一致：目录名 / frontmatter / skill.yaml，全为 `goal-decomposition-agent-team`。
2. 每个 references 链接在 SKILL.md 里都有对应文件，无死链。
3. 重放一单：确认停在 allocate、产出四个产物、简报 ≤180 字、`03_research.md` 无重复查询。
4. **跨族重放**：用一单非旅行的目标（例如「给后台加订单导出」）跑一遍，确认能判出 `build` 族、按阶段切出四个 agent、验收表带上 build 追加项。判不出族或切法仍在用「机票住宿」措辞，视为未完成泛化。
5. 跑 `python scripts/sync.py` 确认只读不写。
6. `python evals/check.py evals/out` 必须 8/8 PASS；低于 8 即为退化，先修再改别的。
