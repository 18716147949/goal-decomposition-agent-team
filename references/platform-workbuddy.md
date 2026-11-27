# Platform note: WorkBuddy

Everything here is a mapping, not a rule change. The gate, the tiers, the briefs and the handoffs stay identical.

## Asking for the missing items

- Use the question tool. Two options per question, no third option: that tool already offers a free-text field, and adding a third option duplicates it.
- At most four questions per call. With more than four items, send the first four, then carry the rest into the next call with identical wording. A carried-over item is not the forbidden second ask.
- The tool returns the chosen labels. Treat a tap as a complete answer and do not re-ask that item.

## allocate mode

- Nothing is spawned. No subagent call, no background task, no file written outside the four artifacts.
- The deliverable is the text: role table, handoff lines, and one fenced block per brief.

## execute mode

- Spawn one subagent per agent, in the order defined. Pass only that agent's brief plus the `02_plan.md` shared header path; do not pass the conversation.
- Parallel agents go out in one message. Serial agents wait for the prior artifact to exist on disk.
- On a single-agent setup, run the sections in sequence in one chat and label each section with the agent name.

## Context economy

- Attach only the reference files the current step needs. Loading all of them at once costs more than the run saves.
- Do not repeat the shared header when handing a brief to a subagent: give the path.

## Connectors

- Use the connector search in the plus menu of the chat window when a step needs an external system.
- Do not build a connector for a one-off lookup that a single search answers.
