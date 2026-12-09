"""Weekly drift report: what exists on GitHub that the registry or main doesn't show.

Read-only against other repos. Stdlib only. Sees public repos only when run with
the workflow's GITHUB_TOKEN, which keeps private names out of the public report.
"""
from __future__ import annotations

import json
import os
import re
import urllib.parse
import urllib.request
from datetime import datetime, timedelta, timezone

from .config import Brand, load_manifest

API = "https://api.github.com"
TITLE = "Weekly drift report"
BOT = "github-actions[bot]"
RECENT_DAYS = 30
STALE_PR_DAYS = 7
BODY_LIMIT = 60000  # GitHub rejects issue bodies over 65536 characters


def request(method: str, path: str, body: dict | None = None):
    req = urllib.request.Request(
        API + path, method=method,
        data=None if body is None else json.dumps(body).encode(),
        headers={"Accept": "application/vnd.github+json", "User-Agent": "tbj-drift",
                 "X-GitHub-Api-Version": "2022-11-28"})
    token = os.environ.get("GH_TOKEN")
    if token:
        req.add_header("Authorization", f"Bearer {token}")
    with urllib.request.urlopen(req, timeout=60) as resp:
        return json.load(resp)


def paged(api, path: str) -> list:
    sep = "&" if "?" in path else "?"
    out, page = [], 1
    while True:
        batch = api("GET", f"{path}{sep}per_page=100&page={page}")
        out += batch
        if len(batch) < 100:
            return out
        page += 1


def when(stamp: str) -> datetime:
    return datetime.fromisoformat(stamp.replace("Z", "+00:00"))


def code(text: str) -> str:
    """Render outside text inert: no mentions, links or table breaks."""
    return "`" + re.sub(r"[`\r\n|]", " ", text) + "`"


def ahead(api, full: str, base: str, head: str) -> int:
    """Commits on head that base lacks, ignoring differences that change no files."""
    q = urllib.parse.quote
    cmp = api("GET", f"/repos/{full}/compare/{q(base, safe='/')}...{q(head, safe='/')}?per_page=1")
    return cmp["ahead_by"] if cmp.get("files") else 0


def check_branches(api, repo: dict) -> list[str]:
    full, default = repo["full_name"], repo["default_branch"]
    branches = {b["name"]: b["commit"]["sha"] for b in paged(api, f"/repos/{full}/branches")}
    merged = {p["head"]["sha"] for p in api("GET", f"/repos/{full}/pulls?state=closed&per_page=100")
              if p.get("merged_at")}
    base = "dev" if "dev" in branches else default
    found = []
    for name, sha in sorted(branches.items()):
        if name in (default, "tbj/sync") or sha in merged:
            continue
        target = default if name == "dev" else base
        n = ahead(api, full, target, name)
        if n:
            found.append(f"- [{repo['name']}]({repo['html_url']}): {code(name)} is {n} commit(s) ahead of {code(target)}")
    return found


def collect(api, owner: str, manifest: dict, now: datetime) -> dict:
    repos = {r["name"]: r for r in paged(api, f"/users/{owner}/repos?type=owner")}
    if not repos:
        raise RuntimeError(f"no repositories returned for {owner}")
    report = {"unregistered": [], "missing": [], "dev": [], "branches": [], "prs": [], "status": [],
              "stalled": [], "plan": [], "errors": [], "total": len(repos), "scanned": 0, "unknown": 0}
    for name, r in sorted(repos.items(), key=lambda kv: kv[0].lower()):
        if not r["fork"] and name not in manifest:
            report["unregistered"].append(f"- [{name}]({r['html_url']}) (created {r['created_at'][:10]})")
    report["missing"] = [f"- {code(n)}" for n in sorted(set(manifest) - set(repos), key=str.lower)]
    for name, e in sorted(manifest.items(), key=lambda kv: kv[0].lower()):
        if e.tier in ("archive", "external") or e.status:
            continue
        report["unknown"] += 1
        url = e.homepage or (repos.get(name) or {}).get("homepage") or ""
        if url:
            report["status"].append(f"- {code(name)} has a homepage ({code(url)}) but no status")
    for name, e in sorted(manifest.items(), key=lambda kv: kv[0].lower()):
        if e.stage == "near-mvp":
            report["plan"].append(f"- {code(name)}: {e.next or 'no next step recorded'}")
        r = repos.get(name)
        idle = r and r.get("pushed_at") and now - when(r["pushed_at"]) > timedelta(days=RECENT_DAYS)
        if r and idle and e.status not in ("live", "retired") and e.stage not in ("parked", "retire") \
                and e.tier not in ("archive", "external"):
            report["stalled"].append(f"- [{name}]({r['html_url']}): last push {r['pushed_at'][:10]}, "
                                     f"status {e.status or 'unknown'}, stage {e.stage or 'not triaged'}")
    for name, r in sorted(repos.items(), key=lambda kv: kv[0].lower()):
        entry = manifest.get(name)
        if r["fork"] or r["archived"] or (entry and entry.tier in ("archive", "external")):
            continue
        try:
            if r["open_issues_count"]:
                for p in paged(api, f"/repos/{r['full_name']}/pulls?state=open"):
                    age = (now - when(p["created_at"])).days
                    if age > STALE_PR_DAYS:
                        report["prs"].append(f"- [{name}#{p['number']}]({p['html_url']}) open {age} days: {code(p['title'])}")
            if r.get("pushed_at") and now - when(r["pushed_at"]) <= timedelta(days=RECENT_DAYS):
                for line in check_branches(api, r):
                    report["dev" if ": `dev` is " in line else "branches"].append(line)
                report["scanned"] += 1
        except Exception as exc:  # one broken repo must not hide the rest
            report["errors"].append(f"- {code(name)}: {code(str(exc))}")
    return report


SECTIONS = [
    ("errors", "Not checked (errors)"),
    ("unregistered", "On GitHub but not in repos.toml"),
    ("stalled", f"Stalled: not live and no push in {RECENT_DAYS} days"),
    ("plan", "Near-MVP: what is left to go live"),
    ("dev", "dev not yet promoted"),
    ("branches", "Unmerged branches (may include squash-merged work)"),
    ("prs", f"Pull requests open over {STALE_PR_DAYS} days"),
    ("status", "Status to fill in"),
    ("missing", "In repos.toml but not publicly visible (private, renamed or deleted)"),
]


def render_report(report: dict, now: datetime) -> str:
    out = [f"_Generated {now:%Y-%m-%d %H:%M} UTC. This issue is overwritten each run._", "",
           f"{report['total']} public repos listed. Branches checked on {report['scanned']} pushed in the last "
           f"{RECENT_DAYS} days. {report['unknown']} active registry entries have no status.", ""]
    for key, title in SECTIONS:
        if key == "errors" and not report[key]:
            continue
        out += [f"## {title} ({len(report[key])})", *(report[key] or ["None found."]), ""]
    out += ["## Not covered",
            "Private repos, unpushed local work, Google Drive files, and whether deployments are actually up."]
    text = "\n".join(out)
    if len(text) > BODY_LIMIT:
        text = text[:BODY_LIMIT].rsplit("\n", 1)[0] + "\n\n_Truncated. See the workflow run summary for the full report._"
    return text


def summary_line(report: dict) -> str:
    parts = [f"{len(report[k])} {label}" for k, label in (
        ("unregistered", "unregistered"), ("dev", "dev ahead"), ("branches", "unmerged branches"),
        ("prs", "old PRs"), ("errors", "errors"))]
    return "Updated: " + ", ".join(parts) + "."


def publish(api, repo: str, body: str, comment: str) -> str:
    """Create or overwrite the bot's report issue; comment on updates so watchers are notified."""
    creator = urllib.parse.quote(BOT)
    found = [i for i in api("GET", f"/repos/{repo}/issues?state=open&creator={creator}&per_page=100")
             if i["title"] == TITLE and "pull_request" not in i]
    if not found:
        return api("POST", f"/repos/{repo}/issues", {"title": TITLE, "body": body})["html_url"]
    number = found[0]["number"]
    url = api("PATCH", f"/repos/{repo}/issues/{number}", {"body": body})["html_url"]
    api("POST", f"/repos/{repo}/issues/{number}/comments", {"body": comment})
    return url


def run(publish_to: str | None = None, api=request) -> int:
    brand, now = Brand.load(), datetime.now(timezone.utc)
    report = collect(api, brand.identity["owner"], load_manifest(), now)
    body = render_report(report, now)
    print(body)
    summary = os.environ.get("GITHUB_STEP_SUMMARY")
    if summary:
        with open(summary, "a", encoding="utf-8") as fh:
            fh.write(body + "\n")
    if publish_to:
        print(publish(api, publish_to, body, summary_line(report)))
    # Fail the run when anything went unchecked, so a partial report is never silent.
    return 1 if report["errors"] else 0
