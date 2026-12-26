from typing import Any
from simplibs.regex.testing import assert_pattern
from simplibs.patterns.text import PREFIXED_TEXT


def test_prefixed_text_matches_only_its_form(subtests: Any) -> None:
    assert_pattern(
        subtests,
        PREFIXED_TEXT('log:'),
        "log:.*",
        matches=["log: started", "log:"],
        non_matches=["info: started", "", "log: started\n", " log: started"],
        verbose=False,
    )
