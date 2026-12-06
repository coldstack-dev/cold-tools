"""Monorepo-level structure, license, and hygiene checks for cold-tools."""

from pathlib import Path
import re
import unittest


ROOT = Path(__file__).resolve().parents[1]
APACHE_TOOLS = ("guard", "cleaner", "fix", "verify", "rewind", "box")
MIT_TOOLS = ("release", "locker")
ALL_TOOLS = APACHE_TOOLS + MIT_TOOLS


class MonorepoStructureTests(unittest.TestCase):
    def test_required_root_documents_exist(self):
        for name in ("README.md", "LICENSE", "NOTICE.txt", "SECURITY.md", "CONTRIBUTING.md", "test-all.sh"):
            path = ROOT / name
            self.assertTrue(path.is_file(), f"missing root file: {name}")

    def test_root_license_is_apache_2_0(self):
        text = (ROOT / "LICENSE").read_text(encoding="utf-8")
        self.assertIn("Apache License", text)
        self.assertIn("Version 2.0, January 2004", text)

    def test_each_tool_folder_has_readme_and_matching_license(self):
        for tool in ALL_TOOLS:
            tool_dir = ROOT / tool
            self.assertTrue(tool_dir.is_dir(), f"missing tool directory: {tool}")
            self.assertTrue((tool_dir / "README.md").is_file(), f"missing README.md in {tool}")
            license_text = (tool_dir / "LICENSE").read_text(encoding="utf-8")
            if tool in APACHE_TOOLS:
                self.assertIn("Apache License", license_text, f"{tool}/LICENSE must be Apache-2.0")
            else:
                self.assertIn("MIT License", license_text, f"{tool}/LICENSE must be MIT")

    def test_root_docs_describe_mixed_licensing(self):
        readme = (ROOT / "README.md").read_text(encoding="utf-8")
        notice = (ROOT / "NOTICE.txt").read_text(encoding="utf-8")
        for text, name in ((readme, "README.md"), (notice, "NOTICE.txt")):
            self.assertIn("Apache-2.0", text, f"{name} must mention Apache-2.0")
            self.assertIn("release/", text, f"{name} must mention release/")
            self.assertIn("locker/", text, f"{name} must mention locker/")
            self.assertIn("MIT", text, f"{name} must mention MIT")

    def test_no_private_github_repository_id_links_in_guard_docs(self):
        guard_dir = ROOT / "guard"
        forbidden = "api.github.com/" + "repositories/"
        for path in guard_dir.rglob("*.md"):
            content = path.read_text(encoding="utf-8")
            self.assertNotIn(
                forbidden,
                content,
                f"private repository ID link found in {path.relative_to(ROOT)}",
            )

    def test_root_ci_workflow_pins_actions_to_full_commit_shas(self):
        ci_path = ROOT / ".github" / "workflows" / "ci.yml"
        self.assertTrue(ci_path.is_file(), "missing .github/workflows/ci.yml")
        text = ci_path.read_text(encoding="utf-8")
        self.assertIn("contents: read", text)
        uses = re.findall(r"^\s*-?\s*uses:\s*([^\s#]+)", text, re.M)
        self.assertTrue(uses, "ci.yml must declare at least one action")
        for ref in uses:
            self.assertRegex(ref, r"^[^@]+@[0-9a-f]{40}$", f"unpinned action: {ref}")


if __name__ == "__main__":
    unittest.main()
