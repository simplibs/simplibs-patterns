from typing import Any
from simplibs.regex.testing import assert_pattern
from simplibs.patterns.text import TEXT_AFTER


def test_text_after_matches_only_its_form(subtests: Any) -> None:
    assert_pattern(
        subtests,
        TEXT_AFTER('key='),
        "(?<=key=).+",
        finds={
            "key=value": "value",
            "value": None,
        },
        verbose=False,
    )
