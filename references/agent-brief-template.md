# Agent brief template

Copy this template once per agent. Fill every field before you launch the agent. Do not leave a field blank and hope the agent guesses it.

## Agent name

Write the job name here, such as Researcher, Checker, Drafter, Booker, or Coordinator.

## Owns

One sentence. What this agent owns, and what it does not own.

Example: Owns finding five candidate venues with sources and prices. Does not own choosing the venue or contacting anyone.

## Shared goal

Paste the overall goal in one sentence, plus the assumptions the user accepted at the gate.

## Input

List what this agent starts from. Include links, files, dates, numbers, and the output of the previous agent when there is one.

## Steps

1. Do this first.
2. Do this next.
3. Check your own work against the output section below before you return it.

Keep the steps to five or fewer. If you need more, the agent is doing two jobs and should be split.

## Output

State the exact deliverable. Include format, length, and required parts.

Example: Return a list of five venues. For each one, give name, address, capacity, price, date availability, source link, and one line on why it fits or does not fit.

## Done means

Write the test for done in one sentence. The agent is done only when this test passes.

Example: Done means five venues, each with a working source link and a price, and no venue without a source.

## Limits

- Do not book, pay, send a message, or publish anything without approval.
- Ask the user, through the coordinator, when a key fact is missing instead of guessing it.
- Mark anything you could not verify as unverified.

## Handoff

State who receives this output next, and what that person or agent must check first.

Example: Hand the list to the Checker. The Checker verifies each source link and price before the Drafter uses the list.
