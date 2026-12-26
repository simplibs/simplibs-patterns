from typing import Any
import pytest
from simplibs.exception import ParamError
from simplibs.regex.testing import assert_pattern
from simplibs.patterns import SimplibsPatternsError
from simplibs.patterns.numbers import DIGIT_NUMBER


def test_digit_number_matches_only_its_form(subtests: Any) -> None:
    assert_pattern(
        subtests,
        DIGIT_NUMBER(3),
        "[0-9]{3}",
        matches=["123", "007"],
        non_matches=["12", "1234", "abc", "", "123\n", " 123", "123 ", "٣٣٣"],
        verbose=False,
    )


def test_digit_number_refuses_zero_digits() -> None:
    with pytest.raises(ParamError) as caught:
        DIGIT_NUMBER(0)

    assert caught.value.error_name == "PATTERNS_DIGIT_COUNT_ZERO_ERROR"
    assert isinstance(caught.value, SimplibsPatternsError)
    assert isinstance(caught.value, ValueError)
