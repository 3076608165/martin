"""Check that every selectable role opens an independent prompt."""

import re
import unittest
from pathlib import Path


class CatalogTest(unittest.TestCase):
    def test_roles(self):
        references = Path(__file__).resolve().parents[1] / "skills" / "martin" / "references"
        catalog = (references / "roles.md").read_text(encoding="utf-8")
        roles = re.findall(r"\[([^\]]+)\]\((roles/[a-z0-9-]+\.md)\)", catalog)
        self.assertEqual(len(roles), 100)
        self.assertEqual(len({name for name, _ in roles}), 100)
        paths = {references / link for _, link in roles}
        self.assertEqual(len(paths), 100)
        self.assertEqual(paths, set((references / "roles").glob("*.md")))

        methods = {}
        for name, link in roles:
            with self.subTest(role=name):
                prompt = (references / link).read_text(encoding="utf-8")
                title, _, body = prompt.partition("\n")
                self.assertEqual(title, f"# {name}")
                # Ignore role labels and task summaries when checking uniqueness.
                _, _, instructions = body.strip().partition("\n\n")
                instructions = " ".join(instructions.split())
                self.assertTrue(instructions)
                self.assertNotIn(instructions, methods, f"Same instructions as {methods.get(instructions)}")
                methods[instructions] = name


if __name__ == "__main__":
    unittest.main()
