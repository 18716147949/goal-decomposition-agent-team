# 群流 · goal-decomposition-agent-team

把一句目标拆成一组可独立验收的 agent 分工，**默认只输出角色与提示词，不执行**。

触发方式：消息里出现「群流」并带一个目标，或显式挂载本技能。

```
群流：帮我把下季度的竞品分析做完，最终要 20 页材料
```

---

## 它解决什么

多 agent 协作最常见的失败不是 agent 不够强，是**分工本身有问题**：两个人查同一件事、下游没有拒收标准、上游自报的合计没人重算、缺参数时靠编一个像样的数字顶上。

这套流程针对的就是这四件事。

---

## 两种模式

| 模式 | 触发 | 产出 | 不做 |
|---|---|---|---|
| **allocate**（默认） | 只有目标，没有执行动词 | `00_goal.md`、`01_gate.md`、`02_plan.md` + N 份可直接复制的简报 | 不 spawn、不派 subagent、不调执行类工具 |
| **execute** | 明确说「开跑 / 执行 / 你去跑」 | 上述全部 + 各 agent 实际交付 | 未先展示 allocate 产物不许直接跑 |

默认不执行是刻意的：分工方案是给人看的，先看再决定跑不跑。

---

## 流程

```
判族 → 九行闸门 → 分级研究 → 切分 → 简报 → 交接 → 交付 → 十一条验收
```

**判族** —— 先从八族里挑一个：`go` 出行 / `buy` 采购选型 / `study` 研究调研 / `make` 内容创意 / `build` 软件产品 / `run` 运营执行 / `audit` 审计核查 / `decide` 决策评审。族决定什么必须联网核、什么动作禁止、agent 怎么配、验收追加哪一条。判完只读命中的那一个族文件。

**九行闸门** —— 目标 / 范围 / 输入 / 约束 / 时点 / 资源与承诺 / 决策权 / 输出形态 / 风险核验。固定九行表，缺项给两个推荐选项加一个自由填写，单轮最多四项。

**分级研究** —— `V0` 本地能算的不查、`V1` 影响全单的常量查一次、`V2` 会改金额与可行性的必须核实、`V3` 常识不查。检索预算：闸门 0–2 次、每类 ≤3 次、整单 ≤12 次。抓不到就出人工复核单，**不许用区间估值顶替**。

**切分** —— 四种切法：按阶段 / 按对象 / 按职能 / 按立场。一个 agent 要同时满足「有独立交付物 + 有独立验收 + 输入不依赖他人中间过程」，否则合并。铁律：产出者与检查者永不同一人。

**交接** —— 三段式：上游产出文件 → 下游必查三项 → 不通过退回给谁。下游必须用原始数字重算合计，不采信上游自报。

**验收** —— 十一条，每条 PASS/FAIL + 证据文件与行号，任一 FAIL 不许交付。

---

## 安装

```bash
git clone https://github.com/18716147949/goal-decomposition-agent-team.git \
  ~/.workbuddy/skills/goal-decomposition-agent-team
```

目录名必须与 `SKILL.md` frontmatter 的 `name`、`skill.yaml` 的 `name` 三处一致，否则不会被注册。

其他平台：`references/platform-workbuddy.md` 是平台映射层，把「提问工具四问上限」「subagent 派发」「组件卡片降级」这些收在一处，换平台只改这一个文件。

---

## 目录

```
SKILL.md                        流程与判据，111 行
skill.yaml                      元数据
INSTALL.md                      设计取舍、变更记录、回滚
scripts/sync.py                 与上游只读比对（本仓库即上游，主要用于比对历史版本）
references/
├── domains.md                  判族索引：八族触发词、四种切法、拆分梯
├── domains/                    八族各一文件，判完只读一个
│   ├── go.md  buy.md  study.md  make.md
│   └── build.md  run.md  audit.md  decide.md
├── gate-checklist.md           九行表模板、提问分批、目标变更映射
├── research.md                 V0–V3、检索预算、失败协议、复核单格式
├── agent-brief-template.md     简报九字段、共享头、交接三行、命名词表
├── verification.md             十一条验收表、按族追加项
├── artifacts.md                四个产物文件模板
├── platform-workbuddy.md       平台能力映射
├── profile.md                  长期偏好，跨单复用
├── example-trip.md             go 族案例（含机票全空的真实翻车）
├── example-build.md            build 族案例（含三处翻车）
└── example.md                  run 族样例
evals/
├── cases.md                    八族各一例，每例埋该族的 kill switch
├── rubric.md                   八条判据，六条硬门
├── check.py                    机器可判部分，退出码 0/1
├── baseline.md                 基线、已修缺陷、未覆盖项
└── out/*.md                    八份 allocate 产出，可复跑比对
```

---

## 自测

```bash
python evals/check.py evals/out
```

当前基线 **8/8 通过**，每例 22 项机器检查。技能改动后通过数下降即为退化，先修技能再看。

机器只能判形式（闸门九行、状态合法、检索账、简报字数、交接三行、验收条数）。判族是否正确、切法是否合规、内容是否站得住，仍需人工按 `rubric.md` 的 F1 与 F7 过一遍。

---

## token 成本

| 阶段 | 约 |
|---|---|
| 触发（只读 SKILL.md） | 2.2k |
| 判族（+索引+单族） | 4.3k |
| 全链（+闸门+研究+简报） | 6.5k |
| 加验收 | 7.0k |

八族拆成独立文件就是为这个：判完只读一个，比整读省约 1.8k。

---

## 版本

当前 **2.1.1**。变更记录见 `INSTALL.md`，回归基线见 `evals/baseline.md`。

MIT。
