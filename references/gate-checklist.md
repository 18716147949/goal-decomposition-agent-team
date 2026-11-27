# Gate checklist

Run this before naming any agent. A goal passes only when every blocker is answered or accepted as an assumption.

## Output format

Return exactly nine rows. A missing row means the gate was not run.

```
| # | Item | Answer | State | Basis |
|---|------|--------|-------|-------|
| 1 | goal | ... | given | user wording |
| 2 | scope | ... | assumed | default: plan only, no commitment |
```

State is one of `given`, `assumed`, `blocked`. Basis is the user wording, the default you applied, or the file and line you read it from.

Close with one cost line: `预计 N 轮 / M 个 agent / 约 K 分钟`.

## The nine checks

1. **Goal**: what the user is achieving in one sentence, and what counts as done. Blocker when two agents could aim at different things.
2. **Scope**: what is in and out, and what no agent may touch, spend, contact, publish or deploy. Blocker when an agent could expand the work unnoticed.
3. **Inputs**: which facts, files, links, accounts, repos, drafts or preferences the work starts from, and who provides each. Blocker when an agent must guess a key fact.
4. **Constraints**: limits such as language, region, date range, format, license, tech stack, quality bar or tools to avoid. Blocker when a limit changes which options are valid.
5. **Deadline and pace**: hard date or preference, pace, and whether the user waits in chat or the work can run later. Blocker when timing changes a price, a slot, a delivery date or a decision window.
6. **Resources and commitment**: the ceiling on any resource being spent — money, headcount, compute, quota, credits, storage — plus who pays, and which actions need approval. Blocker when a resource is constrained and its ceiling is unstated, or when a committing action is unnamed. Default to no spending and no external commitment.
7. **Decision rights**: which decisions stay with the user, and who settles a disagreement between agents. Blocker when the committing choice is unnamed.
8. **Output**: what each agent returns, in what format, where it lands, how long it is, and what it must include. Blocker when the user cannot tell a good output from a bad output.
9. **Risks and verification**: what could go wrong, and how each output is checked before use. Blocker when a high-risk step has no check.

## Ask in batches

- One round only. Each item gets option A, the safer or cheaper choice, option B, the richer or faster choice, and the platform free-text field.
- On WorkBuddy use the question tool: two options per question, no third option, at most four questions per call. Carry the rest into the next call with identical wording. A carried-over item is not a second ask.
- On another platform, list A, B and C in text, with C written as type your own answer.
- Never ask an item with a bare open question, never offer more than two recommended options, never offer anything is fine.

## Option shapes

Adapt the values, keep the shape. Pick the row set that matches the domain family from [domain playbooks](domains.md).

**Any family**

- Resource ceiling: A a number with the tradeoff it forces, B a larger number with what it buys, C type your own.
- Commitment rule: A plan only, B prepare ready-to-submit, C type your own.
- Output form: A one-page decision table, B full working file, C type your own.
- Depth: A essentials only, B cover the edges too, C type your own.

**go · 出行**

- Destination: A one base slow, B two bases classic, C type your own.
- Route: A nearest hub direct, B cheapest with one transfer, C type your own.
- Accommodation: A value tier with a nightly number, B comfort tier with a nightly number, C type your own.

**buy · 采购**

- Shortlist rule: A three cheapest that meet the must-haves, B three best-scoring regardless of price, C type your own.
- Cost basis: A first-year cost, B three-year total cost of ownership, C type your own.
- Contract stance: A standard terms only, B accept custom terms and flag risk, C type your own.

**study · 研究**

- Depth: A decision-ready summary with sources, B full evidence file with counter-arguments, C type your own.
- Source scope: A public sources only, B include paid reports the user supplies, C type your own.
- Conclusion stance: A recommend one option, B lay out options without a pick, C type your own.

**make · 内容**

- Length: A short piece with a word count, B long-form with a word count, C type your own.
- Voice: A match the reference the user gave, B neutral professional, C type your own.
- Review rounds: A one revision pass, B two with a critic each time, C type your own.

**build · 软件**

- Scope: A minimum working version, B full feature set with tests, C type your own.
- Stack: A match the existing project, B the user's preferred stack, C type your own.
- Delivery gate: A local run only, B include tests and build script, C type your own.

**run · 执行**

- Timing: A the nearest feasible date, B a later date with more lead time, C type your own.
- Approval: A every external action waits for the user, B batch approval on a list, C type your own.

**audit · 核查**

- Coverage: A full pass, B sample with the rule stated, C type your own.
- Threshold: A flag everything, B flag only items above a stated impact, C type your own.

**decide · 决策**

- Frame: A two options head to head, B three options ranked, C type your own.
- Reversibility: A prefer the reversible path, B accept a one-way door, C type your own.

## After the answers

- Write accepted answers into `01_gate.md` as assumptions, next to the goal.
- Move on only when the user confirms, or says to proceed with the stated assumptions.
- When the user changes the goal mid-way, do not rerun all nine. Use the change map below, keep the confirmed rows, and store the diff in `01_gate.md` as v1 to v2.

## Change map

| The user changes | Rerun these rows |
|---|---|
| Date, deadline or pace | 5, 8, 9 |
| Resource ceiling or who pays | 6, 8, 9 |
| Quantity, people, scope of objects | 1, 3, 6, 8 |
| Subject, target or region | 2, 3, 5, 6, 8 |
| Scope, such as add a deliverable | 2, 6, 7, 9 |
| Commitment rule, such as may it publish | 6, 7, 9 |
| Domain family, such as plan becomes build | 2, 3, 5, 6, 7, 8, 9 |
| Anything unclear | all nine |
