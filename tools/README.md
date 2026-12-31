# tools/

All tools are Python 3 standard library only. Default use needs no API keys and costs $0. The optional live API check is paid and is not part of normal delivery.

## site_check.py

Copied unchanged from the private Front Porch Growth kit (DealPatrol/fpg-aeo-system, tools/site_check.py).

    python3 tools/site_check.py https://example.com --name "Example HVAC" --city Town
    python3 tools/site_check.py --batch sites.csv --json     # columns: name,city,url

Reads the public homepage, /robots.txt, /llms.txt and /sitemap.xml (at most 4 GET requests). Reports on-site facts only: title, meta description, LocalBusiness-type structured data, FAQ, AI-crawler blocks, llms.txt, sitemap, Maps link, tap-to-call. It never reports what an AI tool says about a business. JavaScript-built sites print a CAUTION line and need a manual check.

## gap_drafts.py

    python3 tools/site_check.py --batch sites.csv --json > /tmp/checks.json
    python3 tools/gap_drafts.py /tmp/checks.json > /tmp/drafts.md

Turns checker output into one email draft and one text draft per site. Each draft quotes at most two on-site gaps the checker found, offers a free one-page check, and includes no prices, guarantees or AI-visibility claims. Text drafts end with "Reply STOP and I won't text again." Sites that failed to load, look JavaScript-built, or have no gaps are skipped with a reason.

Output files contain business names. Keep them off this public repo.

## test_gap_drafts.py

    python3 tools/test_gap_drafts.py

Seven offline tests: gap priority, STOP line, banned claims, JavaScript sites, failed loads, no-gap sites, draft labeling.

## audit_snapshot.py

    python3 tools/audit_snapshot.py --name "Example" --trade HVAC --city Town --state AL \
      --url https://example.com --site-check /tmp/check.json \
      --out-dir /workspace/never-miss-a-job/daily/YYYY-MM-DD-snapshots --slug example

Writes a one-page Markdown snapshot and printable HTML. Offline by default. It refuses to write inside this public repo. See [delivery/SNAPSHOT-TEMPLATE.md](../delivery/SNAPSHOT-TEMPLATE.md).

    python3 tools/test_audit_snapshot.py

Run both test files before opening a pull request.
