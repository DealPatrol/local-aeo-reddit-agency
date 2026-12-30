# Gap-based outbound drafts (Deeplead-style, drafts only)

Deeplead writes each email from public information about the recipient's company. This version personalizes with on-site gaps found on the prospect's own website by tools/site_check.py, so the owner can check the claim.

## Steps

1. Build the prospect list privately (not in this public repo). Drop dental, med spa, law firms, businesses in Gadsden and the rest of Etowah County (outreach paused), previously contacted businesses, and anyone who opted out.
2. Run the checker and the draft tool:

       python3 tools/site_check.py --batch prospects.csv --json > /tmp/checks.json
       python3 tools/gap_drafts.py /tmp/checks.json > /tmp/drafts.md

3. Review each draft. Open the site and confirm the gap is real. Fix wording that sounds robotic.
4. Cole sends. Agents never send. Before sending an email, add the Front Porch Growth postal address and an opt-out line. Use only email addresses published on the business's own site, and send at most 5 new first-touch emails per weekday. First touches offer the free snapshot only.
5. Texts: one first text and at most one follow-up per business. Every text ends with "Reply STOP and I won't text again." Honor STOP immediately.
6. Follow up once, 3-5 days later, with a different gap or the free check offer. Then stop.
7. If the owner says yes to the free check, follow [delivery/LEAD-HANDOFF.md](../delivery/LEAD-HANDOFF.md) and prepare the one-page snapshot within 24 hours. Include real-tool screenshots when a real check was run. The snapshot includes the soft $497 Citation Sprint next step.

## What drafts never say

- What ChatGPT, Google AI or Perplexity says about the business (needs real-tool checks).
- Prices in the first touch, guarantees, rankings, lead counts, case studies.
- Anything about text-back, calendar booking, live transfer, booked jobs or revenue, or HIPAA.

## Sample output (example.com, not a prospect)

> Hi, this is Cole with Front Porch Growth. I looked at the Example Domain website and noticed your homepage has no local-business structured data, and has no meta description. Want a free one-page check of your website? Reply STOP and I won't text again.
