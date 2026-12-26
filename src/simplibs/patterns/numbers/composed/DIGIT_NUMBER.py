from simplibs.regex import Regex, EXACTLY
# Outers
from ...characters import DECIMAL_DIGIT
# Inners
from ._validations import raise_zero_digit_count_error


def DIGIT_NUMBER(count: int) -> Regex:
    """Build a regex expression matching a number made of an exact count of digits.

    Init Params:
        count (int): The exact number of digits, at least 1.

    Pattern:
        Exactly `count` ASCII digits (leading zeros allowed).

    Example:
        pattern = DIGIT_NUMBER(3)
        # Regex: [0-9]{3}
        # Matches: "123", "007"
        # Does not match: "12", "1234", "abc"
    """

    # 1. Zero digits would match the empty text
    if count == 0:
        raise_zero_digit_count_error(count)

    # 2. Exactly `count` digits
    return EXACTLY(DECIMAL_DIGIT, count)

