#!/usr/bin/env python3
"""site_check.py - free on-site AI-readiness check for a local service business.

Stdlib only, no API keys, $0. Makes at most 4 plain GET requests per site
(homepage, /robots.txt, /llms.txt, /sitemap.xml) with a polite User-Agent.

It checks ONLY what is on the public website. It does NOT report what ChatGPT,
Google AI or Perplexity say about the business. That needs the real-tool
screenshots described in delivery/README.md. Use this output as the "on-site" half of
the Free AI Visibility Snapshot, never as proof of AI rankings or lead gains.

Usage:
  python3 tools/site_check.py https://example.com [--name "Biz Name"] [--city Cullman] [--json]
  python3 tools/site_check.py --batch sites.csv        # columns: name,city,url
"""
import argparse, csv, html as htmllib, json, re, sys, urllib.request, urllib.error, urllib.parse

UA = "FrontPorchGrowthSiteCheck/1.0 (+https://frontporchgrowth.com; one-time public page read)"
AI_BOTS = ["GPTBot", "ChatGPT-User", "OAI-SearchBot", "ClaudeBot", "PerplexityBot", "Google-Extended", "CCBot"]


def get(url, timeout=12):
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "text/html,text/plain,*/*"})
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r:
            body = r.read(600_000).decode(r.headers.get_content_charset() or "utf-8", "replace")
            return r.status, r.geturl(), body
    except urllib.error.HTTPError as e:
        return e.code, url, ""
    except Exception as e:  # DNS, timeout, TLS
        return 0, url, "ERR " + type(e).__name__


def robots_blocks(text):
    """Return AI bots that are disallowed from / (simple parser, good enough for a first pass)."""
    blocked, groups, cur = set(), [], None
    for raw in text.splitlines():
        line = raw.split("#", 1)[0].strip()
        if ":" not in line:
            continue
        k, v = [x.strip() for x in line.split(":", 1)]
        k = k.lower()
        if k == "user-agent":
            if cur is None or cur["rules"]:
                cur = {"agents": [], "rules": []}
                groups.append(cur)
            cur["agents"].append(v.lower())
        elif k in ("disallow", "allow") and cur is not None:
            cur["rules"].append((k, v))
    for bot in AI_BOTS:
        for g in groups:
            if bot.lower() in g["agents"] or "*" in g["agents"]:
                if any(k == "disallow" and v == "/" for k, v in g["rules"]) and not any(k == "allow" and v == "/" for k, v in g["rules"]):
                    if bot.lower() in g["agents"] or bot not in blocked:
                        blocked.add(bot)
    return sorted(blocked)


def jsonld_types(html):
    types = set()
    for m in re.finditer(r'<script[^>]+type=["\']application/ld\+json["\'][^>]*>(.*?)</script>', html, re.S | re.I):
        try:
            data = json.loads(m.group(1).strip())
        except Exception:
            continue
        stack = [data]
        while stack:
            x = stack.pop()
            if isinstance(x, list):
                stack.extend(x)
            elif isinstance(x, dict):
                t = x.get("@type")
                if isinstance(t, str):
                    types.add(t)
                elif isinstance(t, list):
                    types.update(str(i) for i in t)
                stack.extend(v for v in x.values() if isinstance(v, (dict, list)))
    return sorted(types)


def check(url, name="", city=""):
    if not re.match(r"^https?://", url):
        url = "https://" + url
    base = "{0.scheme}://{0.netloc}".format(urllib.parse.urlparse(url))
    out = {"name": name, "city": city, "url": url, "findings": [], "good": []}
    status, final, html = get(url)
    out["status"] = status
    if status != 200:
        out["findings"].append("Homepage did not load cleanly (HTTP %s)." % status)
        return out
    out["https"] = final.startswith("https://")
    if not out["https"]:
        out["findings"].append("Site is not served over HTTPS.")
    title = re.search(r"<title[^>]*>(.*?)</title>", html, re.S | re.I)
    title = htmllib.unescape(re.sub(r"\s+", " ", title.group(1))).strip() if title else ""
    desc = re.search(r'<meta[^>]+name=["\']description["\'][^>]+content=["\'](.*?)["\']', html, re.S | re.I)
    desc = desc.group(1).strip() if desc else ""
    h1s = re.findall(r"<h1[^>]*>(.*?)</h1>", html, re.S | re.I)
    out.update(title=title, meta_description=desc[:160], h1_count=len(h1s))
    if not title and not h1s:
        out["findings"].append("CAUTION: homepage HTML has no title or H1, so it is probably built with JavaScript (Wix, Squarespace, etc.). This tool cannot read it reliably. Check this site by hand.")
        out["js_rendered"] = True
        return out
    text = re.sub(r"<script.*?</script>|<style.*?</style>|<[^>]+>", " ", html, flags=re.S | re.I).lower()
    if not title:
        out["findings"].append("No page title tag.")
    elif city and city.lower() not in title.lower():
        out["findings"].append("Homepage title does not mention %s: '%s'." % (city, title[:80]))
    if not desc:
        out["findings"].append("No meta description.")
    types = jsonld_types(html)
    out["schema_types"] = types
    local = [t for t in types if t in ("LocalBusiness", "Plumber", "HVACBusiness", "Electrician", "RoofingContractor", "HomeAndConstructionBusiness", "GeneralContractor", "ProfessionalService", "Locksmith", "PestControl", "AutoRepair")]
    if not local:
        out["findings"].append("No LocalBusiness-type structured data (JSON-LD) found on the homepage.")
    else:
        out["good"].append("Has structured data: " + ", ".join(local))
    if "FAQPage" not in types and not re.search(r"\bfaq|frequently asked", text):
        out["findings"].append("No FAQ section or FAQPage markup on the homepage.")
    if city and text.count(city.lower()) < 2:
        out["findings"].append("Homepage mentions %s fewer than 2 times." % city)
    rs, _, rt = get(base + "/robots.txt")
    out["robots_status"] = rs
    if rs == 200:
        b = robots_blocks(rt)
        out["ai_bots_blocked"] = b
        if b:
            out["findings"].append("robots.txt blocks AI crawlers: " + ", ".join(b) + ".")
        else:
            out["good"].append("robots.txt does not block the major AI crawlers.")
    ls, _, lt = get(base + "/llms.txt")
    out["llms_txt"] = ls == 200 and "<html" not in lt[:200].lower()
    if not out["llms_txt"]:
        out["findings"].append("No /llms.txt file.")
    ss, _, _ = get(base + "/sitemap.xml")
    out["sitemap"] = ss == 200
    if ss != 200:
        out["findings"].append("No /sitemap.xml at the default path.")
    if not re.search(r"google\.com/maps|maps\.app\.goo\.gl|g\.page|goo\.gl/maps", html, re.I):
        out["findings"].append("No Google Maps / Google Business Profile link on the homepage.")
    if not re.search(r"tel:", html, re.I):
        out["findings"].append("No tap-to-call (tel:) link found on the homepage.")
    return out


def md(r):
    lines = ["### %s%s" % (r["name"] or r["url"], (" (%s)" % r["city"]) if r["city"] else ""), "- URL: %s | HTTP %s" % (r["url"], r["status"])]
    for g in r.get("good", []):
        lines.append("- OK: " + g)
    for f in r["findings"]:
        lines.append("- GAP: " + f)
    return "\n".join(lines)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("url", nargs="?")
    ap.add_argument("--name", default="")
    ap.add_argument("--city", default="")
    ap.add_argument("--batch")
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args()
    jobs = []
    if a.batch:
        for row in csv.DictReader(open(a.batch)):
            jobs.append((row.get("url", ""), row.get("name", ""), row.get("city", "")))
    elif a.url:
        jobs.append((a.url, a.name, a.city))
    else:
        ap.error("give a URL or --batch")
    res = [check(u, n, c) for u, n, c in jobs if u]
    print(json.dumps(res, indent=2) if a.json else "\n\n".join(md(r) for r in res))


if __name__ == "__main__":
    main()
