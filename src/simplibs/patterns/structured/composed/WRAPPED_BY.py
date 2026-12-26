from simplibs.regex import Regex
# Outers
from ..._validations import validate_regex_argument


def WRAPPED_BY(
    item: Regex,
    opening: Regex,
    closing: Regex,
) -> Regex:
    """Build a regex expression matching an item wrapped between an opening and a closing expression.

    Init Params:
        item (Regex): The wrapped expression.
        opening (Regex): The expression before the item.
        closing (Regex): The expression after the item.

    Pattern:
        `opening`, then `item`, then `closing`.

    Example:
        pattern = WRAPPED_BY(INTEGER, Literal("<"), Literal(">"))
        # Regex: <[0-9]+>
        # Matches: "<42>"
        # Does not match: "42", "<>", "<42"
    """

    # 1. Only regex expressions can be composed
    validate_regex_argument(item, "item")
    validate_regex_argument(opening, "opening")
    validate_regex_argument(closing, "closing")

    # 2. Compose the term
    return opening + item + closing

