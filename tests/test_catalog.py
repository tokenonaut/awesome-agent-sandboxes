"""Exercise catalog validation and deterministic rendering with a small fixture."""

import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))

from build_catalog import outputs
from catalog_data import validate


class CatalogTests(unittest.TestCase):
    def setUp(self):
        self.row = {
            "id": "sample", "name": "Sample", "category": "Container runtimes",
            "url": "https://example.org/project", "description": "Runs containers.",
            "passing_records": "", "failing_records": "", "link_checked_on": "",
            "link_status": "unverified",
        }
        self.metadata = {
            "sample": {"host": ["Linux"], "verified_on": "2026-11-30",
                       "sources": ["https://example.org/docs"]},
        }

    def test_rejects_unreviewed_host_value_and_counter_for_new_listing(self):
        self.metadata["sample"]["host"] = ["Any operating system"]
        with self.assertRaisesRegex(ValueError, "Invalid host"):
            validate([self.row], {}, self.metadata)
        self.metadata["sample"]["host"] = ["Linux"]
        self.row["passing_records"] = "1"
        with self.assertRaisesRegex(ValueError, "Historical counters"):
            validate([self.row], {}, self.metadata)

    def test_rejects_duplicate_ids_and_unparseable_https_source(self):
        with self.assertRaisesRegex(ValueError, "Duplicate ID"):
            validate([self.row, self.row], {}, self.metadata)
        self.row["url"] = "https:///docs"
        with self.assertRaisesRegex(ValueError, "Invalid category or URL"):
            validate([self.row], {}, self.metadata)

    def test_output_is_order_independent_and_keeps_stable_anchor(self):
        other = dict(self.row, id="earlier", name="Earlier")
        validate([self.row, other], {}, self.metadata)
        first = outputs([self.row, other], self.metadata)
        self.assertEqual(first, outputs([other, self.row], self.metadata))
        self.assertIn('name="resource-sample"', first["CATALOG.md"])
        self.assertIn("CATALOG.md#resource-sample", first["pages/catalog.json"])
