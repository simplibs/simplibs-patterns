from typing import Any
from simplibs.regex.testing import assert_pattern
from simplibs.patterns.formats import SHA256


def test_sha256_matches_only_its_form(subtests: Any) -> None:
    assert_pattern(
        subtests,
        SHA256,
        "[0-9a-fA-F]{64}",
        matches=["e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855"],
        non_matches=[
            "e3b0c44298fc1c14",
            "",
            "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855\n",
            " e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855",
            "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855 ",
            "e٣b٣c٣٣٣٣٣fc٣c٣٣٣afbf٣c٣٣٣٣fb٣٣٣٣٣ae٣٣e٣٣٣٣b٣٣٣ca٣٣٣٣٣٣b٣٣٣٣b٣٣٣",
        ],
        verbose=False,
    )
