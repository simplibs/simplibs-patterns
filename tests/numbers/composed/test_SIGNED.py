from typing import Any
import pytest
from simplibs.exception import ParamError
from simplibs.regex.testing import assert_pattern
from simplibs.patterns import SimplibsPatternsError
from simplibs.patterns.numbers import INTEGER, SIGNED


def test_signed_matches_only_its_form(subtests: Any) -> None:
    assert_pattern(
        subtests,
        SIGNED(INTEGER),
        r"[+\-]?[0-9]+",
        matches=["42", "-42", "+42"],
        non_matches=["--1", "- 1", "", "4-2", "42\n", " 42", "42 ", "٣٣"],
        verbose=False,
    )


@pytest.mark.parametrize("arguments", [(1,), ("x",)])
def test_signed_refuses_what_is_not_a_regex(arguments: tuple) -> None:
    with pytest.raises(ParamError) as caught:
        SIGNED(*arguments)

    assert caught.value.error_name == "PATTERNS_REGEX_ARGUMENT_INVALID_ERROR"
    assert isinstance(caught.value, SimplibsPatternsError)
    assert isinstance(caught.value, TypeError)
