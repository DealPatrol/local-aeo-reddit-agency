# Local AEO + disclosed community answers (Front Porch Growth)

Productized system for local service businesses: make the business easy for Google and AI search tools to understand and cite, using on-site fixes, listings, answer pages, and honest community answers posted from the owner's own disclosed account.

This repo is the source of truth for Front Porch Growth's local AI search visibility service and its delivery. Start with [delivery/README.md](delivery/README.md).

## Rules that override the original README

The starter README said "high-ticket retainers with outcome guarantees" and "Reddit seeding". Both are replaced:

- **Process guarantees only.** We guarantee the work and the schedule, not an AI answer. Outcome guarantees (for example "cited in ChatGPT or money back") wait on attorney review. Reddit Agency's pay-on-results promise is not copied.
- **No seeding.** No planted mentions, no fake or warmed-up accounts, no vote manipulation. Community answers are written as drafts; the business owner posts them from the business's own disclosed account, follows each community's rules, and discloses the connection.
- **Excluded until attorney review:** dental, med spa, and law firms.
- **Gadsden and Etowah County are open for outreach** (Cole lifted the earlier pause on Dec 18, 2026).
- **No claims** about text-back, calendar booking, live transfer, booked jobs or revenue, or HIPAA.
- **No invented case studies.** There are 0 paid clients so far.
- Drafts only. Nothing is sent or posted by this repo.

## Live pricing (unchanged)

| Step | Price | Link |
|---|---|---|
| Free AI Visibility Snapshot | $0 | [delivery/SNAPSHOT-TEMPLATE.md](delivery/SNAPSHOT-TEMPLATE.md) |
| Citation Sprint (one-time, delivered within 10 business days or refunded; credited to month 1 if the client upgrades within 30 days) | $497 | https://buy.stripe.com/00wfZj2Vg68l05Hbus0Ba0k |
| Found Local (monthly) | $1,997/mo | https://buy.stripe.com/9B64gBanIfIVaKleGE0Ba0m |
| Recommended (monthly) | $3,497/mo + $1,250 setup | Cole provides checkout |
| Market Leader (monthly) | $6,997+/mo + $2,500 setup | Cole provides checkout |

Found Local has a 90-day first term and no setup fee.

## Files

| File | What |
|---|---|
| delivery/ | Canonical offer, lead handoff, onboarding, Sprint and Found Local SOPs, and delivery templates |
| tools/audit_snapshot.py | Offline one-page AI Visibility Snapshot generator |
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
    python3 tools/audit_snapshot.py --name "Example" --city "Town" --state AL --url https://example.com --site-check /tmp/check.json --out-dir /tmp/example-snapshot
    python3 tools/test_gap_drafts.py
    python3 tools/test_audit_snapshot.py

Keep prospect lists, contact details and check outputs with real business names out of this public repo.
