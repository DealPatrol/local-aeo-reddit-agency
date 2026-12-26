#!/usr/bin/env python3
"""Offline tests for gap_drafts.py. Run: python3 tools/test_gap_drafts.py"""
import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gap_drafts as gd  # noqa: E402

GAPS = {
    "name": "Sample Heating",
    "city": "Sampletown",
    "url": "https://example.com",
    "status": 200,
    "findings": [
        "No meta description.",
        "No LocalBusiness-type structured data (JSON-LD) found on the homepage.",
        "No tap-to-call (tel:) link found on the homepage.",
    ],
}


class GapDraftTests(unittest.TestCase):
    def test_uses_top_two_gaps_in_priority_order(self):
        d = gd.drafts_for(GAPS)
        self.assertEqual(len(d["gaps_used"]), 2)
        self.assertIn("structured data", d["gaps_used"][0])
        self.assertIn("meta description", d["gaps_used"][1])
        self.assertIn("Sampletown", d["email_draft"])

    def test_text_ends_with_stop_line(self):
        d = gd.drafts_for(GAPS)
        self.assertTrue(d["text_draft"].endswith("Reply STOP and I won't text again."))

    def test_no_banned_claims(self):
        d = gd.drafts_for(GAPS)
        blob = (d["email_draft"] + d["text_draft"]).lower()
        for banned in ["chatgpt", "guarantee", "text-back", "text back", "$497", "$1,997", "ranked", "#1"]:
            self.assertNotIn(banned, blob)

    def test_skips_javascript_sites(self):
        r = dict(GAPS, js_rendered=True)
        self.assertIn("JavaScript", gd.drafts_for(r)["skipped"])

    def test_skips_failed_loads(self):
        r = dict(GAPS, status=0)
        self.assertIn("did not load", gd.drafts_for(r)["skipped"])

    def test_skips_sites_without_gaps(self):
        r = dict(GAPS, findings=[])
        self.assertIn("no clear", gd.drafts_for(r)["skipped"])

    def test_render_marks_drafts(self):
        md = gd.render([GAPS, dict(GAPS, name="Broken Co", status=503)])
        self.assertIn("DRAFTS ONLY", md)
        self.assertIn("Skipped: site did not load (HTTP 503)", md)


if __name__ == "__main__":
    unittest.main(verbosity=2)
