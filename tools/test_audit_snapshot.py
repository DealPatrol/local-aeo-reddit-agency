#!/usr/bin/env python3
"""Offline tests for audit_snapshot.py. Run: python3 tools/test_audit_snapshot.py"""
import io
from pathlib import Path
import json
import os
import sys
import tempfile
import unittest
import urllib.request
from unittest import mock

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import audit_snapshot as snap  # noqa: E402

SAMPLE = {
    "name": "Sample Heating",
    "city": "Sampletown",
    "url": "https://example.com",
    "status": 200,
    "findings": [
        "Homepage title does not mention Sampletown: 'Sample Heating and Cooling'.",
        "No meta description.",
        "No LocalBusiness-type structured data (JSON-LD) found on the homepage.",
        "No FAQ section or FAQPage markup on the homepage.",
        "No /llms.txt file.",
        "No Google Maps / Google Business Profile link on the homepage.",
        "No tap-to-call (tel:) link found on the homepage.",
    ],
    "good": ["robots.txt does not block the major AI crawlers."],
}

BANNED_PHRASES = [
    "guarantee",
    "guaranteed",
    "or your money back",
    "cited or free",
    "recommended or",
    "we will get you cited",
    "ranked #1",
]
BANNED_PRICES = ["$79", "$99", "$149", "$59"]


def run_cli(extra, env=None, post=None):
    with tempfile.TemporaryDirectory() as tmp:
        check_path = os.path.join(tmp, "check.json")
        with open(check_path, "w", encoding="utf-8") as f:
            json.dump(SAMPLE, f)
        out_dir = os.path.join(tmp, "out")
        argv = [
            "--name", "Sample Heating",
            "--trade", "HVAC",
            "--city", "Sampletown",
            "--state", "AL",
            "--url", "https://example.com",
            "--site-check", check_path,
            "--checked-on", "2026-12-23",
            "--prepared-on", "2026-12-27",
            "--out-dir", out_dir,
            "--slug", "sample-heating",
        ] + extra
        env = {} if env is None else env
        with mock.patch.dict(os.environ, env, clear=False):
            # Make sure a leftover key cannot cause a surprise live call in tests
            # unless the test itself sets one.
            if "XAI_API_KEY" not in env:
                os.environ.pop("XAI_API_KEY", None)
            code = snap.main(argv, post=post)
        md = html = ""
        md_path = os.path.join(out_dir, "sample-heating.md")
        html_path = os.path.join(out_dir, "sample-heating.html")
        if os.path.exists(md_path):
            md = Path(md_path).read_text(encoding="utf-8")
        if os.path.exists(html_path):
            html = Path(html_path).read_text(encoding="utf-8")
        return code, md, html


class AuditSnapshotTests(unittest.TestCase):
    def test_markdown_and_html_include_required_sections(self):
        code, md, page = run_cli([])
        self.assertEqual(code, 0)
        for blob in (md, page):
            self.assertIn("1-Page Local AI Visibility &amp; Website Audit Snapshot" if blob is page else "1-Page Local AI Visibility & Website Audit Snapshot", blob)
            self.assertIn("Sample Heating", blob)
            self.assertIn("Verified on-site gaps", blob)
            self.assertIn("No meta description.", blob)
            self.assertIn("3 fixes any shop can make right away", blob)
            self.assertIn("Dated AI-answer proof log", blob)
            self.assertIn("$497", blob)
            self.assertIn("credited to month 1 if you upgrade within 30 days", blob)
            self.assertIn(snap.CITATION_SPRINT_URL, blob)
            self.assertNotIn("$89/mo", blob)
            self.assertNotIn("PorchPost", blob)
            self.assertIn("2026-12-23", blob)
            self.assertIn("2026-12-27", blob)
        self.assertIn("<!DOCTYPE html>", page)
        self.assertIn("@media print", page)
        self.assertIn("1. ", md)
        self.assertIn("2. ", md)
        self.assertIn("3. ", md)

    def test_dry_run_proof_log_says_not_run(self):
        code, md, page = run_cli([])
        self.assertEqual(code, 0)
        self.assertIn(snap.PROOF_EMPTY, md)
        self.assertIn(snap.PROOF_EMPTY, page)

    def test_manual_proof_log_is_rendered_with_timestamp(self):
        with tempfile.TemporaryDirectory() as tmp:
            proof_path = os.path.join(tmp, "proof.json")
            with open(proof_path, "w", encoding="utf-8") as f:
                json.dump([{
                    "timestamp": "2026-12-27T08:15:00-06:00",
                    "engine": "manual log",
                    "question": "best HVAC in Sampletown AL",
                    "answer": "Several local shops were named.",
                    "mentioned": False,
                }], f)
            code, md, page = run_cli(["--proof-log", proof_path])
        self.assertEqual(code, 0)
        for blob in (md, page):
            self.assertIn("2026-12-27T08:15:00-06:00", blob)
            self.assertIn("best HVAC in Sampletown AL", blob)
            self.assertNotIn(snap.PROOF_EMPTY, blob)
            self.assertIn("was not named", blob)

    def test_default_makes_no_network_call_even_if_key_is_set(self):
        def boom(*args, **kwargs):
            raise AssertionError("network call attempted")
        with mock.patch.object(urllib.request, "urlopen", side_effect=boom):
            code, md, page = run_cli([], env={"XAI_API_KEY": "test-key-not-real"})
        self.assertEqual(code, 0)
        self.assertIn(snap.PROOF_EMPTY, md)
        self.assertTrue(page)

    def test_live_flag_without_key_does_not_call_network(self):
        def boom(*args, **kwargs):
            raise AssertionError("network call attempted")
        with mock.patch.object(urllib.request, "urlopen", side_effect=boom):
            code, md, page = run_cli(["--live-xai"], env={})
        self.assertEqual(code, 2)
        self.assertEqual(md, "")
        self.assertEqual(page, "")

    def test_live_flag_uses_injected_post_only_when_requested(self):
        calls = []
        def fake_post(url, body, headers):
            calls.append(url)
            return json.dumps({"choices": [{"message": {"content": "Sample Heating is one local option."}}]})
        code, md, page = run_cli(["--live-xai"], env={"XAI_API_KEY": "test-key-not-real"}, post=fake_post)
        self.assertEqual(code, 0)
        self.assertEqual(calls, [snap.XAI_URL])
        self.assertIn("Sample Heating is one local option.", md)
        self.assertIn("xAI", page)
        self.assertNotIn("test-key-not-real", md)
        self.assertNotIn("test-key-not-real", page)

    def test_boolean_site_check_fields(self):
        row = {
            "title_mentions_city": False,
            "meta_description": False,
            "local_business_jsonld": True,
            "faq_section": False,
            "llms_txt": True,
            "google_maps_link": False,
            "tel_link": True,
        }
        gaps, oks, notes = snap.analyze(row, "Sampletown")
        keys = [g["key"] for g in gaps]
        self.assertEqual(keys, ["title_mentions_city", "meta_description", "faq_section", "google_maps_link"])
        self.assertTrue(any("structured data" in ok.lower() or "local business jsonld" in ok.lower() for ok in oks))

    def test_html_escapes_business_name(self):
        s = snap.build_snapshot(
            {"name": "<script>alert(1)</script>", "trade": "HVAC", "city": "Sampletown", "state": "AL", "url": "https://example.com"},
            SAMPLE,
            [],
            "2026-12-27",
            "2026-12-23",
        )
        page = snap.render_html(s)
        self.assertNotIn("<script>alert(1)</script>", page)
        self.assertIn("&lt;script&gt;alert(1)&lt;/script&gt;", page)

    def test_no_outcome_promise_or_banned_price(self):
        code, md, page = run_cli([])
        self.assertEqual(code, 0)
        blob = (md + "\n" + page).lower()
        for phrase in BANNED_PHRASES:
            self.assertNotIn(phrase, blob)
        for price in BANNED_PRICES:
            self.assertNotIn(price.lower(), blob)
        self.assertNotIn("missed-call", blob)
        self.assertNotIn("text-back", blob)

    def test_three_fixes_when_few_gaps(self):
        row = {"findings": ["No FAQ section or FAQPage markup on the homepage."], "good": []}
        gaps, _, _ = snap.analyze(row, "Sampletown")
        fixes = snap.three_fixes(gaps, "Sampletown")
        self.assertEqual(len(fixes), 3)
        self.assertIn("FAQ", fixes[0])


    def test_refuses_output_inside_public_repo(self):
        repo = Path(__file__).resolve().parent.parent
        with self.assertRaises(SystemExit):
            snap.write_outputs({}, str(repo), "sample")

    def test_template_matches_generated_snapshot(self):
        template = (Path(__file__).resolve().parent.parent / "delivery" / "SNAPSHOT-TEMPLATE.md").read_text(encoding="utf-8")
        code, md, page = run_cli([])
        for line in md.splitlines():
            if line.startswith("#"):
                self.assertIn(line, template)
        self.assertIn(snap.PROOF_EMPTY, template)
        self.assertIn(snap.CITATION_SPRINT_URL, template)


if __name__ == "__main__":
    unittest.main(verbosity=2)
