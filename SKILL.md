# 群流

## Invocation

- Use this skill only when the user says 群流 in the same message as the goal.

- Do not use this skill when the user gives a goal without saying 群流, even when the goal has several parts.

- Treat 群流 plus a goal as the trigger, and treat a goal alone as a normal request.

## When to use this skill

- Use this skill when the user says 群流 and gives one overall goal to split across several agents instead of doing it in a single chat.

- Use it for goals that have more than one clear part, such as research plus shortlist plus draft, or search plus check plus book.

- Do not use it for a single simple question or a task one agent can finish in one pass.

## Take the goal in as given

- Restate the goal in your own words and keep the user wording beside it so nothing drifts.

- Record the goal, the wanted outcome and the deadline exactly as the user gave them before you add anything.

- Do not split the goal, name agents or assign tasks yet at this stage.

## Run the gatekeeper check first

- Check the goal against the checklist in [Gate checklist](references/gate-checklist.md) before you plan any agent.

- Treat a missing item as a blocker when it would change the answer, the cost or who decides, and treat a missing detail as an assumption only when you can state it plainly and the user can overturn it.

- List every gap in one place with the question you need answered and the default you will use if the user says to proceed.

- Stop here when a gap is a blocker, and do not invent an agent to cover a goal you do not understand.

## Ask for the missing pieces once

- Ask the user for the missing pieces in a single short round, grouped by what blocks the plan and what only shapes it.

- Offer a sensible default for each question so the user can accept it with one word instead of writing a long answer.

- Write down each assumption the user accepts and each answer the user gives, and keep that record with the plan.

- Move on only after the user confirms the goal is complete or tells you to proceed with the stated assumptions.

## Split the work into agents

- Split the goal into two to five agents, with one responsibility per agent and no two agents owning the same output.

- Name each agent for its job, such as researcher, checker, drafter, booker or coordinator, and give each one a single sentence that states what it owns.

- Name one agent as coordinator when the work has more than two agents, and give that agent the job of tracking progress, spotting conflicts and asking the user when agents disagree.

- Keep the team small when the goal is small, and add an agent only when it owns a distinct output the other agents do not produce.

## Write one task brief per agent

- Write a separate brief for each agent using the template in [Agent brief template](references/agent-brief-template.md).

- State the input the agent starts from, the steps it should take, the exact output it must return and how you will know it is done.

- State the limits for each agent, such as what it must not book, pay, send or publish without approval, and what it must ask the user about first.

- Give each agent the context it needs in its own brief, and do not rely on another agent memory or another chat to carry that context for it.

## Define the handoffs and the order

- State the order of work in plain steps, and mark each step as parallel or sequential.

- State each handoff as who passes what to whom and what the next agent must check before it starts.

- Name the final decision that stays with the user, such as which option to pick or whether to pay, and keep that decision out of every agent brief.

- Keep the handoff artifact small and named, such as a shortlist of three options with sources or a draft file, so the next agent can verify it without rereading the whole chat.

## Present the plan and run it

- Show the user the full plan before you run it, with the goal, the assumptions, the agents, the briefs in short form and the handoffs.

- Wait for the user to approve the plan or correct it, and change the agents and briefs to match the correction instead of running the old plan.

- Run the plan in the order you defined, and let each agent finish its own output before the next agent builds on it.

- Tell the user when an agent finishes, what it delivered and what happens next, instead of staying silent through a long run.

## Verify each delivery

- Check each agent output against its brief before you pass it on, and check sources, numbers and dates against the original rather than trusting a summary.

- Mark anything you could not verify as unverified in the handoff, and do not present it as confirmed.

- Send a task back to its agent when the output misses the brief, and state what is missing in one sentence.

- Ask the user to decide when two agents disagree and neither source settles it.

## Adapt to the platform you are on

- Use a group chat when the platform supports several agents in one conversation, and put the coordinator and the shared goal in that chat.

- Spawn one subagent per agent when the platform supports subagents, and pass each one only its own brief plus the shared goal and assumptions.

- Run the agents in sequence in one chat when the platform supports only one agent, and label each section with the agent name so the user can follow the handoffs.

- Keep the gate, the briefs and the handoffs the same on every platform, and change only how you launch the agents.

## Available connectors

- Use the connector search on the platform you are running on to find other connectors and related skills, and on Muse that search is `muse.connector_search` and `muse.skill_search`.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Start with one agent on a low risk part of the goal when the user is unsure, and expand to a team only after that first output matches the brief.

- Ask the user to pick the final option from a shortlist instead of letting an agent pick it when the choice costs money or commits the user.

- Reuse a brief that worked before instead of rewriting it, and change only the goal, the inputs and the limits.
