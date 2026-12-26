from typing import Any
from simplibs.regex.testing import assert_pattern
from simplibs.patterns.formats import SHA1


def test_sha1_matches_only_its_form(subtests: Any) -> None:
    assert_pattern(
        subtests,
        SHA1,
        "[0-9a-fA-F]{40}",
        matches=["da39a3ee5e6b4b0d3255bfef95601890afd80709"],
        non_matches=[
            "da39a3ee5e6b4b0d3255bfef95601890afd8070",
            "",
            "da39a3ee5e6b4b0d3255bfef95601890afd80709\n",
            " da39a3ee5e6b4b0d3255bfef95601890afd80709",
            "da39a3ee5e6b4b0d3255bfef95601890afd80709 ",
            "da٣٣a٣ee٣e٣b٣b٣d٣٣٣٣bfef٣٣٣٣٣٣٣٣afd٣٣٣٣٣",
        ],
        verbose=False,
    )
