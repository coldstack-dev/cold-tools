"""Monorepo-level structure, license, and hygiene checks for cold-tools."""

import re
import unittest
from pathlib import Path
from urllib.parse import unquote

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
        uses = re.findall(r"^\s*-?\s*uses:\s*([^\s#]+)", text, re.MULTILINE)
        self.assertTrue(uses, "ci.yml must declare at least one action")
        for ref in uses:
            self.assertRegex(ref, r"^[^@]+@[0-9a-f]{40}$", f"unpinned action: {ref}")

    def test_markdown_relative_links_and_anchors(self):
        def slug(heading: str) -> str:
            text = heading.strip()
            text = re.sub(r"!\[([^\]]*)\]\([^)]*\)", r"\1", text)
            text = re.sub(r"\[([^\]]+)\]\([^)]*\)", r"\1", text)
            text = re.sub(r"`([^`]*)`", r"\1", text)
            text = re.sub(r"<[^>]+>", "", text)
            text = re.sub(r"[^\w\s-]", "", text.lower())
            return text.replace(" ", "-")

        def extract_anchors(path: Path) -> set[str]:
            anchors: set[str] = set()
            counts: dict[str, int] = {}
            in_fence = False
            fence_char = ""
            fence_len = 0
            for line in path.read_text(encoding="utf-8", errors="replace").splitlines():
                fence = re.match(r"^ {0,3}(`{3,}|~{3,})", line)
                if fence:
                    tok = fence.group(1)
                    if not in_fence:
                        in_fence = True
                        fence_char = tok[0]
                        fence_len = len(tok)
                    elif tok[0] == fence_char and len(tok) >= fence_len and line.strip() == tok:
                        in_fence = False
                    continue
                if in_fence:
                    continue
                heading = re.match(r"^#{1,6}\s+(.*?)\s*#*\s*$", line)
                if heading:
                    s = slug(heading.group(1))
                    if s in counts:
                        counts[s] += 1
                        anchors.add(f"{s}-{counts[s]}")
                    else:
                        counts[s] = 0
                        anchors.add(s)
                for attr_id in re.findall(r'(?:id|name)=["\']([^"\']+)["\']', line):
                    anchors.add(attr_id)
            return anchors

        anchor_cache: dict[Path, set[str]] = {}
        errors: list[str] = []
        checked = 0
        for md in sorted(ROOT.rglob("*.md")):
            rel = md.relative_to(ROOT)
            if ".git" in rel.parts:
                continue
            # Skip synthetic rule test fixtures under fix/library/*/fixtures/
            if rel.parts[:2] == ("fix", "library") and "fixtures" in rel.parts:
                continue
            in_fence = False
            fence_char = ""
            fence_len = 0
            for lineno, line in enumerate(md.read_text(encoding="utf-8", errors="replace").splitlines(), 1):
                fence = re.match(r"^ {0,3}(`{3,}|~{3,})", line)
                if fence:
                    tok = fence.group(1)
                    if not in_fence:
                        in_fence = True
                        fence_char = tok[0]
                        fence_len = len(tok)
                    elif tok[0] == fence_char and len(tok) >= fence_len and line.strip() == tok:
                        in_fence = False
                    continue
                if in_fence:
                    continue
                clean = re.sub(r"`[^`]*`", "", line)
                for match in re.finditer(r"!?\[[^\]]*\]\(([^)\s]+)(?:\s+\"[^\"]*\")?\)", clean):
                    target = match.group(1).strip("<>")
                    if target.startswith(("http://", "https://", "mailto:", "tel:", "data:")):
                        continue
                    checked += 1
                    path_part, _, anchor = target.partition("#")
                    path_part = unquote(path_part)
                    if not path_part:
                        resolved = md
                    elif path_part.startswith("/"):
                        resolved = (ROOT / path_part.lstrip("/")).resolve()
                    else:
                        resolved = (md.parent / path_part).resolve()
                    if not resolved.exists():
                        errors.append(f"{rel.as_posix()}:{lineno}: dead relative link {target!r}")
                        continue
                    if anchor:
                        anchor_file = resolved / "README.md" if resolved.is_dir() else resolved
                        if not anchor_file.is_file():
                            errors.append(f"{rel.as_posix()}:{lineno}: anchor target missing {target!r}")
                            continue
                        if anchor_file.suffix.lower() == ".md":
                            if anchor_file not in anchor_cache:
                                anchor_cache[anchor_file] = extract_anchors(anchor_file)
                            if anchor not in anchor_cache[anchor_file]:
                                errors.append(f"{rel.as_posix()}:{lineno}: broken anchor {target!r}")
        self.assertGreater(checked, 0)
        self.assertEqual(errors, [], "Broken markdown links/anchors:\n" + "\n".join(errors))


if __name__ == "__main__":
    unittest.main()
