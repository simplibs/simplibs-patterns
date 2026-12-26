from simplibs.regex import Regex
# Outers
from ..._validations import validate_regex_argument
from ...characters import COMMA
# Inners
from .DELIMITED_BY import DELIMITED_BY


def LIST_OF(item: Regex, separator: Regex = COMMA) -> Regex:
    """Build a regex expression matching a list of items, comma-separated by default.

    Init Params:
        item (Regex): The expression for a single item.
        separator (Regex): The expression between items (default `COMMA`).

    Pattern:
        One or more `item`s separated by `separator`.

    Example:
        pattern = LIST_OF(INTEGER)
        # Regex: [0-9]+(?:,[0-9]+)*
        # Matches: "1", "1,2,3", "42,7"
        # Does not match: "", "1,", "1,,2", "1 2"
    """

    # 1. Only regex expressions can be composed
    validate_regex_argument(item, "item")
    validate_regex_argument(separator, "separator")

    # 2. Compose the term
    return DELIMITED_BY(item, separator)

