#!/usr/bin/env python3
"""Checks PR files against the linked issue lock globs."""

import os
import re
import subprocess
import sys

INFRA_PATTERN = re.compile(
    r"^(?:\.github/workflows/|\.github/scripts/|lefthook\.yml$|"
    r"\.agents/skills/|skills/|\.baton/|\.baton\.toml$|"
    r".*lock.*|pnpm-lock\.yaml$|package-lock\.json$|Cargo\.lock$|"
    r"go\.sum$|gradle\.lockfile$)"
)


def parse_locks(body):
    """Returns lock globs parsed from one issue body."""
    match = re.search(
        r"^#{1,6}\s*Locks\s*$\n(.*?)(?=^#{1,6}\s+|\Z)",
        body,
        re.I | re.M | re.S,
    )
    segment = match.group(1) if match else ""
    if not segment:
        match = re.search(
            r"^locks?\s*:\s*$\n(.*?)(?=^\S[^-\s]|\Z)",
            body,
            re.I | re.M | re.S,
        )
        segment = match.group(1) if match else ""
    locks = []
    for line in segment.splitlines():
        cleaned = line.strip().lstrip("-*").strip().strip("`").strip()
        cleaned = cleaned.lstrip("./")
        if cleaned:
            locks.append(cleaned)
    return tuple(locks)


def glob_regex(pattern):
    """Returns the anchored regex for one lock glob."""
    parts = []
    index = 0
    while index < len(pattern):
        if pattern.startswith("**/", index):
            parts.append("(?:.*/)?")
            index += 3
        elif pattern.startswith("/**", index) and index + 3 == len(pattern):
            parts.append("(?:/.*)?")
            index += 3
        elif pattern.startswith("**", index):
            parts.append(".*")
            index += 2
        elif pattern[index] == "*":
            parts.append("[^/]*")
            index += 1
        elif pattern[index] == "?":
            parts.append("[^/]")
            index += 1
        else:
            parts.append(re.escape(pattern[index]))
            index += 1
    return "^" + "".join(parts) + "$"


def glob_matches(path, pattern):
    """Returns whether one path matches one glob pattern."""
    cleaned = path.strip().lstrip("./")
    return re.match(glob_regex(pattern), cleaned) is not None


def parse_labels(raw):
    """Returns the exact label set from one comma-separated value."""
    return {
        part.strip() for part in str(raw or "").split(",") if part.strip()
    }


def is_infra_path(path):
    """Returns whether one changed path is an infrastructure path."""
    return INFRA_PATTERN.search(str(path)) is not None


def run_gh(argv):
    """Returns stdout from one gh call."""
    result = subprocess.run(
        ["gh", *argv], capture_output=True, text=True, check=False
    )
    if result.returncode != 0:
        print(f"gh {argv[0]} failed; expected exit code 0.")
        return None
    return result.stdout


def main():
    """Checks every PR file against the linked issue locks."""
    body = os.environ.get("PR_BODY", "")
    labels = parse_labels(os.environ.get("PR_LABELS", ""))
    allow_infra = "allow-infra" in labels
    match = re.search(r"Closes #(\d+)", body)
    if not match:
        if allow_infra:
            print("Skipping lock check: allow-infra label is present.")
            return 0
        print(
            "The PR body is missing Closes #<issue-id>; "
            "expected a linked issue."
        )
        return 1
    issue_id = match.group(1)
    issue_body = run_gh(
        ["issue", "view", issue_id, "--json", "body", "--jq", ".body"]
    )
    if issue_body is None:
        return 1
    locks = parse_locks(issue_body)
    files_text = run_gh(
        ["pr", "diff", os.environ.get("PR_NUMBER", ""), "--name-only"]
    )
    if files_text is None:
        return 1
    files = [line.strip() for line in files_text.splitlines() if line.strip()]
    if not allow_infra:
        protected = [path for path in files if is_infra_path(path)]
        for path in protected:
            print(f"File requires allow-infra label: {path}")
        if protected:
            return 1
    out_of_scope = [
        path
        for path in files
        if not any(glob_matches(path, lock) for lock in locks)
    ]
    for path in out_of_scope:
        print(f"File outside issue locks: {path}")
    if out_of_scope:
        return 1
    print("Lock check passed.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
