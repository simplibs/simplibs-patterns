from typing import Any
import pytest
from simplibs.exception import ParamError
from simplibs.regex import Literal
from simplibs.regex.testing import assert_pattern
from simplibs.patterns import SimplibsPatternsError
from simplibs.patterns.characters import COMMA
from simplibs.patterns.identifiers import IDENTIFIER
from simplibs.patterns.numbers import INTEGER
from simplibs.patterns.structured import DELIMITED_BY


def test_delimited_by_matches_only_its_form(subtests: Any) -> None:
    assert_pattern(
        subtests,
        DELIMITED_BY(IDENTIFIER, Literal('/')),
        "[a-zA-Z_][a-zA-Z0-9_]*(?:/[a-zA-Z_][a-zA-Z0-9_]*)*",
        matches=["usr", "usr/local/bin"],
        non_matches=["/usr", "usr/", "usr//bin", "", "usr\n", " usr", "usr "],
        verbose=False,
    )


@pytest.mark.parametrize("arguments", [("a", COMMA), (INTEGER, ",")])
def test_delimited_by_refuses_what_is_not_a_regex(arguments: tuple) -> None:
    with pytest.raises(ParamError) as caught:
        DELIMITED_BY(*arguments)

    assert caught.value.error_name == "PATTERNS_REGEX_ARGUMENT_INVALID_ERROR"
    assert isinstance(caught.value, SimplibsPatternsError)
    assert isinstance(caught.value, TypeError)
