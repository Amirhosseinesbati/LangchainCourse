import importlib.util
from pathlib import Path
import sys
import unittest
from unittest.mock import patch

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


@unittest.skipUnless(all(importlib.util.find_spec(m) for m in ("docx", "pptx", "markdown_it")),
                     "Requires the media dependencies")
class MediaBatchTests(unittest.TestCase):
    def test_long_build_uses_unique_profiles_and_renders_every_file(self):
        from tempfile import TemporaryDirectory
        with patch.object(sys, "path", [str(ROOT / "scripts"), *sys.path]):
            import build_lesson_deliverables as renderer

        with TemporaryDirectory() as work:
            tmp = Path(work)
            docs = [tmp / f"M{i:03}-slides.pptx" for i in range(43)]

            def export(args, **options):
                self.assertEqual(options, {"check": True, "timeout": 180})
                for source in args[7:]:
                    Path(source).with_suffix(".pdf").touch()

            with patch.object(renderer.subprocess, "run", side_effect=export) as run:
                renderer.convert_pdfs(docs, tmp)
                commands = [call.args[0] for call in run.call_args_list]
                self.assertEqual([len(cmd[7:]) for cmd in commands], [20, 20, 3])
                self.assertEqual(len({cmd[1] for cmd in commands}), 3)
                self.assertEqual([part for cmd in commands for part in cmd[7:]], list(map(str, docs)))

    def test_incomplete_success_fails_with_source_filename(self):
        from tempfile import TemporaryDirectory
        with patch.object(sys, "path", [str(ROOT / "scripts"), *sys.path]):
            import build_lesson_deliverables as renderer

        with TemporaryDirectory() as work:
            tmp = Path(work)
            with patch.object(renderer.subprocess, "run"):
                with self.assertRaisesRegex(RuntimeError, r"M18\.02-slides\.pptx"):
                    renderer.convert_pdfs([tmp / "M18.02-slides.pptx"], tmp)
