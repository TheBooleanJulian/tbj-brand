import unittest
from datetime import datetime, timezone

from tbjsync import drift
from tbjsync.config import RepoEntry

NOW = datetime(2026, 12, 1, tzinfo=timezone.utc)


def repo(name, **extra):
    base = {"name": name, "full_name": f"o/{name}", "html_url": f"https://github.com/o/{name}", "fork": False,
            "archived": False, "default_branch": "main", "created_at": "2026-11-01T00:00:00Z",
            "pushed_at": "2026-11-30T00:00:00Z", "open_issues_count": 0, "homepage": ""}
    return {**base, **extra}


class FakeApi:
    def __init__(self, issues=(), broken=False):
        self.calls, self.issues, self.broken = [], list(issues), broken

    def __call__(self, method, path, body=None):
        self.calls.append((method, path, body))
        if path.startswith("/users/"):
            return [repo("known", open_issues_count=1), repo("new"), repo("fork", fork=True)]
        if "/o/new/" in path and self.broken:
            raise RuntimeError("boom")
        if "/o/new/" in path:
            return []
        if "/branches" in path:
            return [{"name": n, "commit": {"sha": n}} for n in ("main", "dev", "feature/x", "feature/merged")]
        if "state=closed" in path:
            return [{"head": {"sha": "feature/merged"}, "merged_at": "2026-11-02T00:00:00Z"}]
        if "state=open&per_page" in path and "/pulls" in path:
            return [{"number": 4, "html_url": "u", "title": "hi @someone `x`", "created_at": "2026-11-01T00:00:00Z"}]
        if "/compare/" in path:
            return {"ahead_by": 2, "files": [{}]}
        if "/issues?" in path:
            return self.issues
        return {"html_url": "issue-url"}


class DriftTest(unittest.TestCase):
    manifest = {"known": RepoEntry("known", homepage="https://k.example", stage="near-mvp", next="ship it"),
                "gone": RepoEntry("gone", status="live")}

    def test_collect(self):
        r = drift.collect(FakeApi(), "o", self.manifest, NOW)
        self.assertEqual(len(r["unregistered"]), 1)
        self.assertIn("new", r["unregistered"][0])
        self.assertEqual(r["missing"], ["- `gone`"])
        self.assertEqual(len(r["dev"]), 1)
        self.assertEqual(len(r["branches"]), 1)
        self.assertIn("feature/x", r["branches"][0])
        self.assertIn("ahead of `dev`", r["branches"][0])
        self.assertIn("`hi @someone  x `", r["prs"][0])
        self.assertEqual(len(r["status"]), 1)
        self.assertEqual(r["errors"], [])
        self.assertEqual(r["plan"], ["- `known`: ship it"])
        self.assertEqual(r["stalled"], [])

    def test_stalled_repo_is_listed(self):
        class Old(FakeApi):
            def __call__(self, method, path, body=None):
                out = super().__call__(method, path, body)
                if path.startswith("/users/"):
                    out[0]["pushed_at"] = "2026-09-01T00:00:00Z"
                return out
        r = drift.collect(Old(), "o", self.manifest, NOW)
        self.assertEqual(len(r["stalled"]), 1)

    def test_errors_are_reported(self):
        r = drift.collect(FakeApi(broken=True), "o", self.manifest, NOW)
        self.assertEqual(len(r["errors"]), 1)
        self.assertIn("Not checked", drift.render_report(r, NOW))

    def test_publish_creates_then_updates(self):
        new = FakeApi()
        drift.publish(new, "o/kit", "body", "note")
        self.assertEqual([c[0] for c in new.calls], ["GET", "POST"])
        old = FakeApi(issues=[{"title": drift.TITLE, "number": 7}])
        drift.publish(old, "o/kit", "body", "note")
        self.assertEqual([c[0] for c in old.calls], ["GET", "PATCH", "POST"])

    def test_long_report_is_truncated(self):
        r = drift.collect(FakeApi(), "o", self.manifest, NOW)
        r["branches"] = ["- " + "x" * 100] * 1000
        self.assertLess(len(drift.render_report(r, NOW)), 65536)
