#!/usr/bin/env python3
"""Checks the PR title against the closed naming rules."""

import os
import re
import sys

MAX_TITLE_LEN = 55
TITLE_PATTERN = re.compile(
    r"^(feat|fix|refac|test|chore|spec)"
    r"\([a-z0-9_-]+\): [^A-Z].*[^.]$"
)


def check_title(title):
    """Returns whether one title passes naming rules."""
    if len(title) > MAX_TITLE_LEN:
        print(
            f"PR title is too long: {len(title)} characters "
            f"(maximum {MAX_TITLE_LEN})."
        )
        return False
    if title.endswith("."):
        print("PR title must not end with a period.")
        return False
    subject = title.split("): ", 1)[1] if ": " in title else ""
    if not TITLE_PATTERN.match(title) or (subject and subject[0].isupper()):
        print(
            "PR title must match <type>(<scope>): <lowercase subject>: "
            f"{title}"
        )
        return False
    print(f"PR title is valid: {title}")
    return True


def main():
    """Checks the PR title from the environment."""
    title = os.environ.get("PR_TITLE", "")
    return 0 if check_title(title) else 1


if __name__ == "__main__":
    sys.exit(main())
