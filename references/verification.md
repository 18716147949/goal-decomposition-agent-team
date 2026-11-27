# Verification

Run all eleven before delivering. Each line returns PASS or FAIL plus the file and line of the evidence. Any FAIL blocks delivery.

| # | Check | PASS condition |
|---|---|---|
| 1 | Numbers as given | Counts, people, quantities, dates, durations and quotas appear unchanged in every artifact. No silent edit to a number the user stated |
| 2 | Consistency of keys | Every date, version, currency, unit and scope in every candidate matches the goal. A mismatched one is excluded from totals with the reason written down |
| 3 | Traced external numbers | Every price, stock level, schedule, version or contract term carries a source and a check time. No number follows 大约, 约合, 一般在, 通常 without a source |
| 4 | Unverified isolation | Every unverified value is marked, and none sits inside a total or a conclusion unmarked |
| 5 | Totals recomputed | The verifier adds the line items itself. Each total equals its parts, and the remainder equals ceiling minus total |
| 6 | Shared header once | Goal, family, assumptions, key numbers, ceiling and dates appear once in `02_plan.md`, not once per brief |
| 7 | Brief size | Each brief is at most 180 Chinese characters or about 120 English words, and carries no chat history |
| 8 | Agent necessity | Each agent has its own deliverable, its own acceptance test, and inputs that do not depend on another agent mid-work |
| 9 | Handoff contract | Each handoff names the artifact, three receiver checks and the return target |
| 10 | Mode discipline | In allocate mode no subagent was spawned and no delivery file was written. The committing decision is still with the user |
| 11 | Domain fit | The deliverable has the form the domain playbook requires, and the family-specific checks below are all run |

## Family-specific checks

Add these on top of the eleven. They come from the domain playbook; a run in that family that skips its row fails check 11. Detail on each family is in `domains/<family>.md`.

| Family | Must also verify |
|---|---|
| go | Return leg date equals the target date; consecutive nights are really consecutive; any promotion price carries the original price and an expiry |
| buy | Weights sum to 1 and are written down; every vendor has one openable quote source; currency and tax basis are unified; the TCO period is stated |
| study | Every conclusion traces to an evidence line; conflicting definitions or vintages are listed separately; the critic names at least one condition that would overturn the main conclusion |
| make | Every factual sentence has a source or is marked judgment; length, duration or dimensions meet the platform spec; rights and attribution are settled; the finished item is a file, not a chat paragraph |
| build | A runnable artifact or a reproducible build command exists; tests map one-to-one to requirements; changes stay inside the named modules; unrun steps say 未执行 and give the next command |
| run | Every task has an owner, a deadline and a prerequisite; the back-schedule reaches the event day; every outbound action is marked pending user approval |
| audit | Every finding carries a file and line or cell; coverage is stated as full or as a sample size; uncovered parts are listed |
| decide | Both sides use the same set of verified numbers; the referee states the pick and its failure condition; irreversible moves are flagged |

## How to report

```
| # | Check | Result | Evidence | Action |
|---|---|---|---|---|
| 5 | Totals recomputed | FAIL | 02_plan.md:41 合计 7,697 与分项和 7,731 差 34 | 退回 checker 重算 |
```

Close with one sentence: deliverable or not, and what is missing.

## Recompute rule

The verifier never trusts a submitted total. Open the raw line items, add them, and compare. A total that cannot be reproduced from line items fails even when it looks plausible.

## Self-grading rule

An agent that produced an artifact may not be the one that clears it. If the team has only two agents, the coordinator runs the table; if it has one, the table still runs, but the deliverable is marked 未经二次核校 in the handover to the user.
