import re
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

SKILL = Path(__file__).resolve().parents[1] / "skills" / "two-vaults"
SCRIPT = SKILL / "scripts" / "bootstrap.py"


class VaultTest(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name).resolve()
        self.target = self.root / "新笔记 for me"

    def call(self, *flags, success=True, target=None):
        result = subprocess.run(
            [sys.executable, "-B", str(SCRIPT), str(target or self.target), *flags],
            cwd=self.root, capture_output=True,
        )
        self.assertEqual(result.returncode == 0, success, result.stderr)
        return result

    def test_preview_is_read_only(self):
        self.call("--dry-run")
        self.call("--check", success=False)
        self.assertFalse(self.target.exists())

    def test_starter_and_links(self):
        self.call()
        self.call("--check")
        files = {p.relative_to(self.target) for p in self.target.rglob("*") if p.is_file()}
        starter = SKILL / "assets" / "starter"
        self.assertEqual(files, {p.relative_to(starter) for p in starter.rglob("*.md")})
        for name in ("个人知识库", "自媒体库"):
            vault = self.target / name
            self.assertTrue((vault / "首页.md").is_file())
            for file in vault.rglob("*.md"):
                for link in re.findall(r"\[\[([^|\]]+)", file.read_text(encoding="utf-8")):
                    self.assertTrue((vault / (link + ".md")).is_file(), link)

    def test_private_changes_survive_rerun(self):
        self.call()
        current = self.target / "个人知识库" / "首页.md"
        current.write_bytes(b"private note")
        self.call(success=False)
        check = self.call("--check")
        self.assertNotIn(b"private note", check.stdout)
        self.assertEqual(current.read_bytes(), b"private note")
        current.unlink()
        self.call("--check", success=False)
        self.assertFalse(current.exists())

    def test_no_writes_to_git_or_existing_directory(self):
        parent = self.root / "repo"
        (parent / ".git").mkdir(parents=True)
        self.call(target=parent / "notes", success=False)
        self.assertFalse((parent / "notes").exists())
        self.target.mkdir()
        self.call(success=False)
        self.assertFalse(list(self.target.iterdir()))

    def test_symlink(self):
        alias = self.root / "alias"
        try:
            alias.symlink_to(self.root, target_is_directory=True)
        except (NotImplementedError, OSError):
            self.skipTest("symlinks unavailable")
        self.call(target=alias / self.target.name, success=False)
        self.assertFalse(self.target.exists())


if __name__ == "__main__":
    unittest.main()
