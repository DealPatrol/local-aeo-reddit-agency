#!/usr/bin/env python3
"""gap_drafts.py - turn site_check.py JSON into personalized outreach DRAFTS.

Stdlib only, no API keys, no network, $0. It never sends anything.

Input: the JSON printed by  python3 tools/site_check.py <url> --name "..." --city "..." --json
Output: for each site, a short email draft and a short text draft that quote only
on-site gaps the checker actually found. Every draft is marked DRAFT.

Rules built in:
  * Only on-site facts. Never says what ChatGPT, Google AI or Perplexity says.
  * No prices, no guarantees, no missed-call text-back claims, no case studies.
  * Text drafts end with "Reply STOP and I won't text again."
  * Sites the checker could not read (errors, JavaScript-built pages) get no draft.
  * Sites with no gaps get no draft.

Usage:
  python3 tools/site_check.py --batch sites.csv --json > checks.json
  python3 tools/gap_drafts.py checks.json > drafts.md
  python3 tools/site_check.py https://example.com --json | python3 tools/gap_drafts.py -
"""
import json
import sys

STOP_LINE = "Reply STOP and I won't text again."
SENDER = "Cole with Front Porch Growth"
MAX_GAPS = 2

# Checker findings -> plain phrases a shop owner can verify on their own site.
# Earlier entries are preferred: easier to fix and easier to verify.
PHRASES = [
    ("blocks AI crawlers", "your site's robots.txt blocks some AI search crawlers"),
    ("No LocalBusiness-type structured data", "your homepage has no local-business structured data"),
    ("title does not mention", "your homepage title doesn't mention your town"),
    ("No page title tag", "your homepage has no page title"),
    ("No meta description", "your homepage has no meta description"),
    ("No FAQ section", "your homepage has no FAQ section answering common customer questions"),
    ("No Google Maps", "your homepage doesn't link to your Google Maps listing"),
    ("No tap-to-call", "your homepage has no tap-to-call phone link"),
    ("fewer than 2 times", "your homepage barely mentions your town"),
    ("No /llms.txt", "your site has no llms.txt file"),
    ("No /sitemap.xml", "your site has no sitemap at the usual address"),
    ("not served over HTTPS", "your site isn't served over HTTPS"),
]


def pick_gaps(findings):
    picked = []
    for key, phrase in PHRASES:
        if any(key in f for f in findings) and phrase not in picked:
            picked.append(phrase)
        if len(picked) >= MAX_GAPS:
            break
    return picked


def unreadable(r):
    if r.get("js_rendered"):
        return "homepage looks JavaScript-built; check by hand before drafting"
    status = r.get("status", 0)
    if not status or status >= 400:
        return "site did not load (HTTP %s); check by hand" % status
    return None


def join_gaps(gaps):
    if len(gaps) == 1:
        return gaps[0]
    # Drop the repeated "your homepage" / "your site" subject on the second gap.
    second = gaps[1]
    for prefix in ("your homepage ", "your site's ", "your site "):
        if gaps[0].startswith(prefix) and second.startswith(prefix):
            second = second[len(prefix):]
            break
    return gaps[0] + ", and " + second


def drafts_for(r):
    name = (r.get("name") or "there").strip()
    town = (r.get("city") or "").strip()
    where = (" in %s" % town) if town else ""
    reason = unreadable(r)
    if reason:
        return {"name": name, "skipped": reason}
    gaps = pick_gaps(r.get("findings", []))
    if not gaps:
        return {"name": name, "skipped": "no clear on-site gaps found; no draft"}
    g = join_gaps(gaps)
    email = (
        "Subject: Quick note about the %s website\n\n"
        "Hi %s team,\n\n"
        "I looked at your website%s and noticed %s. "
        "These are small on-site details that help search tools understand who you are and where you work.\n\n"
        "I can send you a free one-page check of what I found, with screenshots. Want it?\n\n"
        "%s"
    ) % (name, name, where, g, SENDER)
    text = (
        "Hi, this is %s. I looked at the %s website and noticed %s. "
        "Want a free one-page check with screenshots? %s"
    ) % (SENDER, name, g, STOP_LINE)
    return {"name": name, "gaps_used": gaps, "email_draft": email, "text_draft": text}


def render(results):
    out = ["# Outreach drafts (DRAFTS ONLY - nothing is sent by this tool)", "",
           "Each draft quotes only on-site gaps found by tools/site_check.py. Review every draft before sending. "
           "Limit cold texts to one text plus one follow-up per business.", ""]
    for r in results:
        d = drafts_for(r)
        out.append("## %s" % d["name"])
        out.append("")
        if "skipped" in d:
            out.append("- Skipped: %s" % d["skipped"])
            out.append("")
            continue
        out.append("Gaps used: " + "; ".join(d["gaps_used"]))
        out.append("")
        out.append("**Email draft**")
        out.append("")
        out.append("```")
        out.append(d["email_draft"])
        out.append("```")
        out.append("")
        out.append("**Text draft**")
        out.append("")
        out.append("```")
        out.append(d["text_draft"])
        out.append("```")
        out.append("")
    return "\n".join(out)


def main(argv):
    if len(argv) != 2:
        sys.exit(__doc__)
    raw = sys.stdin.read() if argv[1] == "-" else open(argv[1], encoding="utf-8").read()
    data = json.loads(raw)
    if isinstance(data, dict):
        data = [data]
    sys.stdout.write(render(data) + "\n")


if __name__ == "__main__":
    main(sys.argv)
