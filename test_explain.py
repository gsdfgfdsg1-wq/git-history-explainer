import unittest
from explain import summarize


class ExplainTests(unittest.TestCase):
    def test_groups_conventional_commit_categories(self):
        report = summarize([{ "subject": "feat: login", "tests": True }, { "subject": "fix: timeout", "tests": True }])
        self.assertEqual(report["categories"], {"feat": 1, "fix": 1})

    def test_flags_change_without_tests(self):
        report = summarize([{ "sha": "a", "subject": "fix: bug", "tests": False }])
        self.assertEqual(report["risks"][0]["kind"], "change-without-test")

    def test_flags_migration_without_note(self):
        report = summarize([{ "sha": "b", "subject": "feat: schema", "files": ["db/init.sql"], "tests": True }])
        self.assertEqual(report["risks"][0]["kind"], "migration-without-note")


if __name__ == "__main__":
    unittest.main()
