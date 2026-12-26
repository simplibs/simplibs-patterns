from typing import Any
import pytest
from simplibs.regex import RegexPattern
from simplibs.regex.testing import assert_pattern
from simplibs.patterns.numbers import NON_NEGATIVE


def test_non_negative_matches_only_its_form(subtests: Any) -> None:
    assert_pattern(
        subtests,
        NON_NEGATIVE,
        r"\+?0*[1-9][0-9]*|[+\-]?0+",
        matches=["0", "5", "+5"],
        non_matches=["-5", "", "1.5", "0\n", " 0", "0 ", "٣"],
        verbose=False,
    )


@pytest.mark.parametrize("text", ["007", "00"])
def test_non_negative_search_takes_the_whole_number(text: str) -> None:
    assert RegexPattern(NON_NEGATIVE).search(text).group() == text
