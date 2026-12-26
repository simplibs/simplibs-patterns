from typing import Any
from simplibs.regex.testing import assert_pattern
from simplibs.patterns.communication import EMAIL_HEADER_VALUE


def test_email_header_value_matches_only_its_form(subtests: Any) -> None:
    assert_pattern(
        subtests,
        EMAIL_HEADER_VALUE,
        ".*",
        matches=["", "one line", "a b c"],
        non_matches=["a\nb", "\n"],
        verbose=False,
    )
