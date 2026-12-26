from typing import Any
import pytest
from simplibs.exception import ParamError
from simplibs.regex.testing import assert_pattern
from simplibs.patterns import SimplibsPatternsError
from simplibs.patterns.identifiers import IDENTIFIER
from simplibs.patterns.numbers import INTEGER
from simplibs.patterns.structured import PAIR_OF


def test_pair_of_matches_only_its_form(subtests: Any) -> None:
    assert_pattern(
        subtests,
        PAIR_OF(IDENTIFIER, INTEGER),
        "[a-zA-Z_][a-zA-Z0-9_]*=[0-9]+",
        matches=["age=42", "x=0"],
        non_matches=["age:42", "age=", "=42", "", "age=42\n", " age=42", "age=42 ", "age=٣٣"],
        verbose=False,
    )


@pytest.mark.parametrize("arguments", [("key", INTEGER), (INTEGER, "x"), (INTEGER, INTEGER, "=")])
def test_pair_of_refuses_what_is_not_a_regex(arguments: tuple) -> None:
    with pytest.raises(ParamError) as caught:
        PAIR_OF(*arguments)

    assert caught.value.error_name == "PATTERNS_REGEX_ARGUMENT_INVALID_ERROR"
    assert isinstance(caught.value, SimplibsPatternsError)
    assert isinstance(caught.value, TypeError)
