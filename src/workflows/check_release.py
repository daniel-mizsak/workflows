"""
Decide whether a published release should update its major version tag.

Copyright (C) 2026 "Daniel Mizsak" <daniel@mizsak.com>
"""

import argparse
import sys
from pathlib import Path


def parse_version(tag: str) -> tuple[int, int, int] | None:
    """Parse a vMAJOR.MINOR.PATCH tag with ASCII digits and no leading zeros."""
    if not tag.startswith("v") or not tag.isascii():
        return None

    parts = tag[1:].split(".")
    if any(not part.isdecimal() or (part != "0" and part.startswith("0")) for part in parts):
        return None

    match parts:
        case [major, minor, patch]:
            return int(major), int(minor), int(patch)
        case _:
            return None


def is_latest_release(current_tag: str, tags: list[str]) -> bool:
    """Return whether the current tag is the latest published release in its major series.

    Raises:
        ValueError: If the current tag is invalid or missing from the published releases.
    """
    current = parse_version(current_tag)
    if current is None:
        message = "Release tag must match vMAJOR.MINOR.PATCH using ASCII digits without leading zeros, e.g. v1.2.3"
        raise ValueError(message)
    if current_tag not in tags:
        message = "Current release missing from the list of published stable releases."
        raise ValueError(message)

    for tag in tags:
        other = parse_version(tag)
        if other and other[0] == current[0] and other > current:
            return False
    return True


def cli(argv: list[str] | None = None) -> None:
    """Read published tags from a file and emit the major tag for an eligible release."""
    parser = argparse.ArgumentParser(description=__doc__, allow_abbrev=False)
    parser.add_argument("tag", help="Release tag to check, for example v1.2.3")
    parser.add_argument(
        "--tags-file",
        type=Path,
        required=True,
        help="UTF-8 file containing one published stable release tag per line, including the tag to check.",
    )
    args = parser.parse_args(argv)

    try:
        tags = args.tags_file.read_text(encoding="utf-8").splitlines()
        latest = is_latest_release(args.tag, tags)
    except (OSError, ValueError) as error:
        sys.exit(f"::error::{error}")

    major = args.tag.partition(".")[0]
    if latest:
        sys.stdout.write(f"{major}\n")
    else:
        sys.stderr.write(f"Skipping {args.tag} because a newer {major} release exists.\n")
