"""Exercise the fictional policies and the reusable export without remote access."""

from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from zipfile import ZipFile

from check_starter import check_profile, dependency_status, load
from export_roles import bundle


class DependencyTests(unittest.TestCase):
    def setUp(self):
        self.fixture = load("specs/changes/SEC-001/evidence.yml")

    def result(self, **changes):
        return dependency_status({**self.fixture, **changes})

    def test_absent_fix(self):
        self.assertEqual(self.result(), "BLOCKED_REPOSITORY")

    def test_unverified_source(self):
        for change in ({"source": "unapproved"}, {"inventory": "access-denied"},
                       {"inventory": "stale"}, {"availableVersions": None}):
            with self.subTest(change=change):
                self.assertEqual(self.result(**change), "AVAILABILITY_UNVERIFIED")

    def test_npm_absent_fix(self):
        self.assertEqual(self.result(ecosystem="npm", coordinate="demo-package",
                                     source="corporate-npm"), "BLOCKED_REPOSITORY")

    def test_available_still_requires_approval(self):
        self.assertEqual(self.result(availableVersions=["2.4.3"]), "BLOCKED_APPROVAL")

    def test_incompatible_or_unknown(self):
        for compatible in (False, None):
            self.assertEqual(self.result(availableVersions=["2.4.3"], approved=True,
                                         compatible=compatible), "BLOCKED_COMPATIBILITY")

    def test_ready_is_not_remediated(self):
        self.assertEqual(self.result(availableVersions=["2.4.3"], approved=True,
                                     compatible=True), "READY_FOR_REMEDIATION")

    def test_unknown_vendor_status(self):
        self.assertEqual(self.result(publishedFix=None), "AVAILABILITY_UNVERIFIED")
        self.assertEqual(self.result(publishedFix=None, vendorConfirmedNoFix=True),
                         "AWAITING_VENDOR_FIX")

    def test_reject_real_data(self):
        with self.assertRaises(ValueError):
            self.result(fixture=False)


class ProfileTests(unittest.TestCase):
    def test_expected_profiles(self):
        for env in ("dev", "test", "prod"):
            check_profile(env)

    def test_invalid_overrides(self):
        for env, change in (("dev", {"mode": "live"}), ("test", {"mode": "live"}),
                            ("test", {"notifications": "authorized"}),
                            ("prod", {"mode": "sandbox"}), ("", {}), ("dev,prod", {})):
            with self.subTest(env=env, change=change):
                with self.assertRaises(ValueError):
                    check_profile(env, change)


class ExportTests(unittest.TestCase):
    def test_complete_archive_and_collision(self):
        with TemporaryDirectory() as folder:
            out = Path(folder) / "roles.zip"
            self.assertEqual(bundle(out, []), 40)
            with ZipFile(out) as archive:
                self.assertIsNone(archive.testzip())
                for path in archive.namelist():
                    self.assertTrue(path.startswith((".github/agents/", ".github/skills/")))
                    self.assertNotIn(b"example.invalid", archive.read(path))
            with self.assertRaises(FileExistsError):
                bundle(out, ["architect"])

    def test_subset(self):
        with TemporaryDirectory() as folder:
            out = Path(folder) / "discovery.zip"
            bundle(out, ["discovery"])
            with ZipFile(out) as archive:
                self.assertEqual(set(archive.namelist()), {
                    ".github/agents/discovery.agent.md",
                    ".github/skills/repository-discovery/SKILL.md",
                    ".github/skills/impact-analysis/SKILL.md",
                })

    def test_unknown_role_creates_nothing(self):
        with TemporaryDirectory() as folder:
            out = Path(folder) / "unknown.zip"
            with self.assertRaises(ValueError):
                bundle(out, ["unknown"])
            self.assertFalse(out.exists())
