"""
Tests for the major version tag check.

Copyright (C) 2026 "Daniel Mizsak" <daniel@mizsak.com>
"""

from typing import TYPE_CHECKING

import pytest

from workflows.check_release import cli, is_latest_release, parse_version

if TYPE_CHECKING:
    from pathlib import Path


@pytest.mark.parametrize(
    "tag",
    [
        pytest.param("1.2.3", id="missing-prefix"),
        pytest.param("v1.2", id="missing-patch"),
        pytest.param("v1.x.3", id="non-numeric"),
        pytest.param("v04.2.0", id="leading-zero-major"),
        pytest.param("v4.02.0", id="leading-zero-minor"),
        pytest.param("v4.2.00", id="leading-zero-patch"),
        pytest.param("v\N{FULLWIDTH DIGIT FOUR}.2.0", id="unicode-digit"),
        pytest.param("v1.2.3-rc.1", id="prerelease"),
    ],
)
def test_parse_version__rejects_invalid_tag(tag: str) -> None:
    result = parse_version(tag)

    assert result is None


@pytest.mark.parametrize(
    ("tag", "expected"),
    [
        pytest.param("v4.10.2", (4, 10, 2), id="double-digit-minor"),
        pytest.param("v0.0.0", (0, 0, 0), id="zero-components"),
    ],
)
def test_parse_version__returns_numeric_components(tag: str, expected: tuple[int, int, int]) -> None:
    result = parse_version(tag)

    assert result == expected


def test_is_latest_release__rejects_invalid_current_tag() -> None:
    with pytest.raises(ValueError, match="Release tag must match"):
        is_latest_release("v4", ["v4"])


@pytest.mark.parametrize(
    "tags",
    [
        pytest.param([], id="empty"),
        pytest.param(["invalid"], id="malformed"),
        pytest.param(["v4.0.0"], id="missing-current"),
    ],
)
def test_is_latest_release__requires_current_release_in_input(tags: list[str]) -> None:
    with pytest.raises(ValueError, match="Current release missing"):
        is_latest_release("v4.1.0", tags)


@pytest.mark.parametrize(
    ("current", "newer"),
    [
        pytest.param("v4.0.1", "v4.1.0", id="maintenance-release"),
        pytest.param("v4.9.0", "v4.10.0", id="double-digit-minor"),
        pytest.param("v4.1.9", "v4.1.10", id="double-digit-patch"),
    ],
)
def test_is_latest_release__rejects_older_release(current: str, newer: str) -> None:
    result = is_latest_release(current, [current, newer])

    assert result is False


@pytest.mark.parametrize(
    "tags",
    [
        pytest.param(["v4.1.0"], id="first-release"),
        pytest.param(["v4.0.0", "v4.1.0"], id="latest-in-series"),
        pytest.param(["v5.0.0", "v4.1.0"], id="different-major"),
        pytest.param(["v4.2.0-rc.1", "v4.1.0"], id="prerelease"),
        pytest.param(["v04.2.0", "v4.1.0"], id="noncanonical-major"),
    ],
)
def test_is_latest_release__accepts_latest_in_series(tags: list[str]) -> None:
    result = is_latest_release("v4.1.0", tags)

    assert result is True


def test_cli__emits_major_tag_from_file(tmp_path: Path, capsys: pytest.CaptureFixture[str]) -> None:
    tags_file = tmp_path / "releases.txt"
    tags_file.write_text("v4.0.0\nv4.1.0\n", encoding="utf-8")

    cli(["v4.1.0", "--tags-file", str(tags_file)])
    result = capsys.readouterr()

    assert result.out == "v4\n"


def test_cli__skips_older_release_from_file(tmp_path: Path, capsys: pytest.CaptureFixture[str]) -> None:
    tags_file = tmp_path / "releases.txt"
    tags_file.write_text("v4.0.0\nv4.1.0\n", encoding="utf-8")

    cli(["v4.0.0", "--tags-file", str(tags_file)])
    result = capsys.readouterr()

    assert result.out == ""
    assert "Skipping v4.0.0" in result.err
