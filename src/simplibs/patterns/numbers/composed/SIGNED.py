from simplibs.regex import Regex, OPTIONAL
# Outers
from ..._validations import validate_regex_argument
from ...characters import SIGN


def SIGNED(number: Regex) -> Regex:
    """Build a regex expression matching the given number preceded by an optional sign.

    Init Params:
        number (Regex): The unsigned number expression to allow a sign in front of.

    Pattern:
        1. An optional `SIGN` (`+` or `-`).
        2. The `number` expression.

    Example:
        pattern = SIGNED(INTEGER)
        # Regex: [+\\-]?[0-9]+
        # Matches: "42", "-42", "+42"
        # Does not match: "--1", "- 1", "", "4-2"
    """

    # 1. Only regex expressions can be composed
    validate_regex_argument(number, "number")

    # 2. Compose the term
    return OPTIONAL(SIGN) + number

