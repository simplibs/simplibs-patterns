from typing import Any
from simplibs.regex.testing import assert_pattern
from simplibs.patterns.formats import MD5


def test_md5_matches_only_its_form(subtests: Any) -> None:
    assert_pattern(
        subtests,
        MD5,
        "[0-9a-fA-F]{32}",
        matches=["d41d8cd98f00b204e9800998ecf8427e"],
        non_matches=[
            "d41d8cd98f00b204e9800998ecf8427",
            "d41d8cd98f00b204e9800998ecf8427g",
            "",
            "d41d8cd98f00b204e9800998ecf8427e\n",
            " d41d8cd98f00b204e9800998ecf8427e",
            "d41d8cd98f00b204e9800998ecf8427e ",
            "d٣٣d٣cd٣٣f٣٣b٣٣٣e٣٣٣٣٣٣٣ecf٣٣٣٣e",
        ],
        verbose=False,
    )
