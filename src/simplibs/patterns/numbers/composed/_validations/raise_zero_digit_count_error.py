from typing import NoReturn
from simplibs.exception import ParamError
# Outers
from ....exceptions import SimplibsPatternsError


def raise_zero_digit_count_error(count: int) -> NoReturn:
    """Raise the error for a number that should be made of zero digits.

    Args:
        count: The refused count.

    Raises:
        ParamError: Always (also catchable as `SimplibsPatternsError` and `ValueError`).
    """

    # 1. Raise the card
    raise ParamError(
        error_name="PATTERNS_DIGIT_COUNT_ZERO_ERROR",
        label="count",
        value=count,
        expected="an int of at least 1",
        problem="A number cannot be made of zero digits.",
        how_to_fix="Pass the number of digits, 1 or more.",
        exception=(SimplibsPatternsError, ValueError),
    )


_DESIGN_NOTES = """
# raise_zero_digit_count_error — a Number Without Digits

## Purpose
`EXACTLY(DECIMAL_DIGIT, 0)` is a valid expression that matches the empty text, which is never what
a caller of `DIGIT_NUMBER` means. Other wrong counts are refused by `EXACTLY` itself.
"""
