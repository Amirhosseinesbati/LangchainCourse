from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]


class EditorialMediaTests(unittest.TestCase):
    def test_selected_palette_in_renderers(self):
        for path in ("scripts/build_slides.py", "scripts/build_lesson_deliverables.py"):
            source = (ROOT / path).read_text(encoding="utf-8")
            for color in ("F6F1E8", "24314B", "2949AC", "B44C42"):
                self.assertIn(color, source, path)

    def test_cover_is_provider_neutral_and_flow_is_rtl(self):
        source = (ROOT / "scripts/build_slides.py").read_text(encoding="utf-8")
        self.assertIn("def cover(", source)
        self.assertIn("def rtl_positions(", source)
        self.assertIn("←", source)
        self.assertNotIn("LangChain × AvalAI", source)
