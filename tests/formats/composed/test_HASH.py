from typing import Any
from simplibs.regex.testing import assert_pattern
from simplibs.patterns.formats import HASH


def test_hash_matches_only_its_form(subtests: Any) -> None:
    assert_pattern(
        subtests,
        HASH,
        "[0-9a-fA-F]{64}|[0-9a-fA-F]{40}|[0-9a-fA-F]{32}",
        matches=["d41d8cd98f00b204e9800998ecf8427e", "da39a3ee5e6b4b0d3255bfef95601890afd80709"],
        non_matches=[
            "abc",
            "d41d8cd98f00b204e9800998ecf8427",
            "",
            "d41d8cd98f00b204e9800998ecf8427e\n",
            " d41d8cd98f00b204e9800998ecf8427e",
            "d41d8cd98f00b204e9800998ecf8427e ",
            "d٣٣d٣cd٣٣f٣٣b٣٣٣e٣٣٣٣٣٣٣ecf٣٣٣٣e",
        ],
        verbose=False,
    )
