# /// script
# requires-python = ">=3.12"
# ///
"""Rewrite the "Recently shipped" block in README.md from public GitHub activity.

Lists public repos with work in the last six months: name, description and the date of
the latest real commit. Commit messages themselves are not shown.
Only the standard library is used. Set GITHUB_TOKEN to avoid the low anonymous
rate limit (the workflow passes the built-in token).

Run: uv run scripts/update_readme.py
"""

from __future__ import annotations

import json
import os
import re
import urllib.request
from datetime import UTC, datetime, timedelta
from pathlib import Path

USER = "Grambot-ops"
LIMIT = 5
MAX_AGE = timedelta(days=180)  # older work is covered by the curated project table
SKIP_REPOS = {USER, "Clone_CAD"}  # the profile repo itself, course material
SKIP_MESSAGES = re.compile(r"^(Merge |Bump |Update README\.md$|Initial commit$)")
START, END = "<!-- recent:start -->", "<!-- recent:end -->"
README = Path(__file__).resolve().parent.parent / "README.md"


def get(path: str):
    req = urllib.request.Request(
        f"https://api.github.com{path}",
        headers={"Accept": "application/vnd.github+json", "User-Agent": "profile-readme-updater"},
    )
    if token := os.environ.get("GITHUB_TOKEN"):
        req.add_header("Authorization", f"Bearer {token}")
    with urllib.request.urlopen(req, timeout=20) as resp:
        return json.load(resp)


def escape(text: str) -> str:
    """Keep descriptions from breaking the Markdown around them."""
    return re.sub(r"([\\`*_\[\]<>|])", r"\\\1", text)


def latest_commit(repo: dict) -> dict | None:
    commits = get(f"/repos/{USER}/{repo['name']}/commits?per_page=15")
    for c in commits:
        subject = c["commit"]["message"].splitlines()[0].strip()
        if subject and not SKIP_MESSAGES.match(subject):
            when = datetime.fromisoformat(c["commit"]["committer"]["date"].replace("Z", "+00:00"))
            return {"repo": repo, "subject": subject, "when": when, "url": c["html_url"]}
    return None


def render(items: list[dict]) -> str:
    lines = []
    for it in items:
        repo = it["repo"]
        date = it["when"].strftime("%d %b %Y")
        about = f" · {escape(repo['description'])}" if repo.get("description") else ""
        lines.append(f"- **[{repo['name']}]({repo['html_url']})**{about} · <sub>updated {date}</sub>")
    return "\n".join(lines)


def main() -> None:
    repos = get(f"/users/{USER}/repos?type=owner&sort=pushed&per_page=30")
    candidates = [
        r for r in repos if not r["fork"] and not r["archived"] and not r["private"] and r["name"] not in SKIP_REPOS
    ]
    items = []
    for repo in candidates:
        if (it := latest_commit(repo)) is not None:
            items.append(it)
        if len(items) >= LIMIT * 2:
            break
    cutoff = datetime.now(UTC) - MAX_AGE
    items = sorted((it for it in items if it["when"] >= cutoff), key=lambda it: it["when"], reverse=True)

    text = README.read_text()
    block = f"{START}\n{render(items[:LIMIT])}\n{END}"
    new = re.sub(re.escape(START) + r".*?" + re.escape(END), lambda _: block, text, flags=re.S)
    if new != text:
        README.write_text(new)
        print("README updated")
    else:
        print("No changes")


if __name__ == "__main__":
    main()
