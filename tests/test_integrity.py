import re
import shutil
import tempfile
import unittest
from pathlib import Path

from scripts import check


class IntegrityTest(unittest.TestCase):
    def test_levels_and_sections(self):
        self.assertEqual(check.check(), [])
        index = (check.REFS / "roles.md").read_text(encoding="utf-8")
        expected = ["适用与不适用", "必答问题", "常见失败模式", "交付骨架", "边界与追问"]
        for line in index.splitlines():
            match = check.ROW.fullmatch(line.rstrip())
            if not match:
                continue
            _, rid, _, _, level = match.groups()
            text = (check.REFS / "roles" / (rid + ".md")).read_text(encoding="utf-8")
            with self.subTest(role=rid):
                headings = re.findall(r"^## (.+)$", text, re.M)
                if level == "deep":
                    self.assertEqual(headings, expected)
                    body = re.sub("^#.*$", "", text, flags=re.M)
                    chars = len(re.findall("[一-鿿]", body))
                    self.assertTrue(600 <= chars <= 1200, chars)
                    for section in re.split("^## .+$", text, flags=re.M)[1:]:
                        self.assertTrue(section.strip())
                else:
                    self.assertNotEqual(headings, expected)

    def test_skill_links_to_catalog(self):
        entry = (check.REFS.parent / "SKILL.md").read_text(encoding="utf-8")
        self.assertIn("references/roles.md", re.findall(r"\]\(([^)]+)\)", entry))
        self.assertTrue((check.REFS / "roles.md").is_file())

    def test_renamed_file_leaves_a_broken_link(self):
        with tempfile.TemporaryDirectory() as d:
            refs = Path(d) / "references"
            shutil.copytree(check.REFS, refs)
            self.assertEqual(check.check(refs), [])
            old = refs / "roles/chef.md"
            new = old.with_name("renamed-chef.md")
            old.rename(new)
            self.assertCountEqual(check.check(refs), ["缺文件 chef", "未索引 renamed-chef"])
            index = refs / "roles.md"
            text = index.read_text(encoding="utf-8")
            index.write_text(text.replace("roles/chef.md", "roles/renamed-chef.md"), encoding="utf-8")
            self.assertEqual(check.check(refs), [])

    def test_bad_catalogs(self):
        with tempfile.TemporaryDirectory() as d:
            refs = Path(d) / "references"
            shutil.copytree(check.REFS, refs)
            index = refs / "roles.md"
            valid = index.read_text(encoding="utf-8")
            first = next(line for line in valid.splitlines() if check.ROW.fullmatch(line.rstrip()))
            for invalid, error in [
                (valid + "\n" + first, "重复行"),
                (valid.replace("项目负责人、项目管理", "项目负责人、ｐｍ"), "别名冲突"),
                (valid.replace("roles/chef.md", "roles/missing.md"), "缺文件"),
                (valid.replace("roles/chef.md", "roles/missing.md"), "未索引"),
                (valid.replace("roles/chef.md", "../chef.md"), "格式错误"),
            ]:
                with self.subTest(error=error):
                    index.write_text(invalid, encoding="utf-8")
                    self.assertIn(error, "\n".join(check.check(refs)))
