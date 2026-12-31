# Free AI Visibility Snapshot template

Private output. Cole reviews before sending. Free first touches offer the free snapshot only, with no price.

## Generate it

~~~bash
DIR=/workspace/never-miss-a-job/daily/YYYY-MM-DD-snapshots
mkdir -p "$DIR"
python3 tools/site_check.py "{website URL}" --name "{Business}" --city "{Town}" --json > "$DIR/{slug}-check.json"
python3 tools/audit_snapshot.py --name "{Business}" --trade "{Trade}" --city "{Town}" --state AL \
  --url "{website URL}" --site-check "$DIR/{slug}-check.json" \
  --checked-on YYYY-MM-DD --out-dir "$DIR" --slug {slug}
~~~

The generator runs offline and writes `{slug}.md` and a printable `{slug}.html`. It refuses to write inside this public repo. Do not build a snapshot from a site that failed to load or rendered only with JavaScript; check that site by hand first.

To add real AI-answer evidence, save a private proof log and append `--proof-log "$DIR/{slug}-proof.json"`:

~~~json
[
  {
    "timestamp": "YYYY-MM-DDTHH:MM:SS-06:00",
    "engine": "Google AI Overview",
    "question": "best {trade} in {Town} AL",
    "answer": "{short, faithful record of the businesses named}",
    "mentioned": false
  }
]
~~~

The generator displays whatever proof entries it receives. Only enter real browser checks that have saved screenshots, and recheck results older than about 7 days. If the business is named, record that fact and do not send a "not named" claim. If no AI Overview appeared, do not enter `false`; leave that check out and note "no AI Overview shown" privately.

## Cover note (email body)

~~~text
Subject: Your free AI Visibility Snapshot

Hi {first name or "there"},

Here is the free one-page snapshot of the {Business} website. It shows what I found on {checked date} and three fixes you can make yourselves.

If you would rather have me handle them, the Citation Sprint is $497 one-time and is delivered within 10 business days. You can reply here with any questions.

{Front Porch Growth signature}
~~~

## Generated snapshot

~~~markdown
# 1-Page Local AI Visibility & Website Audit Snapshot

**{Business}**  
{Trade} · {Town}, AL  
{website URL}  
Prepared {YYYY-MM-DD}. On-site check recorded {YYYY-MM-DD}.

## Verified on-site gaps

These are facts from the public homepage check. They do not say what ChatGPT, Google AI, or Perplexity answer.

- {finding recorded by site_check.py}

Also recorded on that check:

- {positive finding recorded by site_check.py}

Other recorded notes:

- {other finding recorded by site_check.py, such as a missing sitemap}

## 3 fixes any shop can make right away

1. {fix for the first gap}
2. {fix for the second gap}
3. {fix for the third gap}

## Dated AI-answer proof log

{Not checked yet, or one dated entry per real check}

## Next step

If you want these on-site items handled for you, the Citation Sprint is $497 one-time. It is credited to month 1 if you upgrade within 30 days. It is delivered within 10 business days, or the $497 is refunded.

Citation Sprint: https://buy.stripe.com/00wfZj2Vg68l05Hbus0Ba0k

This snapshot covers the website check and any dated proof-log entries above. It does not promise what an AI tool will say, or any ranking, lead, or call result.
~~~

How the generator fills optional sections:

- If none of its seven tracked fields is a gap, it prints "No gaps from the checked homepage fields were recorded."
- "Also recorded on that check" and "Other recorded notes" appear only when there are entries.
- When there are fewer than three tracked gaps, it fills the remaining fixes with general upkeep steps.
- With no proof log, the proof section reads exactly: `Not checked yet. No claim is made about what an AI search tool says.`
- Each proof entry renders as a bullet with timestamp and tool, followed by `Question:`, `Answer logged:`, and `This business was named in the logged answer.` or `This business was not named in the logged answer.`

## Review before sending

- [ ] The site-check JSON belongs to this business, and each gap was confirmed on the site.
- [ ] Every AI-answer entry has a saved screenshot and is current.
- [ ] The HTML prints on one page. If proof entries make it longer, shorten the logged answers without changing their meaning.
- [ ] The next step is the $497 Citation Sprint only.

Send the cover note as the email body with the PDF or Markdown snapshot attached.
