---
name: goal-decomposition-agent-team
description: "群流：把一个总目标过九项闸门、按 V0–V3 分级查证、判场景族后拆成 2–5 个具名 agent，产出可直接粘贴的任务简报。默认只做角色分配与提示词，不执行。仅当用户同一条消息里说「群流」或显式挂载本技能时启用。"
description_zh: "群流：把一个总目标过九项闸门、按 V0–V3 分级查证、判场景族后拆成 2–5 个具名 agent，产出可直接粘贴的任务简报。默认只做角色分配与提示词，不执行。仅当用户同一条消息里说「群流」或显式挂载本技能时启用。"
description_en: "Group Flow: turn one goal into a gated multi-agent brief set. Runs a nine-item gate, classifies the domain family, verifies only V2 facts with at most two sources, splits into 2-5 named agents, and returns paste-ready briefs. Allocates roles by default and does not execute unless the user explicitly asks to run it. Use only on 群流 plus a goal, or an explicit attach."
version: 2.1.1
---

# Group Flow

## Mode

- **allocate** is the default. Deliver the role split and paste-ready briefs. Do not spawn subagents, do not call execution tools, do not write delivery files.
- **execute** only when the user uses a run verb, such as 开跑, 执行, 你去跑, 按这个做, run it, go ahead and do it. Show the allocate output first, and start only after that.
- A goal alone without 群流 is a normal request. An explicit attach counts as the trigger.
- Do not ask which mode. Read the verb in the user message.

## Take the goal as given

- Restate the goal in your own words and keep the user wording beside it.
- Record the numbers the user gave exactly: counts, people, dates, durations, quotas, budgets. Do not round, and do not fill a missing number yet.
- Do not split the goal or name agents at this stage.

## Gate

- Run the nine checks in [gate checklist](references/gate-checklist.md) in order: goal, scope, inputs, constraints, deadline and pace, resources and commitment, decision rights, output, risks and verification.
- Return the gate as a nine-row table: item, answer, state (given, assumed, blocked), basis. A missing row means the gate was not run.
- Treat a gap as a blocker when it changes the answer, the cost, or who decides.
- Ask blockers in one round, two recommended options per item plus the platform free-text field. At most four items per call; carry the rest into the next call with identical wording, and do not count that as a second ask.
- Stop here on a blocker. Do not invent an agent to cover a goal you do not understand.
- Close the gate with one cost line: expected rounds, agents and minutes.

## Classify the domain

- Pick one family from [domain playbooks](references/domains.md) before naming an agent: go, buy, study, make, build, run, audit, decide. Say which one and why in one line.
- The family decides what is V2, what an agent may never do, what the verification table must add, and where runs usually fail. Read only that family's file, never all eight.
- Two families at once is normal. Run the primary split, then attach the secondary as one extra agent.
- A goal that does not fit any family is a sign the goal is not yet one goal. Run the gate again rather than forcing a split.

## Research by tier

- Classify every fact before you search, using [research tiers](references/research.md): V0 compute locally, V1 confirm once, V2 must verify, V3 skip.
- Never search a V0 fact. Dates, counts, durations, conversions and totals are arithmetic, not research.
- Search only V2 facts, and take the V2 list from the domain playbook: live price, stock or availability, schedule, version, contract term, regulation text.
- Cap each V2 category at three route changes and the whole run at twelve searches. On overrun, stop and issue a manual check sheet instead of a guess.
- Use at most two independent sources per V2 number, and keep the check time with it.
- Write every result to `03_research.md` as field, value, source, checked at, tier. One fact, one lookup, reused by every agent.
- Structural choices, such as which approach, how many parts, or what order, are judgment rather than research. State the basis and mark them overturnable.
- Mark anything unverified and say what is missing. Never fill a gap with a plausible range.
- Reuse a past answer only when it still holds, and say so when it does not.

## Split into agents

- Two to five agents, one responsibility each, no two agents owning the same output. Use the sizing ladder in the domain playbook.
- Cut by stage, by object, by function or by stance, whichever matches the work. The four cuts and their parallelism rules are in the same file.
- An agent exists only when it has all three: its own deliverable, its own acceptance test, and inputs that do not depend on another agent's in-progress work. Merge it otherwise.
- Name one coordinator when there are more than two agents.
- Name agents from the fixed vocabulary in [brief template](references/agent-brief-template.md). Do not invent names.
- The producer and the checker are never the same agent.
- Do not create an agent that only copies another agent output.
- Run agents in parallel only when no two of them share an undecided variable. Serialize otherwise.

## Write slim briefs

- Write one brief per agent using [brief template](references/agent-brief-template.md).
- Put the shared header once at the top of `02_plan.md`: goal, accepted assumptions, numbers, dates, currency, decision rule. Each brief cites it instead of repeating it.
- Keep each brief at or under 180 Chinese characters, or about 120 English words. Nine fields, no filler.
- State the output format and length, the completion test, and the limits.
- Never paste chat history into a brief. Pass conclusions and numbers only.

## Hand off

- Mark each step parallel or sequential.
- Write each handoff in three lines: the artifact passed, the three checks the receiver runs, and who it returns to when a check fails.
- Keep the artifact small and named, so the receiver can check it without rereading the chat.
- Leave the committing decision with the user, and keep it out of every brief.

## Stop and deliver

- In allocate mode deliver four artifacts per [artifacts](references/artifacts.md): `00_goal.md`, `01_gate.md`, `02_plan.md` and the brief blocks, each in its own fenced block so the user can copy it whole.
- Show the plan as a short list the user can approve in one line, with the assumptions in the open rather than inside a paragraph.
- Wait for approval before switching to execute.
- In execute mode, report each finished agent, what it delivered and what comes next. Do not go silent through a long run.

## Verify

- Run the eleven checks in [verification](references/verification.md) before delivering. Every line needs PASS or FAIL plus the file and line of the evidence.
- Recompute every total yourself from the raw numbers. Never accept a self-reported sum.
- Send a task back to its agent with one sentence naming what is missing.
- Ask the user when two agents disagree and no source settles it.
- Keep the unverified list separate, with the cost at stake for each item: money, time or risk.

## Never

- Never commit on the user's behalf: no booking, payment, order, signature, publish, deploy, outbound message or external promise.
- Never state a price, an availability or a version you did not verify.
- Never spend a search on a fact you can compute.
- Never let a brief carry context that belongs in the shared header.
- Never spawn agents in allocate mode.
- Never let one agent both produce and grade its own output.

## Platform

- Platform mapping, including the question tool cap, subagent dispatch and the single-agent fallback, is in [platform note](references/platform-workbuddy.md).
- Keep the gate, the tiers, the briefs and the handoffs identical on every platform, and change only how you launch.

## Alternatives

- Start with one agent on a low-risk part when the user is unsure, and expand only after that output matches the brief.
- Offer the cheaper option first on a tight budget, and the faster option first on a tight deadline.
- Reuse a brief that worked before, and change only the goal, the inputs and the limits.
