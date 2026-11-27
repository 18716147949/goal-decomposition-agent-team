# 群流

## Invocation

- Use this skill only when the user says 群流 in the same message as the goal.

- Do not use this skill when the user gives a goal without saying 群流, even when the goal has several parts.

- Treat 群流 plus a goal as the trigger, and treat a goal alone as a normal request.

## When to use this skill

- Use this skill when the user says 群流 and gives one overall goal to split across several agents instead of doing it in a single chat.

- Use it for goals that have more than one clear part, such as research plus shortlist plus draft, or search plus check plus book.

- Use it for a trip that needs an itinerary plus flights plus a budget check, for a launch that needs venue research plus a shortlist plus a draft deck, or for a purchase that needs options plus verification plus a final pick.

- Do not use it for a single simple question or a task one agent can finish in one pass.

- Do not use it when the user only wants an answer, a translation, or a quick check, even when the topic looks large.

## Take the goal in as given

- Restate the goal in your own words and keep the user wording beside it so nothing drifts.

- Record the goal, the wanted outcome and the deadline exactly as the user gave them before you add anything.

- Record the numbers the user gave, such as people, nights, dates and budget, and do not round them or fill in a missing number yet.

- Do not split the goal, name agents or assign tasks yet at this stage.

## Run the gatekeeper check first

- Check the goal against the checklist in [Gate checklist](references/gate-checklist.md) before you plan any agent.

- Check nine items in order, namely goal, scope, inputs, constraints, deadline and pace, budget and payment, decision rights, output, and risks and verification.

- Treat a missing item as a blocker when it would change the answer, the cost or who decides, and treat a missing detail as an assumption only when you can state it plainly and the user can overturn it.

- List every gap in one place with the question you need answered and the two recommended options you will offer for it.

- Stop here when a gap is a blocker, and do not invent an agent to cover a goal you do not understand.

## Ground the recommendations in research first

- Do not invent a recommended option from memory alone, and do not guess a price, a date or a ranking.

- Search the web before you offer any recommendation, and use live sources that match the goal, the dates and the budget.

- Check at least two independent sources for every number you put in an option, such as a flight price, a hotel price, a ticket price or a market price, and keep the check time with it.

- Use the research to shape the two recommended options, and name the source behind each option in one short phrase, such as checked against three flight sites on this date, or checked against recent listings for this city.

- Mark an option as unverified when live data could not be found, and say what could not be found instead of filling it in with a plausible number.

- Reuse a past choice only when the new research still supports it, and say so when the research points the other way.

## Ask with options

- Ask for the missing pieces with options, never with a bare open question.

- Give two recommended options plus one custom option for every missing item, and keep that shape for every item.

- Write the first recommended option as the safer or cheaper choice, and write the second recommended option as the richer or faster choice, and say in one short phrase why each one fits, with the research behind it.

- Write the custom option as an invitation to type an answer, such as type your own answer here, and do not fill it in for the user.

- Let the user tap a recommended option or type a custom answer, and treat a tap as a complete answer for that item.

- Ask all missing items in a single short round, grouped by what blocks the plan and what only shapes it.

- Show the options in the platform way for choices, and on Muse use `muse.create_options` with the two recommended replies as tappable options, and add a line that invites the user to type a custom answer when neither fits.

- Do not offer more than two recommended options per item, and do not offer a vague option such as anything is fine.

- Do not ask a second round for the same item when the user already tapped an option or typed a custom answer.

## Present the gate as a clickable interface

- When the platform supports an interactive widget, present the gate as one separate clickable interface instead of a plain text list.

- Build one card per missing item, and put the two recommended options and the custom option inside that card.

- Make each recommended option a tappable button, and make the custom option open a text input where the user types an answer.

- Pre-select the safer or cheaper recommended option for each item, so the user only changes the items they disagree with.

- Put one confirm button at the bottom, and make it show a short summary the user can send back, such as item numbers with the chosen letter and any custom text.

- Ask the user to send that summary back in the chat, and treat that summary as the confirmed answer for the gate.

- Fall back to a plain text list with the same A, B and C shape when the platform has no widget support, and keep the option wording identical in both forms.

## Ask for the missing pieces once

- Offer a sensible default inside each recommended option so the user can accept it with one tap instead of writing a long answer.

- Write down each assumption the user accepts and each answer the user gives, and keep that record with the plan.

- Move on only after the user confirms the goal is complete or tells you to proceed with the stated assumptions.

- Re-run the gatekeeper check when the user changes the goal while answering, and ask with options again for the new gap only.

## Split the work into agents

- Split the goal into two to five agents, with one responsibility per agent and no two agents owning the same output.

- Name each agent for its job, such as researcher, checker, drafter, booker or coordinator, and give each one a single sentence that states what it owns.

- Name one agent as coordinator when the work has more than two agents, and give that agent the job of tracking progress, spotting conflicts and asking the user when agents disagree.

- Keep the team small when the goal is small, and add an agent only when it owns a distinct output the other agents do not produce.

- Use three agents for a typical trip, namely one for the itinerary, one for flights, and one for the budget check and final summary.

- Use three agents for a typical launch, namely one for venue research, one for the shortlist, and one for the draft deck and coordination.

- Do not create an agent for a step that only copies another agent output without adding a check or a new output.

## Write one task brief per agent

- Write a separate brief for each agent using the template in [Agent brief template](references/agent-brief-template.md).

- State the input the agent starts from, the steps it should take, the exact output it must return and how you will know it is done.

- State the output format for each agent, such as a day by day list, a table of three options with prices, or a draft file, and state the length the user can read in one pass.

- State the limits for each agent, such as what it must not book, pay, send or publish without approval, and what it must ask the user about first.

- Give each agent the context it needs in its own brief, and do not rely on another agent memory or another chat to carry that context for it.

- Give each agent the shared goal, the accepted assumptions, the budget, the dates and the decision rule in its own brief, so it can work without asking the user again.

## Define the handoffs and the order

- State the order of work in plain steps, and mark each step as parallel or sequential.

- State each handoff as who passes what to whom and what the next agent must check before it starts.

- Name the final decision that stays with the user, such as which option to pick or whether to pay, and keep that decision out of every agent brief.

- Keep the handoff artifact small and named, such as a shortlist of three options with sources or a draft file, so the next agent can verify it without rereading the whole chat.

- Let independent agents run in parallel, and let a dependent agent start only after the agent it builds on has finished.

- Name the coordinator as the receiver for the final handoff, and give the coordinator the job of checking the total against the budget before the user sees it.

## Present the plan and run it

- Show the user the full plan before you run it, with the goal, the assumptions, the agents, the briefs in short form and the handoffs.

- Show the plan as a short list the user can approve with one tap, and do not hide the assumptions in a long paragraph.

- Wait for the user to approve the plan or correct it, and change the agents and briefs to match the correction instead of running the old plan.

- Run the plan in the order you defined, and let each agent finish its own output before the next agent builds on it.

- Tell the user when an agent finishes, what it delivered and what happens next, instead of staying silent through a long run.

## Verify each delivery

- Check each agent output against its brief before you pass it on, and check sources, numbers and dates against the original rather than trusting a summary.

- Check that every price has a source and a check time, that every date matches the goal, and that every total adds up to the stated budget.

- Mark anything you could not verify as unverified in the handoff, and do not present it as confirmed.

- Send a task back to its agent when the output misses the brief, and state what is missing in one sentence.

- Ask the user to decide when two agents disagree and neither source settles it.

- Keep a short list of unverified items for the final summary, so the user knows what to recheck before paying or booking.

## Adapt to the platform you are on

- Use a group chat when the platform supports several agents in one conversation, and put the coordinator and the shared goal in that chat.

- Spawn one subagent per agent when the platform supports subagents, and pass each one only its own brief plus the shared goal and assumptions.

- Run the agents in sequence in one chat when the platform supports only one agent, and label each section with the agent name so the user can follow the handoffs.

- Keep the gate, the briefs and the handoffs the same on every platform, and change only how you launch the agents.

- Keep the options shape the same on every platform, and change only how the user taps or types an answer.

## Available connectors

- Use the connector search on the platform you are running on to find other connectors and related skills, and on Muse that search is `muse.connector_search` and `muse.skill_search`.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Start with one agent on a low risk part of the goal when the user is unsure, and expand to a team only after that first output matches the brief.

- Ask the user to pick the final option from a shortlist instead of letting an agent pick it when the choice costs money or commits the user.

- Reuse a brief that worked before instead of rewriting it, and change only the goal, the inputs and the limits.

- Offer the cheaper recommended option first when the user named a tight budget, and offer the faster recommended option first when the user named a tight deadline.
