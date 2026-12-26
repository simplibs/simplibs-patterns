from typing import Any
import pytest
from simplibs.exception import ParamError
from simplibs.regex import Literal
from simplibs.regex.testing import assert_pattern
from simplibs.patterns import SimplibsPatternsError
from simplibs.patterns.structured import SEQUENCE_OF


def test_sequence_of_matches_only_its_form(subtests: Any) -> None:
    assert_pattern(
        subtests,
        SEQUENCE_OF(Literal('ab')),
        "(?:ab)+",
        matches=["ab", "ababab"],
        non_matches=["", "aba", "ab\n", " ab", "ab "],
        verbose=False,
    )


@pytest.mark.parametrize("arguments", [(None,), ("a",)])
def test_sequence_of_refuses_what_is_not_a_regex(arguments: tuple) -> None:
    with pytest.raises(ParamError) as caught:
        SEQUENCE_OF(*arguments)

    assert caught.value.error_name == "PATTERNS_REGEX_ARGUMENT_INVALID_ERROR"
    assert isinstance(caught.value, SimplibsPatternsError)
    assert isinstance(caught.value, TypeError)
