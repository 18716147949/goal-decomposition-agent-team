# Gate checklist

Use this checklist before you name any agent. A goal passes the gate only when every blocker below is answered or explicitly accepted as an assumption.

## The nine checks

1. Goal
   - What is the user trying to achieve, in one sentence?
   - What counts as done, and what does not count?
   - Blocker if the goal is vague enough that two agents could aim at different things.

2. Scope
   - What is in scope, and what is explicitly out of scope?
   - What should no agent touch, spend on, contact, or publish?
   - Blocker if an agent could expand the work without the user noticing.

3. Inputs
   - What facts, files, links, accounts, or preferences does the work start from?
   - Where does each input come from, and who provides it?
   - Blocker if an agent must guess a key fact to start.

4. Constraints
   - What limits apply, such as language, region, date range, quality bar, or tools to avoid?
   - What must the agents never do without asking first?
   - Blocker if a limit would change which options are valid.

5. Deadline and pace
   - When is the result needed, and is there a hard date or only a preference?
   - Does the work need to run in the background, or is the user waiting in the chat?
   - Blocker if a date in the goal is missing and timing changes the answer, such as a price, a ticket, or a booking.

6. Budget and payment
   - Is there a spending limit, and what is the per-item limit?
   - Who pays, and does any payment, booking, or order need user approval first?
   - Blocker if money is involved and the approval rule is not stated. Default to no payment and no booking without approval.

7. Decision rights
   - Which decisions stay with the user, and which can an agent make alone?
   - Who decides when two agents disagree?
   - Blocker if the final choice is not named.

8. Output
   - What should each agent return, in what format, and where should it land?
   - How long should it be, and what must it include, such as sources, prices, or dates?
   - Blocker if the user cannot tell a good output from a bad one.

9. Risks and verification
   - What could go wrong, such as a wrong price, a dead link, or a message sent to the wrong person?
   - How will each output be checked before it is used?
   - Blocker if a high-risk step has no check.

## Research before you recommend

Search the web before you write any recommended option. Do not recommend from memory alone.

- Search for live prices, dates, availability and rankings that match the goal.
- Check at least two independent sources for every number in an option, and keep the check time.
- Shape option A from the cheaper or safer live result, and shape option B from the richer or faster live result.
- Name the source behind each option in one short phrase.
- Mark an option as unverified when live data could not be found, and say what is missing.
- Reuse a past choice only when the new research still supports it.

For a trip, check flight sites and hotel pages for the exact dates before you recommend a city, a budget or a pace. For a purchase, check listings and reviews before you recommend a model or a price. For a launch, check venue pages and recent reports before you recommend a city or a format.

## How to ask with options

For every missing item, give 2 recommended options plus 1 custom fill-in option. The user taps a recommended option or types a custom answer. Never ask a missing item with a bare open question.

- Option A is the safer or cheaper recommended choice, with one short reason.
- Option B is the richer or faster recommended choice, with one short reason.
- Option C is a custom fill-in. Write it as type your own answer here, and leave it blank for the user.

Example shapes, adapt the values to the goal:

- Destination. Option A is one city, slow pace. Option B is two cities, classic route. Option C is type your own cities here.
- Departure city. Option A is the nearest large airport. Option B is the cheapest airport nearby. Option C is type your own departure city here.
- Budget. Option A is a value total with a stated number. Option B is a comfortable total with a stated number. Option C is type your own budget here.
- Output. Option A is itinerary plus flight options only. Option B is itinerary plus flight plus hotel options. Option C is type your own output here.
- Pace. Option A is slow, 1 to 2 stops a day. Option B is standard, 3 to 4 stops a day. Option C is type your own pace here.
- Booking rule. Option A is plan only, no booking and no payment. Option B is hold options for the user to confirm. Option C is type your own rule here.

On Muse, present the 2 recommended options as tappable options, and add a line that invites the user to type a custom answer when neither fits. On another platform, list A, B and C in text, with C as the free text line.

## Clickable gate interface

When the platform supports an interactive widget, present the gate as one separate clickable interface.

- One card per missing item, with the item question at the top.
- Inside each card, option A and option B as tappable buttons, and option C as a button that opens a text input.
- Pre-select option A for each item, so the user only changes what they disagree with.
- One confirm button at the bottom, showing a short summary such as item numbers with the chosen letter and any custom text.
- Ask the user to send that summary back in the chat, and treat it as the confirmed gate answer.
- Keep the option wording identical to the plain text form, so the two forms never drift apart.

## How to use the result

- Copy the unanswered items into one message to the user.
- For each item, give 2 recommended options plus 1 custom fill-in option, as above.
- Write the accepted options and custom answers down as assumptions, next to the goal.
- Only after the user confirms, or says to proceed with the stated assumptions, move on to splitting the work into agents.
- If the user changes the goal while answering, run the checklist again on the new wording before you plan.
