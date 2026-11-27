# Research tiers and budget

The point of this file is to spend as few searches as possible. Most facts in a plan are arithmetic or judgment, not research.

## Tier table

| Tier | Test | Action | Examples across families |
|---|---|---|---|
| V0 compute | Derivable from numbers the user gave, or from a fixed rule | No search. Compute and show the working | weekday of 2027-01-25; 7 nights means 8 days; currency conversion at a rate already recorded; line-item totals; word count against a limit; elapsed days to a deadline |
| V1 confirm once | A single constant that shapes the whole plan | One search, written to `03_research.md`, reused by every agent, never rechecked | exchange rate, visa fee, tax rate, official holiday table, a licence tier's price, an API rate limit |
| V2 must verify | Would change money, feasibility, a time window or a version | Search, at most two independent sources, at most three route changes per number | live price, stock or availability, schedule and times, opening hours, booking deadline, promotion expiry, dependency version, contract term, regulation text, current API signature |
| V3 skip | Common knowledge, geography, general practice, style convention | No search. Mark it as judgment and overturnable | January is cold in Kyoto; Nara is close to Namba; a sorted list beats an unsorted one; REST over GET for reads |

The V2 list for a given goal comes from the domain playbook in [domains](domains.md), not from taste. Where the playbook and this table disagree, the playbook wins because it is narrower.

## Budget

| Stage | Searches allowed | Over budget |
|---|---|---|
| Gate | 0, or at most 2 for a V1 constant | Compute it, or mark it unverified |
| Research | 3 per V2 category, 12 per run | Stop, issue a manual check sheet |
| Split, briefs, handoff | 0 | Never search while writing a brief |

A "category" is one kind of fact, not one number: three supplier quotes is one category, three prices from three different domains is three.

## Failure protocol

1. For each V2 number, try at most three routes: another site, another endpoint such as a mobile page or an API, another representation such as a different date range or a different query parameter order.
2. When three consecutive V2 numbers cannot be captured, stop automatic capture for that whole category. Do not keep trying the same block.
3. Issue a manual check sheet instead. One row per number: what to look up, the deep link with full query parameters, the fields to copy, and the format to send back.
4. Never fill a gap with a plausible number, a range, or an average. A range is only allowed when the source itself published the range.

Blocked looks like this in practice: JS-rendered listings, captcha walls, bot detection, login-gated prices, PDFs behind a form, a CLI that needs credentials. All four are the same case — the fact is not reachable from here, so it goes to a human with a link.

## `03_research.md` format

```
| field | value | source | checked at | tier |
|---|---|---|---|---|
| JPY/CNY | 4.2013 | 中国外汇交易中心 2026-11-27 | 2026-11-27 20:44 | V1 |
| PVG-KIX return fare | unverified | 7 sites blocked | 2026-11-27 20:50 | V2 |
| node runtime | 22.11 LTS | nodejs.org releases | 2026-11-27 20:52 | V2 |
```

- One fact, one row. Every agent reads this file and cites it.
- Never look up the same fact twice in one run. If a value is missing, the row says unverified and the manual check sheet carries the link.
- A row with tier V2 and value unverified must also appear in the unverified list of the final delivery, with what is at stake: money, time, risk, or a decision that cannot be made.

## Manual check sheet format

```
## 需人工复核
| # | 要点 | 深链 | 需抄录字段 | 回填格式 |
|---|---|---|---|---|
| 1 | 竞品 B 企业版年费 | https://... | 席位 / 年费 / 续费折扣 / 是否含 SLA | 席位, 年费, 折扣, SLA |
```

The sheet is a deliverable, not an apology. It tells the user exactly which link to open and which four fields to read.

## What counts as judgment, not research

- Which approach, how many parts, what order, what pace.
- Whether a plan is too packed, given a limit you computed.
- Whether an option is cheaper in relative terms, given numbers you already have.
- Whether a design is good, given the constraints the user set.

State the basis in one clause and mark it overturnable. Do not search to justify a structural choice.
