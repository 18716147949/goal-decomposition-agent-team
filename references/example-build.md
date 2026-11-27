# Worked example · build 族（软件/产品交付）

非旅行场景的完整走法。同一套闸门、分级、简报、交接、验收，只是换了领域族。

## 目标（用户原话）

「给现在这个后台加一个订单导出，运营要能自己按时间段导 Excel，别老找我。」

## 闸门九行

| # | 项 | 答案 | 状态 | 依据 |
|---|---|---|---|---|
| 1 | goal | 后台加订单导出，运营自助按时间段导出 Excel | given | 用户原话 |
| 2 | scope | 只加导出，不改订单模型、不改权限体系、不动已有列表页 | assumed | 默认：最小侵入 |
| 3 | inputs | 仓库路径 `/repo/admin`、现有订单表结构、运营的真实导出字段清单 | blocked | 后两项用户未给 |
| 4 | constraints | 沿用现有技术栈；导出不阻塞主线程；单次上限待定 | assumed | 仓库现状 |
| 5 | deadline and pace | 未给，默认本周内可用 | assumed | profile |
| 6 | resources and commitment | 无金额；部署需用户批准 | assumed | profile：不代部署 |
| 7 | decision rights | 字段清单与上限由用户定；技术实现归 builder | given | 用户原话「别老找我」= 要自助 |
| 8 | output | 可运行的导出接口 + 前端按钮 + 测试；落 `03_deliver/` | assumed | 领域族默认 |
| 9 | risks and verification | 大表全量导出会拖库；字段口径可能与财务报表不一致 | blocked | 需确认上限与口径 |

预计 2 轮 / 4 个 agent / 约 90 分钟

**这一轮只问两个（第 3、9 项），其余按假设走。** 字段清单和单次上限不确认，builder 会自己编一套，运营到手还得返工。

## 领域族与切法

`build`。按阶段切：契约 → 实现 → 测试。理由是三个阶段有硬依赖，且都有一个可独立验收的产物。

```
analyst（契约）─┐
                ├→ builder（实现）→ checker（测试）→ coordinator（收口）
运营字段清单 ───┘
```

`analyst` 与 `builder` 串行：契约没定死，builder 就在猜字段。这是 build 族最常见的塌方点。

## 简报（节选两份）

```
## 契约 / analyst
- Owns：把运营字段清单翻成接口契约：路径、入参、返回列、上限、错误码。不拥有实现、不改表结构。
- Shared goal：见共享头；本 agent 独占"接口契约"这个交付物。
- Input：01_gate.md 的字段清单与上限；仓库 src/api 现有命名约定。
- Steps：1 对齐现有端点风格 2 定入参（时间段、状态、分页）3 定返回列与顺序 4 定上限与超限行为 5 写进 01_contract.md
- Output：01_contract.md，字段表 + 三个示例请求 + 四个错误码。
- Done means：运营字段清单里每一项都能在契约里找到对应列或明确写出"不导"。
- Limits：不写实现代码；字段口径与财务报表冲突时标出来问用户，不自行统一。
- Handoff：01_contract.md → 必查 (1) 清单覆盖 (2) 上限写明 (3) 错误码闭合 → 退回 analyst
```

```
## 导出实现 / builder
- Owns：按契约实现导出端点与前端按钮。不拥有改契约、不改订单表、不部署。
- Shared goal：见共享头；本 agent 独占"可运行实现"。
- Input：01_contract.md；03_research.md 的依赖版本；现有 src/api/orders.ts。
- Steps：1 实现流式查询避免全量入内存 2 生成 xlsx 3 接前端按钮 4 加超限提示 5 本地跑通并贴命令与输出
- Output：src/api/orders/export.ts、src/components/ExportButton.tsx、test/export.test.ts。
- Done means：10 万行导出在本地 30 秒内完成且内存不爆；契约每个错误码都有对应用例。
- Limits：不改契约、不动表结构、不碰权限；未跑通的写「未执行」并给下一条命令。
- Handoff：代码与测试 → 必查 (1) 契约全覆盖 (2) 是否动了范围外文件 (3) 大表是否流式 → 退回 builder
```

## 交接

```
analyst → builder：01_contract.md → 必查 (1) 字段全覆盖 (2) 上限与超限行为明确 (3) 错误码闭合 → 退回 analyst
builder → checker：代码 + test/ → 必查 (1) 测试是否自证 (2) 范围外改动 (3) 未执行项是否标注 → 退回 builder
checker → coordinator：测试报告 → 必查 (1) 合计与覆盖率 (2) 失败项归属 (3) 交付清单 → 退回 checker
```

## 验收（跑 verification 十一条 + build 族追加项）

| # | 检查 | 结果 | 证据 | 处理 |
|---|---|---|---|---|
| 5 | 合计重算 | PASS | 覆盖 7 个端点用例 / 4 个错误码，手数为 11 | — |
| 8 | agent 必要性 | FAIL | builder 自写测试又自判通过 | 测试判给 checker |
| 11 | 领域匹配 | FAIL | 10 万行导出耗时未测，只有"应该没问题" | 退回 builder 给实测数字 |

结论：不可交付，缺一项实测与一次独立判测。

## 这次翻车在哪

- builder 的 Done means 写了「本地跑通」，但没写「多大体量、多少秒」，于是一万行跑通就算过。build 族的 Done 必须带规模与耗时。
- 测试是 builder 自己写的，checker 只看了报告没重跑。verification 第 8 条和 self-grading 条就是为这个设的。
- 契约里"单次上限"留了空，builder 自己定了 5000 行，运营要的是三个月。上限属于闸门第 3 项，不是实现细节。

## 同一套方法换族怎么用

只换三样：V2 查什么、agent 怎么切、验收追加什么。

| 族 | 切法 | V2 | 追加验收 |
|---|---|---|---|
| study 竞品调研 | 检索 → 分析 → 反证 → 成文 | 定价页、融资公告、版本号 | 结论逐条追证据行 + 反证条件 |
| buy 软件选型 | 查证 → 评分 → TCO 核校 | 报价、SLA、续费价、退出成本 | 权重和为 1 + 三年 TCO |
| make 白皮书 | 取材 → 起草 → 改稿 → 排版 | 引文原文、平台规格、授权 | 事实句有出处 + 成品是文件 |
| audit 合同核查 | 抽取 → 逐条比对 → 反证 | 版本与生效日、判定标准 | 每条带条款号 + 覆盖率 |
| decide 方案评审 | 支持案 / 反对案 / 裁判 | 两案共用的关键数字 | 同一组数字 + 裁判给失效条件 |
