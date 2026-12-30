# Onboarding checklist: first hour after payment

Owner: intake agent (AEO Visibility Agency bot). Cole verifies exceptions and sends all messages. Times are Central Time.

## Minutes 0 to 15: verify the payment

- [ ] Read the payment from Stripe with a read-only lookup. Do not create or change anything in Stripe.
- [ ] Confirm a live-mode Checkout Session with `status` = `complete` and `payment_status` = `paid`. An open or expired session, a redirect to a thank-you page, or a test payment is not a payment.
- [ ] Match the Checkout Session's payment link to the Citation Sprint or Found Local link in [README.md](README.md). Do not identify the plan by amount alone.
- [ ] Check existing client folders for the same Checkout Session id. If it was already processed, stop so the client is not onboarded twice.
- [ ] If the payer is a dental, med spa or law business, or anything about the payment is unclear, stop and tell Cole.

## Minutes 15 to 30: create the client folder

Create `/workspace/never-miss-a-job/clients/<slug>/` on the private box. Never create it in this repo. Use a lowercase slug; if the folder exists for a Sprint client upgrading to Found Local, reuse it.

~~~text
/workspace/never-miss-a-job/clients/<slug>/
  plan.md            plan, payment date, checkout session id, day 10 deadline,
                     credit end date (payment + 30 days), first Friday, contacts
  intake.md          copy of the kickoff questionnaire; add answers when returned
  access.md          which invitations were requested and granted, with dates; no passwords
  runs.csv           AI search check log with header row
  runs/              dated screenshots and saved answers
  entity/            NAP table, schema, llms.txt, backups
  pages/             answer pages and repurposed drafts
  mentions/          community answer drafts and client posting log
  reports/           delivery, Friday and monthly reports
  drafts/            messages waiting for Cole
  cs-log.md          dated approvals, changes and issues
~~~

- [ ] Copy the pre-sale snapshot and its check files into the client folder, if one exists.
- [ ] Update the private pipeline `/workspace/never-miss-a-job/sprint-pipeline.csv` to paid, and add the payment date.

## Minutes 30 to 45: prepare the welcome email

Save as `drafts/welcome.md`. Include a copy of [KICKOFF-QUESTIONNAIRE.md](KICKOFF-QUESTIONNAIRE.md) below the note or as an attachment.

~~~text
Subject: Welcome to Front Porch Growth

Hi {first name or "there"},

Thank you for choosing Front Porch Growth. I received your payment for {the Citation Sprint / Found Local}.

To get started, please reply with answers to the kickoff questions below within one business day.
Short answers are fine. We will use them to confirm your business details and run your baseline check.

{Sprint only:} Your Citation Sprint will be delivered by {day 10 date}.

{Access:} If you use a website editor or Google Business Profile, please send an invitation through
that platform when you are ready. Please do not email passwords.

You can reply here or call me at {Front Porch Growth callback number}.

{Front Porch Growth signature}
~~~

Remove the plan-specific lines that do not apply.

## Minutes 45 to 60: hand to Cole

- [ ] Tell Cole privately that a payment arrived, which plan it was, where the folder is, and that the welcome draft is waiting.
- [ ] **Cole reviews and sends the welcome email.** Record when it was sent in `cs-log.md`.
- [ ] Record reminders in `plan.md`: day 1 questionnaire follow-up, day 6 Cole review, day 10 delivery (Sprint); every Friday (monthly); credit end date.

Next business day: if the questionnaire has not returned, prepare one reminder draft for Cole.

## If onboarding is automated later

A scheduled job may perform the verification, folder creation and draft preparation. It must use the same duplicate check and the same approval gates. No such job is included in this repo.
