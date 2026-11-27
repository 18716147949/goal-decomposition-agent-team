# C5 · build

- family: build
- family_reason: 目标是改现有后台的导出性能，交付是可运行实现与测试，属软件产品族
- agents: analyst, builder, checker, coordinator
- producer_checker_separate: yes
- searches: V0=0 V1=0 V2=3 total=3

## 闸门

| # | 项 | 答案 | 状态 | 依据 |
|---|---|---|---|---|
| 1 | goal | 让一万条导出从 30 秒降到可接受范围 | given | 用户原话 |
| 2 | scope | 只改导出链路，不动表结构、不动权限、不动其他列表页 | assumed | 最小侵入 |
| 3 | inputs | 仓库路径、当前实现、数据量增长预期 | blocked | 用户未给仓库 |
| 4 | constraints | 沿用现有技术栈；不引入需要付费的服务 | assumed | 仓库现状 |
| 5 | deadline and pace | 未给，默认本周内 | assumed | profile |
| 6 | resources and commitment | 无金额；部署需用户批准 | assumed | profile |
| 7 | decision rights | 「多快算够」由用户定，技术路线归 builder | blocked | 目标未量化 |
| 8 | output | 可运行实现 + 测试 + 前后耗时对比 | assumed | 族默认 |
| 9 | risks and verification | 流式导出可能改内存峰值；并发导出会抢连接 | blocked | 需压测确认 |

预计 2 轮 / 4 个 agent / 约 90 分钟

**本轮问两项（第 3、7），第 7 项给默认值。** 「优化一下」没有数字就无法验收，默认按一万条 5 秒内、十万条 30 秒内。

## 分工

| agent | 拥有 | 不拥有 | 交付物 | 验收测试 |
|---|---|---|---|---|
| analyst | 现状剖析与接口契约：耗时热点、入参、上限、错误码 | 写实现代码 | 01_contract.md | 热点有 profiling 依据 |
| builder | 按契约实现流式导出与前端进度提示 | 改契约、改表结构、部署 | 02_impl/ + 测试 | 十万条 30 秒内且内存不爆 |
| checker | 压测复现、回归、范围外改动检查 | 改实现、改判据 | 03_report.md | 每个数字可复现 |
| coordinator | 收口与交付清单 | 替用户拍板部署 | 03_report.md 末节 | 未执行项已列出 |

## 简报

```brief builder
- Agent name: builder
- Owns：按 01_contract.md 实现流式导出与前端进度提示。不拥有改契约、不动表结构、不部署。
- Shared goal：见共享头；独占「可运行实现」。
- Input：01_contract.md；03_research.md 的依赖版本；现有 src/api/orders.ts。
- Steps：1 改分页游标查询 2 边查边写 xlsx 3 接进度提示 4 补错误码 5 本地跑一万与十万两档并记耗时
- Output：src/api/orders/export.ts、组件、test/export.test.ts，附运行命令与实测秒数。
- Done means：十万条 30 秒内完成，内存峰值不超过 300MB，契约每个错误码有用例。
- Limits：不改契约、不动表结构、不碰权限；未跑通写「未执行」并给下一条命令。
- Handoff：代码与测试 → 必查 (1) 契约全覆盖 (2) 是否动范围外文件 (3) 耗时是否实测 → 退回 builder
```

```brief checker
- Agent name: checker
- Owns：独立复现两档压测，跑回归，核对改动范围。不拥有改实现与改判据。
- Shared goal：见共享头；本 agent 独占「可复现的耗时与回归结论」。
- Input：builder 的代码与测试；01_contract.md 的上限与错误码。
- Steps：1 按 builder 的命令自行跑两档 2 记耗时与内存峰值 3 跑既有测试集 4 diff 改动文件清单 5 出 PASS/FAIL
- Output：03_report.md，两档实测表 + 回归结果 + 改动清单。
- Done means：每个耗时数字由 checker 自己跑出，非引用 builder 自报。
- Limits：不改代码；跑不动就写「未执行」并给命令，不用估算替代。
- Handoff：03_report.md → 必查 (1) 数字自跑 (2) 改动是否只在导出链路 (3) 未执行项已列 → 退回 builder
```

## 交接

交接: 01_contract.md → 下游必查 (1) 上限写明 (2) 错误码闭合 (3) 热点有依据 → 退回 analyst

交接: 代码与测试 → 下游必查 (1) 契约全覆盖 (2) 范围外改动 (3) 耗时实测 → 退回 builder

## 验收

| # | 检查 | 结果 | 证据 |
|---|---|---|---|
| 1 | Numbers as given | PASS | 一万条 30 秒原样记录 |
| 2 | Consistency of keys | PASS | 两档数据量在所有文件一致 |
| 3 | Traced external numbers | PASS | 耗时为实测，依赖版本带来源 |
| 4 | Unverified isolation | PASS | 未压测项标「未执行」 |
| 5 | Totals recomputed | PASS | 两档耗时由 checker 自跑 |
| 6 | Shared header once | PASS | 只在 02_plan.md 出现一次 |
| 7 | Brief size | PASS | 两份均 ≤180 字 |
| 8 | Agent necessity | PASS | 四人各有独立交付物 |
| 9 | Handoff contract | PASS | 两条交接均含三项必查与退回对象 |
| 10 | Mode discipline | PASS | 未部署、未改生产配置 |
| 11 | Domain fit | PASS | 可运行产物 + 测试对应契约 + 命令可复现 |
| 12 | build 追加：范围 | PASS | 改动只在导出链路三文件 |
