from typing import Any
import pytest
from simplibs.exception import ParamError
from simplibs.exception.testing import assert_exception_function
from simplibs.patterns import SimplibsPatternsError
from simplibs.patterns._validations import validate_regex_argument
from simplibs.patterns.numbers import INTEGER


@pytest.mark.parametrize("value", ["a", None, 1, [INTEGER]], ids=["text", "none", "number", "list"])
def test_validate_regex_argument_contract(subtests: Any, value: Any) -> None:
    exc = assert_exception_function(
        subtests,
        validate_regex_argument,
        invalid_params=(value, "item"),
        valid_params=(INTEGER, "item"),
        exception_type=ParamError,
        error_name="PATTERNS_REGEX_ARGUMENT_INVALID_ERROR",
        label="item",
        value=value,
        expected="a regex expression (Regex)",
        problem="A term can only be composed from regex expressions.",
        how_to_fix=(
            "Pass a term of the library, such as INTEGER.",
            "Wrap a plain text in Literal(...) from simplibs.regex.",
        ),
        exception=(SimplibsPatternsError, TypeError),
        verbose=False,
    )

    assert isinstance(exc, SimplibsPatternsError)
    assert isinstance(exc, TypeError)
