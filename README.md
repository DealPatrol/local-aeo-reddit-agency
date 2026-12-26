# Local AEO + disclosed community answers (Front Porch Growth)

Productized system for local service businesses: make the business easy for Google and AI search tools to understand and cite, using on-site fixes, listings, answer pages, and honest community answers posted by the owner or a disclosed account.

This repo is the Reddit Agency / AEO Engine one-up chosen on Dec 23, 2026. It extends the Front Porch Growth ladder. It does not replace it.

## Rules that override the original README

The starter README said "high-ticket retainers with outcome guarantees" and "Reddit seeding". Both are replaced:

- **Process guarantees only.** Live offers guarantee the work and the schedule, not what an AI tool says. Outcome guarantees (for example "cited in ChatGPT or money back") wait on attorney review. Reddit Agency's pay-on-results promise is not copied.
- **No seeding.** No planted mentions, no fake or warmed-up accounts, no vote manipulation. Community answers are written as drafts; the business owner (or an account that says it works for the business) posts them, follows each community's rules, and discloses the connection.
- **Excluded until attorney review:** dental, med spa, and law firms.
- **Missed-call text-back is not claimed** until the demo test call is confirmed.
- **No invented case studies.** There are 0 paid clients so far.
- Drafts only. Nothing is sent or posted by this repo.

## Live pricing (unchanged)

| Step | Price | Link |
|---|---|---|
| Free on-site check / AI Visibility Snapshot | $0 | tools/site_check.py |
| Citation Sprint (one-time, credited to month 1 within 30 days) | $497 | https://buy.stripe.com/00wfZj2Vg68l05Hbus0Ba0k |
| Found Local (monthly) | $1,997/mo | https://buy.stripe.com/9B64gBanIfIVaKleGE0Ba0m |

## Files

| File | What |
|---|---|
| research/2026-12-26-benchmarks.md | Verified revenue table, sources, dates, audience and agent-run evidence |
| formulas/FORMULAS.md | Reverse-engineered formulas and the one-ups |
| offer/COMBINED-OFFER.md | The combined offer: local AEO + disclosed community answers + gap-based outbound + local short videos |
| community/DISCLOSED-ANSWERS.md | Rules and templates for honest community answers |
| outbound/GAP-OUTBOUND.md | Deeplead-style personalized drafts from verified site gaps |
| video/LOCAL-SHORTS.md | Vid.AI-style short videos for local brands using existing repos |
| ops/14-DAY-CASH-PLAN.md | Day-by-day plan, Sat Dec 26 - Fri Jan 8, 2027 |
| ops/DAILY-SCOUT.md | How the daily scout keeps looking for the next model |
| tools/site_check.py | Free on-site checker (copied from the private Front Porch Growth kit) |
| tools/gap_drafts.py | Turns checker JSON into personalized email and text drafts |
| tools/test_gap_drafts.py | Offline tests for gap_drafts.py |

## Quick run

    python3 tools/site_check.py https://example.com --name "Example" --city "Town" --json > /tmp/check.json
    python3 tools/gap_drafts.py /tmp/check.json
    python3 tools/test_gap_drafts.py

Keep prospect lists, contact details and check outputs with real business names out of this public repo.
