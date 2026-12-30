# Front Porch Growth lead handoff

This is the written handoff between Front Porch Growth intake, the AEO delivery agents and Cole. One lead has one owner at a time.

## Where files live

| Record | Location |
|---|---|
| Shared Front Porch Growth lead pipeline | `/workspace/never-miss-a-job/pipeline.csv` |
| Snapshot and Sprint tracking | `/workspace/never-miss-a-job/sprint-pipeline.csv` |
| AEO outreach pipeline (check for duplicates) | `/workspace/local-aeo-citation-engine/outreach/pipeline.csv` |
| Suppression lists | `/workspace/local-aeo-citation-engine/outreach/suppression.csv`, plus any opt-out noted in the pipelines |
| Pre-sale checks, snapshots, notes and drafts | `/workspace/never-miss-a-job/daily/YYYY-MM-DD-<slug>/` |
| Paid client files | `/workspace/never-miss-a-job/clients/<slug>/` |

Nothing with lead or client details goes into this public repo.

## Steps

| # | Step | Owner | Action and timing |
|---|---|---|---|
| 1 | Lead arrives | Front Porch Growth intake | **Reply:** take the email or message from Cole's inbox. **Call:** Cole writes brief notes from the call to Front Porch Growth's callback number. **Form:** take the submission from the Front Porch Growth website inbox. Record source, date and time CT, business, trade, town, website, contact and what they asked. |
| 2 | Screen | Front Porch Growth intake | Check all pipelines and suppression lists. Merge duplicates into one lead instead of creating another. Stop and tell Cole if the lead is dental, med spa or law. Do not send outbound follow-ups to Gadsden/Etowah while that pause stands; refer any inbound inquiry from that area to Cole. |
| 3 | Hand off | Front Porch Growth intake to AEO Visibility Agency bot | Add or update the row in `sprint-pipeline.csv` with stage `interested`, and save the original message or call notes in the dated private folder. Hand off the same business day. |
| 4 | Build snapshot | AEO Visibility Agency bot | Within 24 hours of the yes, build the snapshot with [SNAPSHOT-TEMPLATE.md](SNAPSHOT-TEMPLATE.md). Set stage to `snapshot ready`. |
| 5 | Review and send snapshot | Cole | Cole checks the snapshot and cover note and sends it. Set stage to `snapshot sent` with the date. |
| 6 | Answer questions | AEO Visibility Agency bot drafts; Cole sends or calls | Draft replies using the live offer only. The snapshot already includes the soft $497 Citation Sprint next step. |
| 7 | Follow up | AEO Visibility Agency bot drafts; Cole sends | If no reply after 3 business days, prepare one short follow-up. Check the inbox first so a person who replied does not get a follow-up. Stop after one follow-up unless the lead re-engages. |
| 8 | Sprint decision | Cole | The lead pays through https://buy.stripe.com/00wfZj2Vg68l05Hbus0Ba0k. A yes without payment is not a paid client. |
| 9 | Payment and delivery | AEO Visibility Agency bot | Verify payment and run [ONBOARDING-CHECKLIST.md](ONBOARDING-CHECKLIST.md), then [SPRINT-SOP.md](SPRINT-SOP.md). Only the AEO Visibility Agency bot handles delivery from here. |
| 10 | Upgrade | AEO Visibility Agency bot drafts; Cole decides and talks to the client | Offer Found Local at the day 10 walkthrough, with the $497 credit if the client upgrades within 30 days. |

## Closing or stopping a lead

- Opt-out, decline or bounce: mark the lead suppressed in every pipeline where it appears, and send nothing further.
- Direct Sprint or Found Local payment without a snapshot: skip to step 9.
- If a lead asks about a different Front Porch Growth service, Cole decides who handles it. Do not mix unrelated offers into the snapshot.

## Daily coordination

Front Porch Growth intake and the AEO Visibility Agency bot use the same pipeline rows as the record of handoff. Each update records the date and the current owner. The private daily summary counts new leads, snapshots sent, replies, verified payments and deliveries due. Do not count drafts as sent messages or unpaid checkout sessions as payments.
