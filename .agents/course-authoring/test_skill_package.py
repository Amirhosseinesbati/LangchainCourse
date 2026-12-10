"""Check the two repo-local skill entry points and their packaged resources."""

from pathlib import Path
import re
import unittest


AGENTS = Path(__file__).resolve().parents[1]
SKILLS = ("langchain-student-notes", "langchain-instructor-slides")
LINK = re.compile(r"\[[^\]\n]+\]\(([^)\s]+)\)")


class CourseSkillPackageTests(unittest.TestCase):
    def test_entry_points_have_supported_metadata(self):
        for name in SKILLS:
            with self.subTest(skill=name):
                entry = AGENTS / "skills" / name / "SKILL.md"
                parts = entry.read_text(encoding="utf-8").split("---\n", 2)
                self.assertEqual(len(parts), 3)
                prefix, metadata, body = parts
                self.assertEqual(prefix, "")
                self.assertTrue(body.strip())
                fields = dict(line.split(": ", 1) for line in metadata.splitlines())
                self.assertEqual(set(fields), {"name", "description"})
                self.assertEqual(fields["name"], entry.parent.name)
                self.assertRegex(name, r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
                self.assertLessEqual(len(name), 64)
                self.assertTrue(0 < len(fields["description"].strip()) <= 1024)

    def test_links_resolve_and_reach_authoring_resources(self):
        source_paths = list((AGENTS / "course-authoring").glob("*.md"))
        for name in SKILLS:
            folder = AGENTS / "skills" / name
            paths = set(folder.rglob("*.md"))
            entry = folder / "SKILL.md"
            targets = self.local_links(entry)
            self.assertTrue({
                AGENTS / "course-authoring" / "standards.md",
                AGENTS / "course-authoring" / "source-verification.md",
            }.issubset(targets))
            self.assertTrue(paths - {entry})
            self.assertTrue((paths - {entry}).issubset(targets))
            source_paths.extend(paths)

        for source in source_paths:
            for target in self.local_links(source):
                with self.subTest(source=source.name, link=target.name):
                    self.assertTrue(target.is_relative_to(AGENTS))
                    self.assertTrue(target.is_file())

    def test_templates_include_persian_authoring_prompts(self):
        files = (
            AGENTS / "skills" / SKILLS[0] / "assets" / "handout-template.fa.md",
            AGENTS / "skills" / SKILLS[1] / "assets" / "storyboard-template.fa.md",
        )
        for path in files:
            with self.subTest(template=path.name):
                self.assertRegex(path.read_text(encoding="utf-8"), r"[\u0600-\u06ff]")

    @staticmethod
    def local_links(path):
        targets = LINK.findall(path.read_text(encoding="utf-8"))
        return {
            (path.parent / target.split("#", 1)[0]).resolve()
            for target in targets
            if "://" not in target and not target.startswith("#")
        }


if __name__ == "__main__":
    unittest.main()
