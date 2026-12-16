"""Offline checks for the production comment widget configuration."""

import json
import unittest
from pathlib import Path


def reject_duplicate_keys(pairs):
    settings = {}
    for key, value in pairs:
        if key in settings:
            raise ValueError(f"Duplicate giscus setting: {key}")
        settings[key] = value
    return settings


class GiscusConfigTests(unittest.TestCase):
    def setUp(self):
        config = Path(__file__).with_name("giscus.json")
        self.settings = json.loads(
            config.read_text(encoding="utf-8"),
            object_pairs_hook=reject_duplicate_keys,
        )
        self.assertIsInstance(self.settings, dict)

    def test_only_production_origin(self):
        self.assertEqual(self.settings.get("origins"), ["https://junogarden.com"])
        self.assertEqual(self.settings.get("originsRegex", []), [])

    def test_known_option_names_only(self):
        known = {"origins", "originsRegex", "defaultCommentOrder"}
        self.assertFalse(self.settings.keys() - known)

    def test_optional_comment_order(self):
        self.assertIn(self.settings.get("defaultCommentOrder", "oldest"), ("oldest", "newest"))
