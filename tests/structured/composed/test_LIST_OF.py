from typing import Any
import pytest
from simplibs.exception import ParamError
from simplibs.regex.testing import assert_pattern
from simplibs.patterns import SimplibsPatternsError
from simplibs.patterns.numbers import INTEGER
from simplibs.patterns.structured import LIST_OF


def test_list_of_matches_only_its_form(subtests: Any) -> None:
    assert_pattern(
        subtests,
        LIST_OF(INTEGER),
        "[0-9]+(?:,[0-9]+)*",
        matches=["1", "1,2,3", "42,7"],
        non_matches=["", "1,", "1,,2", "1 2", "1\n", " 1", "1 ", "٣"],
        verbose=False,
    )


@pytest.mark.parametrize("arguments", [("a",), (INTEGER, ",")])
def test_list_of_refuses_what_is_not_a_regex(arguments: tuple) -> None:
    with pytest.raises(ParamError) as caught:
        LIST_OF(*arguments)

    assert caught.value.error_name == "PATTERNS_REGEX_ARGUMENT_INVALID_ERROR"
    assert isinstance(caught.value, SimplibsPatternsError)
    assert isinstance(caught.value, TypeError)
