#!/usr/bin/env python3
"""audit_snapshot.py - 1-page Local AI Visibility & Website Audit Snapshot.

Stdlib only. $0 by default. Never sends email, text, or any message.

Builds a client-ready Markdown file and a standalone printable HTML file from:
  * business name, trade, city/state, website URL
  * a verified site_check.py result (JSON object, a list of results, or a dict
    of boolean site_check fields)
  * optional timestamped AI-answer proof-log entries (manual JSON)

The AI-answer proof log is dry-run by default. A live xAI call happens ONLY
when --live-xai is passed AND XAI_API_KEY is set. Nothing calls the network
unless that flag is present.

Wording rules built in:
  * On-site facts only, unless a proof-log entry was actually supplied.
  * Process, deliverables, and schedule only. No outcome promises.
  * Next step uses the approved Citation Sprint ($497) only.

Usage:
  python3 tools/audit_snapshot.py \\
    --name "Sample Heating" --trade HVAC --city Sampletown --state AL \\
    --url https://example.com --site-check check.json \\
    --checked-on 2026-12-23 --prepared-on 2026-12-27 \\
    --out-dir /workspace/never-miss-a-job/daily/YYYY-MM-DD-snapshots --slug sample-heating

  python3 tools/site_check.py https://example.com --name "Sample Heating" --city Sampletown --json \\
    | python3 tools/audit_snapshot.py --name "Sample Heating" --trade HVAC \\
        --city Sampletown --state AL --url https://example.com --site-check - \\
        --out-dir /workspace/never-miss-a-job/daily/YYYY-MM-DD-snapshots
"""
from __future__ import annotations

import argparse
import html
import json
import os
import re
import sys
import urllib.error
import urllib.request
from datetime import date

CITATION_SPRINT_URL = "https://buy.stripe.com/00wfZj2Vg68l05Hbus0Ba0k"
PROOF_EMPTY = "Not checked yet. No claim is made about what an AI search tool says."
XAI_URL = "https://api.x.ai/v1/chat/completions"

# site_check finding text -> stable field key, gap sentence, plain-English fix.
CHECKS = [
    {
        "key": "title_mentions_city",
        "gap_needles": ("title does not mention", "No page title tag"),
        "ok_needles": (),
        "gap": "Homepage title does not mention {city}.",
        "fix": "Put {city} in the homepage title, next to the business name and the main service.",
    },
    {
        "key": "meta_description",
        "gap_needles": ("No meta description",),
        "ok_needles": (),
        "gap": "No meta description.",
        "fix": "Add a one- or two-sentence meta description that names the trade, {city}, and how to call.",
    },
    {
        "key": "local_business_jsonld",
        "gap_needles": ("No LocalBusiness-type structured data",),
        "ok_needles": ("Has structured data",),
        "gap": "No LocalBusiness-type structured data (JSON-LD) found on the homepage.",
        "fix": "Add LocalBusiness structured data (JSON-LD) with the business name, phone, address or service area, and website.",
    },
    {
        "key": "faq_section",
        "gap_needles": ("No FAQ section",),
        "ok_needles": (),
        "gap": "No FAQ section or FAQPage markup on the homepage.",
        "fix": "Add a short FAQ on the homepage that answers the questions customers ask before they call.",
    },
    {
        "key": "llms_txt",
        "gap_needles": ("No /llms.txt",),
        "ok_needles": (),
        "gap": "No /llms.txt file.",
        "fix": "Publish a plain /llms.txt file that states the business name, trade, city, and main pages.",
    },
    {
        "key": "google_maps_link",
        "gap_needles": ("No Google Maps",),
        "ok_needles": (),
        "gap": "No Google Maps / Google Business Profile link on the homepage.",
        "fix": "Link the homepage to the Google Maps listing for the business.",
    },
    {
        "key": "tel_link",
        "gap_needles": ("No tap-to-call",),
        "ok_needles": (),
        "gap": "No tap-to-call (tel:) link found on the homepage.",
        "fix": "Make the phone number on the homepage a tap-to-call (tel:) link.",
    },
]

# Used only to fill out three fixes when fewer than three verified gaps exist.
# These are general upkeep steps, not claims that a gap was found.
GENERAL_FIXES = [
    "Keep the business name, phone number, and city written the same way on the homepage and on the Google listing.",
    "List the towns you serve in plain text on the homepage, including {city}.",
    "Keep a clear phone number and the services you offer visible on the homepage.",
]

BOOL_ALIASES = {
    "title_mentions_city": ("title_mentions_city", "title mentions city"),
    "meta_description": ("meta_description", "has_meta_description"),
    "local_business_jsonld": ("local_business_jsonld", "LocalBusiness JSON-LD", "localbusiness_jsonld"),
    "faq_section": ("faq_section", "FAQ section", "has_faq"),
    "llms_txt": ("llms_txt", "/llms.txt", "has_llms_txt"),
    "google_maps_link": ("google_maps_link", "Google Maps link", "has_google_maps_link"),
    "tel_link": ("tel_link", "tel:", "has_tel_link"),
}


def _read_json(path):
    if path == "-":
        return json.loads(sys.stdin.read())
    with open(path, encoding="utf-8") as f:
        return json.loads(f.read())


def _as_list(data):
    if isinstance(data, list):
        return data
    if isinstance(data, dict):
        if isinstance(data.get("results"), list):
            return data["results"]
        return [data]
    raise ValueError("site-check JSON must be an object or a list of objects")


def select_check(data, name="", url=""):
    rows = _as_list(data)
    if len(rows) == 1:
        return rows[0]
    name_l = (name or "").strip().lower()
    url_l = (url or "").strip().lower().rstrip("/")
    for row in rows:
        if name_l and str(row.get("name", "")).strip().lower() == name_l:
            return row
    for row in rows:
        if url_l and str(row.get("url", "")).strip().lower().rstrip("/") == url_l:
            return row
    raise ValueError("site-check JSON has several businesses; pass --name or --url that matches one of them")


def _boolish(value):
    if isinstance(value, bool):
        return value
    if isinstance(value, (int, float)) and value in (0, 1):
        return bool(value)
    if isinstance(value, str):
        v = value.strip().lower()
        if v in ("true", "yes", "1", "present", "ok"):
            return True
        if v in ("false", "no", "0", "missing", "gap"):
            return False
    return None


def _lookup_bool(row, key):
    for alias in BOOL_ALIASES[key]:
        if alias in row:
            parsed = _boolish(row[alias])
            if parsed is not None:
                return parsed
    return None


def analyze(row, city):
    """Return (gaps, oks, notes) using only facts present in the site-check record."""
    findings = [str(x) for x in row.get("findings", []) or []]
    good = [str(x) for x in row.get("good", []) or []]
    gaps, oks, notes = [], [], []
    city = city or str(row.get("city") or "your city")

    for spec in CHECKS:
        gap_hit = any(any(n in f for n in spec["gap_needles"]) for f in findings)
        ok_hit = any(any(n in g for n in spec["ok_needles"]) for g in good) if spec["ok_needles"] else False
        flag = _lookup_bool(row, spec["key"])
        if gap_hit or flag is False:
            # Prefer the checker's own sentence when it exists, so the snapshot
            # quotes the verified wording.
            quoted = next((f for f in findings if any(n in f for n in spec["gap_needles"])), None)
            gaps.append({
                "key": spec["key"],
                "text": quoted or spec["gap"].format(city=city),
                "fix": spec["fix"].format(city=city),
            })
        elif ok_hit or flag is True:
            quoted_ok = next((g for g in good if any(n in g for n in spec["ok_needles"])), None)
            oks.append(quoted_ok or ("Present: " + spec["key"].replace("_", " ")))

    # Keep other verified checker lines that are not one of the seven fields,
    # but do not invent anything.
    known_gap_needles = tuple(n for spec in CHECKS for n in spec["gap_needles"])
    for f in findings:
        if not any(n in f for n in known_gap_needles):
            notes.append(f)
    known_ok_needles = tuple(n for spec in CHECKS for n in spec["ok_needles"])
    for g in good:
        if not any(n in g for n in known_ok_needles):
            oks.append(g)
    return gaps, oks, notes


def three_fixes(gaps, city):
    fixes = []
    for g in gaps:
        if g["fix"] not in fixes:
            fixes.append(g["fix"])
        if len(fixes) == 3:
            return fixes
    for item in GENERAL_FIXES:
        text = item.format(city=city or "your city")
        if text not in fixes:
            fixes.append(text)
        if len(fixes) == 3:
            break
    return fixes


def normalize_proof(entries):
    if not entries:
        return []
    if isinstance(entries, dict):
        entries = entries.get("entries") or entries.get("proof_log") or [entries]
    out = []
    for item in entries:
        if not isinstance(item, dict):
            continue
        out.append({
            "timestamp": str(item.get("timestamp") or item.get("checked_at") or "").strip(),
            "engine": str(item.get("engine") or item.get("source") or "manual log").strip(),
            "question": str(item.get("question") or item.get("prompt") or "").strip(),
            "answer": str(item.get("answer") or item.get("response") or "").strip(),
            "mentioned": item.get("mentioned"),
        })
    return out


def live_xai_proof(name, trade, city, state, api_key, post=None):
    """Call xAI once. Caller must already have required --live-xai and a key."""
    question = "Who are the best %s companies in %s, %s?" % (trade or "local service", city, state)
    payload = {
        "model": "grok-4",
        "messages": [
            {"role": "system", "content": "Answer the local business question briefly. Name businesses only if you would name them. Do not invent contact details."},
            {"role": "user", "content": question},
        ],
        "temperature": 0,
    }
    body = json.dumps(payload).encode("utf-8")
    headers = {"Content-Type": "application/json", "Authorization": "Bearer " + api_key}
    if post is None:
        req = urllib.request.Request(XAI_URL, data=body, headers=headers, method="POST")
        with urllib.request.urlopen(req, timeout=60) as resp:
            raw = resp.read().decode("utf-8", "replace")
    else:
        raw = post(XAI_URL, body, headers)
    data = json.loads(raw)
    answer = data["choices"][0]["message"]["content"]
    mentioned = name.lower() in answer.lower() if name else None
    from datetime import datetime, timezone
    stamp = datetime.now(timezone.utc).astimezone().isoformat(timespec="seconds")
    return [{
        "timestamp": stamp,
        "engine": "xAI (substitute AI search tool)",
        "question": question,
        "answer": answer.strip(),
        "mentioned": mentioned,
    }]


def build_snapshot(meta, row, proof_entries, prepared_on, checked_on):
    city = meta["city"]
    gaps, oks, notes = analyze(row, city)
    fixes = three_fixes(gaps, city)
    proof = normalize_proof(proof_entries)
    place = ", ".join(p for p in (city, meta.get("state") or "") if p)
    return {
        "name": meta["name"],
        "trade": meta.get("trade") or "",
        "place": place,
        "city": city,
        "url": meta.get("url") or row.get("url") or "",
        "prepared_on": prepared_on,
        "checked_on": checked_on,
        "gaps": gaps,
        "oks": oks,
        "notes": notes,
        "fixes": fixes,
        "proof": proof,
    }


def render_markdown(s):
    lines = [
        "# 1-Page Local AI Visibility & Website Audit Snapshot",
        "",
        "**%s**  " % s["name"],
    ]
    bits = [b for b in (s["trade"], s["place"]) if b]
    if bits:
        lines.append("%s  " % " · ".join(bits))
    if s["url"]:
        lines.append("%s  " % s["url"])
    lines.append("Prepared %s. On-site check recorded %s." % (s["prepared_on"], s["checked_on"]))
    lines += ["", "## Verified on-site gaps", ""]
    lines.append("These are facts from the public homepage check. They do not say what ChatGPT, Google AI, or Perplexity answer.")
    lines.append("")
    if s["gaps"]:
        for g in s["gaps"]:
            lines.append("- %s" % g["text"])
    else:
        lines.append("- No gaps from the checked homepage fields were recorded.")
    if s["oks"]:
        lines += ["", "Also recorded on that check:", ""]
        for ok in s["oks"]:
            lines.append("- %s" % ok)
    if s["notes"]:
        lines += ["", "Other recorded notes:", ""]
        for n in s["notes"]:
            lines.append("- %s" % n)
    lines += ["", "## 3 fixes any shop can make right away", ""]
    for i, fix in enumerate(s["fixes"], 1):
        lines.append("%d. %s" % (i, fix))
    lines += ["", "## Dated AI-answer proof log", ""]
    if not s["proof"]:
        lines.append(PROOF_EMPTY)
    else:
        for p in s["proof"]:
            stamp = p["timestamp"] or "timestamp not recorded"
            lines.append("- **%s** · %s" % (stamp, p["engine"]))
            if p["question"]:
                lines.append("  - Question: %s" % p["question"])
            if p["answer"]:
                lines.append("  - Answer logged: %s" % p["answer"])
            if p["mentioned"] is True:
                lines.append("  - This business was named in the logged answer.")
            elif p["mentioned"] is False:
                lines.append("  - This business was not named in the logged answer.")
    lines += [
        "",
        "## Next step",
        "",
        "If you want these on-site items handled for you, the Citation Sprint is $497 one-time. It is credited to month 1 if you upgrade within 30 days. It is delivered within 10 business days, or the $497 is refunded.",
        "",
        "Citation Sprint: %s" % CITATION_SPRINT_URL,
        "",
        "This snapshot covers the website check and any dated proof-log entries above. It does not promise what an AI tool will say, or any ranking, lead, or call result.",
        "",
    ]
    return "\n".join(lines)


def _esc(value):
    return html.escape(str(value), quote=True)


def render_html(s):
    def li(items):
        return "\n".join("<li>%s</li>" % _esc(x) for x in items)

    gap_html = li([g["text"] for g in s["gaps"]]) if s["gaps"] else "<li>No gaps from the checked homepage fields were recorded.</li>"
    ok_block = ""
    if s["oks"]:
        ok_block = "<p class=\"sub\">Also recorded on that check:</p><ul>%s</ul>" % li(s["oks"])
    note_block = ""
    if s["notes"]:
        note_block = "<p class=\"sub\">Other recorded notes:</p><ul>%s</ul>" % li(s["notes"])
    fixes = "\n".join("<li>%s</li>" % _esc(x) for x in s["fixes"])
    if not s["proof"]:
        proof_html = "<p class=\"empty\">%s</p>" % _esc(PROOF_EMPTY)
    else:
        chunks = []
        for p in s["proof"]:
            stamp = p["timestamp"] or "timestamp not recorded"
            bits = ["<li><strong>%s</strong> · %s" % (_esc(stamp), _esc(p["engine"]))]
            if p["question"]:
                bits.append("<div>Question: %s</div>" % _esc(p["question"]))
            if p["answer"]:
                bits.append("<div>Answer logged: %s</div>" % _esc(p["answer"]))
            if p["mentioned"] is True:
                bits.append("<div>This business was named in the logged answer.</div>")
            elif p["mentioned"] is False:
                bits.append("<div>This business was not named in the logged answer.</div>")
            bits.append("</li>")
            chunks.append("".join(bits))
        proof_html = "<ul>%s</ul>" % "\n".join(chunks)

    meta_line = " · ".join(_esc(b) for b in (s["trade"], s["place"]) if b)
    url_line = '<p class="url"><a href="%s">%s</a></p>' % (_esc(s["url"]), _esc(s["url"])) if s["url"] else ""
    return """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>1-Page Local AI Visibility &amp; Website Audit Snapshot — %s</title>
<style>
  :root { color-scheme: light; }
  body { margin: 0; background: #f6f1e7; color: #1c1915; font: 16px/1.45 Georgia, "Times New Roman", serif; }
  main { max-width: 760px; margin: 24px auto; background: #fffdf8; border: 1px solid #e2d8c6; padding: 36px 40px 32px; }
  h1 { font-size: 26px; line-height: 1.2; margin: 0 0 8px; }
  h2 { font-size: 18px; margin: 26px 0 8px; border-bottom: 1px solid #e2d8c6; padding-bottom: 4px; }
  .kicker { letter-spacing: .08em; text-transform: uppercase; font: 12px/1.3 Arial, sans-serif; color: #7a5a32; margin: 0 0 10px; }
  .meta, .url, .dates, .sub { margin: 2px 0; }
  a { color: #6b3f16; }
  ul, ol { margin: 6px 0 0 1.2em; padding: 0; }
  li { margin: 4px 0; }
  .empty { background: #f3eadb; padding: 10px 12px; }
  .next { background: #f7f3ea; padding: 12px 14px; }
  footer { margin-top: 18px; font-size: 13px; color: #5c564c; }
  @media print {
    body { background: white; }
    main { margin: 0; border: 0; max-width: none; padding: 0; }
    a { color: inherit; text-decoration: none; }
  }
</style>
</head>
<body>
<main>
  <p class="kicker">Front Porch Growth</p>
  <h1>1-Page Local AI Visibility &amp; Website Audit Snapshot</h1>
  <p class="meta"><strong>%s</strong></p>
  <p class="meta">%s</p>
  %s
  <p class="dates">Prepared %s. On-site check recorded %s.</p>

  <h2>Verified on-site gaps</h2>
  <p>These are facts from the public homepage check. They do not say what ChatGPT, Google AI, or Perplexity answer.</p>
  <ul>%s</ul>
  %s
  %s

  <h2>3 fixes any shop can make right away</h2>
  <ol>%s</ol>

  <h2>Dated AI-answer proof log</h2>
  %s

  <h2>Next step</h2>
  <div class="next">
    <p>If you want these on-site items handled for you, the Citation Sprint is $497 one-time. It is credited to month 1 if you upgrade within 30 days. It is delivered within 10 business days, or the $497 is refunded.</p>
    <p>Citation Sprint: <a href="%s">%s</a></p>
  </div>
  <footer>This snapshot covers the website check and any dated proof-log entries above. It does not promise what an AI tool will say, or any ranking, lead, or call result.</footer>
</main>
</body>
</html>
""" % (
        _esc(s["name"]),
        _esc(s["name"]),
        meta_line,
        url_line,
        _esc(s["prepared_on"]),
        _esc(s["checked_on"]),
        gap_html,
        ok_block,
        note_block,
        fixes,
        proof_html,
        CITATION_SPRINT_URL,
        CITATION_SPRINT_URL,
    )


def slugify(value):
    s = re.sub(r"[^a-z0-9]+", "-", value.lower()).strip("-")
    return s or "snapshot"


def write_outputs(snapshot, out_dir, slug):
    from pathlib import Path
    repo = Path(__file__).resolve().parent.parent
    dest = Path(out_dir).resolve()
    if dest == repo or repo in dest.parents:
        raise SystemExit("Refusing to write a snapshot inside this public repo. Pass --out-dir with a private folder.")
    os.makedirs(out_dir, exist_ok=True)
    md_path = os.path.join(out_dir, slug + ".md")
    html_path = os.path.join(out_dir, slug + ".html")
    with open(md_path, "w", encoding="utf-8") as f:
        f.write(render_markdown(snapshot))
    with open(html_path, "w", encoding="utf-8") as f:
        f.write(render_html(snapshot))
    return md_path, html_path


def parse_args(argv):
    ap = argparse.ArgumentParser(description="Build a 1-page local AI visibility and website audit snapshot.")
    ap.add_argument("--name", required=True)
    ap.add_argument("--trade", default="")
    ap.add_argument("--city", required=True)
    ap.add_argument("--state", default="")
    ap.add_argument("--url", default="")
    ap.add_argument("--site-check", required=True, help="Path to site_check JSON, or - for stdin")
    ap.add_argument("--proof-log", default="", help="Optional manual proof-log JSON. Dry-run default.")
    ap.add_argument("--checked-on", default="", help="Date the on-site check was recorded (YYYY-MM-DD)")
    ap.add_argument("--prepared-on", default="", help="Date printed as prepared (YYYY-MM-DD). Defaults to today.")
    ap.add_argument("--out-dir", default=".")
    ap.add_argument("--slug", default="")
    ap.add_argument("--live-xai", action="store_true", help="Paid substitute check. Use only with Cole's approval. Requires XAI_API_KEY. Not evidence for named/not-named claims.")
    return ap.parse_args(argv)


def main(argv=None, post=None):
    args = parse_args(sys.argv[1:] if argv is None else argv)
    prepared = args.prepared_on or date.today().isoformat()
    checked = args.checked_on or prepared
    row = select_check(_read_json(args.site_check), args.name, args.url)
    proof = []
    if args.proof_log:
        proof = normalize_proof(_read_json(args.proof_log))

    if args.live_xai:
        key = os.environ.get("XAI_API_KEY", "")
        if not key:
            sys.stderr.write("--live-xai was passed, but XAI_API_KEY is not set. No live check was run.\n")
            return 2
        proof = list(proof) + live_xai_proof(args.name, args.trade, args.city, args.state, key, post=post)
    # Default path never reads the key for a request and never opens a network connection.

    snap = build_snapshot(
        {"name": args.name, "trade": args.trade, "city": args.city, "state": args.state, "url": args.url},
        row,
        proof,
        prepared,
        checked,
    )
    slug = args.slug or slugify(args.name)
    md_path, html_path = write_outputs(snap, args.out_dir, slug)
    sys.stdout.write(md_path + "\n" + html_path + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
