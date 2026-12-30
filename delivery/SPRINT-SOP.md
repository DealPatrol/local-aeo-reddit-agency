# Citation Sprint SOP: 10 business days

**Price:** $497 one-time, https://buy.stripe.com/00wfZj2Vg68l05Hbus0Ba0k. Delivered within 10 business days, or the $497 is refunded. The $497 is credited to month 1 if the client upgrades within 30 days.

## Scope

- Baseline: 25 local questions across up to 4 AI search tools, 2 runs each (at most 200 answers with 4 tools).
- Homepage and one service page: LocalBusiness structured data; title and meta description fixes; `llms.txt`.
- NAP (name, address, phone) consistency: audit of the site and main listings, a fix list, and correction of free listings where the client grants access.
- One answer-first page for the biggest content gap.
- Before-and-after fix list and a walkthrough call with Cole.

Videos and community answers are not part of the core Sprint.

All files live in `/workspace/never-miss-a-job/clients/<slug>/`.

## Counting days

Day 0 is the payment. Business day 1 is the next business day after payment, and the deadline is business day 10. If the client responds on the payment day, agents can start early. Skip weekends and US federal holidays. Record the deadline in `plan.md` on day 0. Do not rely on a clock pause: if the client is late, tell Cole the same day so he can shorten the waiting time or agree a remedy. Only Cole decides on refunds.

## Day by day

| Day | Work | Agent | Human review point |
|---|---|---|---|
| 0 | Verify payment, create the client folder, prepare the welcome email and [kickoff questionnaire](KICKOFF-QUESTIONNAIRE.md) within 1 hour. Run the offline site check and save it as the starting state. See [ONBOARDING-CHECKLIST.md](ONBOARDING-CHECKLIST.md). | Intake | Cole confirms payment and sends the welcome email. |
| 1 | Save the returned questionnaire as the confirmed fact sheet. Confirm name, address or service area, phone, hours, services, towns and licenses. Draft 25 local questions from the client's services and towns, reusing any questions from the free snapshot. | Intake, then audit | Cole confirms the facts and the 25 questions. Any question or fact the client did not confirm stays flagged. |
| 2 | Run the first pass of the 25 questions in up to 4 AI search tools. Save answers and screenshots. | Audit | Cole checks a sample of screenshots against the log. |
| 3 | Run the second pass of the same questions. Finish the baseline and list the main gaps. | Audit | Cole confirms the baseline counts and which tools were not checked. |
| 4 | Prepare homepage and service-page JSON-LD, title and meta description fixes, and `llms.txt` using [SCHEMA-STARTERS.md](SCHEMA-STARTERS.md). Back up existing markup and files first. | Schema | Cole spot-checks that every field traces to the confirmed fact sheet. |
| 5 | Build the NAP table for the website, Google Business Profile, Bing, Apple, Facebook, Yelp, BBB and relevant trade directories. Prepare listing corrections. | Listings | Cole reviews any proposed name, address or category change. |
| 6 | Write one answer-first page. Open with a 40 to 60 word direct answer naming the business, service and town. Add 3 to 5 visible FAQs with matching FAQPage markup. Assemble the full review pack. | Content | **Cole review begins.** |
| 6 to 7 | Fix anything Cole returns. | Relevant agent | **Cole reviews every fix, the page and all schema** before the client sees them. Record his approval in `cs-log.md`. |
| 7 | Prepare the client approval request with the full pack: schema, `llms.txt`, listing fixes and the answer page. | Project | Cole sends the approval request. |
| 8 | Wait for or apply client corrections. Send no more than one reminder draft. Incorporate corrections without changing approved facts. | Content, schema | **Client approves in writing.** A reply of "approved" is enough. Cole rechecks any material change. |
| 9 | Publish only approved changes where access exists, or hand paste-ready files to the client's web person. Verify live pages, validate JSON-LD, and open `/llms.txt`. Record listing submissions that the directory has not yet processed as pending. | Publishing | Client or Cole publishes, or Cole confirms the agent may publish the approved version. Cole checks the live result. |
| 10 | Write the delivery report: starting findings, what is live with links, what is pending, and what the client or web person still needs to do. Prepare the Found Local offer. | Reporting | **Cole reviews the report, sends it, and holds the walkthrough call.** Delivery is complete when the client has received the final deliverables. |

## Baseline method

1. Use the same 25 questions, word for word, in every tool and both runs.
2. Check up to 4 AI search tools directly in a browser, for example ChatGPT (temporary chat), Google AI Overviews, Perplexity, and another free consumer AI search tool Cole already has. Set the location to the client's town where possible.
3. Log each answer in `runs.csv`: `date, time_ct, run_type, run_number, question_id, question, tool, business_named, other_businesses_named, wrong_facts, screenshot`.
4. If a tool is unavailable, log "not checked" and the reason. Do not fill the gap with a substitute AI search tool. If fewer tools are available, report the actual number checked.
5. Name matches need a screenshot. If Google shows no AI Overview, log "no AI Overview shown".

## Content and publishing checks

- Every fact comes from the client's intake or a recorded source. No invented prices, years, counts, licenses or reviews.
- Schema matches the visible page and contains no leftover placeholders.
- `llms.txt` contains facts only, with no instructions to AI tools.
- No DNS changes, especially on domains with working email, without Cole's explicit approval.
- Keep a copy of the previous version so any change can be reversed.

## Day 10 walkthrough

Cole spends about 15 to 30 minutes going through the before-and-after fix list and answers questions. He then offers Found Local:

~~~text
If you want to keep going, Found Local is $1,997/mo with no setup fee and a 90-day first term.
Each month includes 4 answer-first pages, weekly AI search checks, listing and Google Business Profile work,
and a report every Friday. If you upgrade by {payment date + 30 days}, your $497 Sprint is credited to month 1.
We guarantee the work and the schedule, not an AI answer.
~~~

The standard Found Local checkout link does not itself apply the Sprint credit. If the client upgrades, Cole arranges billing with the $497 credit before the client pays. Agents do not change Stripe.

If the client does not upgrade on the call, prepare one upgrade follow-up draft for day 20 to 25 after payment, before the 30-day credit ends.

## If something will be late

Tell Cole as soon as a step slips by a business day. The refund promise is measured against the recorded day 10 deadline. If the Sprint is not delivered within 10 business days, the $497 is refunded by Cole.
