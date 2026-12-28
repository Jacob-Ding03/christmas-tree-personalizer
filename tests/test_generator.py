"""Unit tests for the Christmas tree personalized cover generator."""

import io
import re
import sys
import unittest
from contextlib import redirect_stdout
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

import christmas_tree_personalizer as gen

BASE = ROOT / "christmas_tree_base.html"


class TestHelpers(unittest.TestCase):
    def test_clean_name_capitalizes_ascii_words(self):
        self.assertEqual(gen.clean_name("  alex  "), "Alex")
        self.assertEqual(gen.clean_name("alex ding"), "Alex Ding")

    def test_clean_name_default(self):
        self.assertEqual(gen.clean_name("   "), "Dear Friend")

    def test_clean_name_strips_unsafe_chars(self):
        self.assertEqual(gen.clean_name('a"b\\c\nd'), "Abcd")

    def test_js_escape(self):
        self.assertEqual(gen.js_escape('a"b\\c'), 'a\\"b\\\\c')


@unittest.skipUnless(BASE.is_file(), "base HTML is missing")
class TestPersonalize(unittest.TestCase):
    def setUp(self):
        self.base = BASE.read_text(encoding="utf-8")

    def test_all_anchors_appear_exactly_once(self):
        for anchor in (gen.INTRO_H1_ANCHOR, gen.GREETING_OLD,
                       gen.HERO_OLD, gen.TITLE_OLD):
            self.assertEqual(self.base.count(anchor), 1, anchor)

    def test_personalize_injects_name_everywhere(self):
        out = gen.personalize(self.base, "Alex")
        self.assertEqual(out.count('children:"Alex"'), 1)
        self.assertEqual(out.count("fall beside Alex."), 1)
        self.assertIn("Lighting Up Alex's Winter Wish", out)
        self.assertIn(
            "<title>Sparkling Christmas Tree · Alex · Merry Christmas</title>",
            out,
        )

    def test_personalize_aborts_on_unexpected_base(self):
        with self.assertRaises(SystemExit):
            with redirect_stdout(io.StringIO()):
                gen.personalize(self.base + gen.GREETING_OLD, "Alex")


class TestRepositoryContent(unittest.TestCase):
    TEXT_FILES = [
        "README.md",
        "LICENSE",
        "AGENTS.md",
        "SECURITY.md",
        "christmas_tree_personalizer.py",
        "christmas_tree_base.html",
    ]

    def test_repository_files_are_english_only(self):
        cjk = re.compile(r"[\u4e00-\u9fff]")
        for name in self.TEXT_FILES:
            path = ROOT / name
            if not path.is_file():
                continue
            with self.subTest(file=name):
                self.assertIsNone(
                    cjk.search(path.read_text(encoding="utf-8")),
                    f"CJK characters found in {name}",
                )


if __name__ == "__main__":
    unittest.main()
