from typing import Any
import pytest
from simplibs.exception import ParamError
from simplibs.exception.testing import assert_exception_function
from simplibs.patterns import SimplibsPatternsError
from simplibs.patterns.numbers.composed._validations import raise_zero_digit_count_error


@pytest.mark.parametrize("value", [0], ids=["zero"])
def test_raise_zero_digit_count_error_contract(subtests: Any, value: int) -> None:
    exc = assert_exception_function(
        subtests,
        raise_zero_digit_count_error,
        invalid_params=(value,),
        exception_type=ParamError,
        error_name="PATTERNS_DIGIT_COUNT_ZERO_ERROR",
        label="count",
        value=value,
        expected="an int of at least 1",
        problem="A number cannot be made of zero digits.",
        how_to_fix="Pass the number of digits, 1 or more.",
        exception=(SimplibsPatternsError, ValueError),
        verbose=False,
    )

    assert isinstance(exc, SimplibsPatternsError)
    assert isinstance(exc, ValueError)
