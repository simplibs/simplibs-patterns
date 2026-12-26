from typing import Any
from simplibs.regex.testing import assert_pattern
from simplibs.patterns.text import TEXT_BEFORE


def test_text_before_matches_only_its_form(subtests: Any) -> None:
    assert_pattern(
        subtests,
        TEXT_BEFORE('='),
        ".+?(?==)",
        finds={
            "key=value": "key",
            "value": None,
        },
        verbose=False,
    )
