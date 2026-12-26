from typing import Any
import pytest
from simplibs.exception import ParamError
from simplibs.regex import Literal
from simplibs.regex.testing import assert_pattern
from simplibs.patterns import SimplibsPatternsError
from simplibs.patterns.characters import COMMA
from simplibs.patterns.numbers import INTEGER
from simplibs.patterns.structured import WRAPPED_BY


def test_wrapped_by_matches_only_its_form(subtests: Any) -> None:
    assert_pattern(
        subtests,
        WRAPPED_BY(INTEGER, Literal('<'), Literal('>')),
        "<[0-9]+>",
        matches=["<42>"],
        non_matches=["42", "<>", "<42", "", "<42>\n", " <42>", "<42> ", "<٣٣>"],
        verbose=False,
    )


@pytest.mark.parametrize("arguments", [("a", COMMA, COMMA), (INTEGER, "<", COMMA), (INTEGER, COMMA, ">")])
def test_wrapped_by_refuses_what_is_not_a_regex(arguments: tuple) -> None:
    with pytest.raises(ParamError) as caught:
        WRAPPED_BY(*arguments)

    assert caught.value.error_name == "PATTERNS_REGEX_ARGUMENT_INVALID_ERROR"
    assert isinstance(caught.value, SimplibsPatternsError)
    assert isinstance(caught.value, TypeError)
