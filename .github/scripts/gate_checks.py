#!/usr/bin/env python3
"""Runs the trusted project check command configured in base .baton.toml."""

import argparse
import shlex
import subprocess
import sys
import tomllib
from pathlib import Path

DEFAULT_CHECK = "./scripts/dev-check"


def read_check_command(path: Path = Path(".baton.toml")):
    """Returns the configured check command text."""
    if not path.exists():
        return DEFAULT_CHECK
    data = tomllib.loads(path.read_text(encoding="utf-8"))
    value = data.get("check_cmd", DEFAULT_CHECK)
    if not isinstance(value, str) or not value.strip():
        return DEFAULT_CHECK
    return value.strip()


def main(argv=None):
    """Runs the configured check command without a shell."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--config",
        default=".baton.toml",
        help="Trusted project config path (default: .baton.toml).",
    )
    args = parser.parse_args(argv)
    argv_command = shlex.split(read_check_command(Path(args.config)))
    if not argv_command:
        print("The check command is empty; expected a non-empty command.")
        return 1
    result = subprocess.run(argv_command, check=False)
    return result.returncode


if __name__ == "__main__":
    sys.exit(main())
