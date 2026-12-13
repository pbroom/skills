"""Exercise the Slop Lop command line with isolated project and user scopes."""

import json
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


SCRIPT = Path(__file__).resolve().parents[1] / "slop-lop/scripts/profiles.py"
PROFILE = {
    "title": "Name the action",
    "applies_to": "Final invitation step",
    "failure": "The button says Continue",
    "impact": "The sender cannot tell whether the next click sends email",
    "preserve": "Keep Continue on intermediate steps",
    "repair": "Use Send invitation",
    "verify": "Check both the first and last steps",
    "literal": "Continue",
}


class ProfileCommands(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.project = Path(temp.name).resolve() / "project"
        self.project.mkdir()
        self.home = self.project.parent / "user"
        self.local = self.project / ".slop-lop/profiles"
        self.shared = self.home / "slop-lop/profiles"

    def cli(self, *args, status=0):
        result = subprocess.run(
            [sys.executable, SCRIPT, *args],
            cwd=self.project,
            env={**os.environ, "CODEX_HOME": str(self.home)},
            capture_output=True,
            text=True,
        )
        self.assertEqual(result.returncode, status, result.stderr or result.stdout)
        self.assertNotIn("Traceback", result.stderr)
        if not status:
            self.assertEqual(result.stderr, "")
        return result

    def profile(self, directory, **changes):
        directory.mkdir(parents=True, exist_ok=True)
        path = directory / "invite-action.json"
        path.write_text(json.dumps({**PROFILE, **changes}), encoding="utf-8")
        return path

    def test_duplicate_keys_are_rejected_at_every_depth(self):
        path = self.profile(self.local)
        for contents in (
            '{"failure":"ignored",' + json.dumps(PROFILE)[1:],
            '{"title":{"a":1,"a":2}}',
        ):
            with self.subTest(contents=contents):
                path.write_text(contents, encoding="utf-8")
                self.assertIn("duplicate", self.cli("validate", path, status=1).stderr)

    def test_validate_enforces_fields_and_single_line_literal(self):
        for changes in ({"verify": " "}, {"title": False}, {"literal": "a\nb"}, {"extra": "x"}):
            with self.subTest(changes=changes):
                path = self.profile(self.local, **changes)
                self.assertIn(next(iter(changes)), self.cli("validate", path, status=1).stderr)

    def test_missing_directories_are_optional_but_a_broken_link_is_an_error(self):
        self.assertEqual(json.loads(self.cli("list").stdout), [])
        self.local.parent.symlink_to(self.project / "missing", target_is_directory=True)
        self.assertIn(str(self.local), self.cli("list", status=1).stderr)
        self.local.parent.unlink()
        self.local.parent.mkdir()
        self.local.symlink_to(self.project / "missing", target_is_directory=True)
        self.assertIn(str(self.local), self.cli("list", status=1).stderr)

    def test_list_keeps_both_scopes_and_reports_invalid_neighbors(self):
        project_profile = self.profile(self.project / "checks")
        self.local.parent.mkdir()
        self.local.symlink_to(project_profile.parent, target_is_directory=True)
        user_profile = self.profile(self.shared)
        bad = self.local / "broken.json"
        bad.write_bytes(b"\xff")
        result = self.cli("list", "--project", self.project, status=1)
        self.assertIn(str(bad), result.stderr)
        found = json.loads(result.stdout)
        self.assertEqual([p["scope"] for p in found], ["project", "user"])
        self.assertEqual([p["path"] for p in found], [str(self.local / project_profile.name), str(user_profile)])

    def test_scope_cannot_redirect_to_another_scopes_directory(self):
        self.profile(self.shared)
        self.local.parent.mkdir()
        self.local.symlink_to(self.shared, target_is_directory=True)
        result = self.cli("list", status=1)
        self.assertIn(str(self.local), result.stderr)
        self.assertEqual([p["scope"] for p in json.loads(result.stdout)], ["user"])

    def test_profile_symlink_cannot_read_an_unrelated_file(self):
        self.local.mkdir(parents=True)
        linked = self.local / "linked.json"
        linked.symlink_to(self.profile(self.shared))
        self.assertIn(str(linked), self.cli("list", status=1).stderr)
        self.assertIn(str(linked), self.cli("validate", linked, status=1).stderr)

    def test_literal_is_optional_for_validation_but_required_for_locating(self):
        path = self.profile(self.local)
        path.write_text(json.dumps({k: v for k, v in PROFILE.items() if k != "literal"}), encoding="utf-8")
        self.cli("validate", path)
        result = self.cli("locate", path, "--project", self.project, "view.txt", status=1)
        self.assertIn("literal", result.stderr)

    def test_locate_only_returns_matching_lines_within_project(self):
        path = self.profile(self.local)
        self.assertEqual(json.loads(self.cli("validate", path).stdout), {"id": path.stem})
        source = self.project / "view.txt"
        source.write_text("Continue\ncontinue\nContinue Continue\n", encoding="utf-8")
        args = ("locate", path, "--project", self.project, source.name)
        self.assertEqual(json.loads(self.cli(*args).stdout), [{"path": source.name, "lines": [1, 3]}])
        source.write_text("Send invitation", encoding="utf-8")
        self.assertEqual(json.loads(self.cli(*args).stdout), [])
        source.unlink()
        source.symlink_to(self.profile(self.shared))
        self.assertIn(source.name, self.cli(*args, status=1).stderr)


if __name__ == "__main__":
    unittest.main()
