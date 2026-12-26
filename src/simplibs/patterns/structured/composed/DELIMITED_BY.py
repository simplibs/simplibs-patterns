from simplibs.regex import Regex, ZERO_OR_MORE
# Outers
from ..._validations import validate_regex_argument


def DELIMITED_BY(item: Regex, delimiter: Regex) -> Regex:
    """Build a regex expression matching one or more items separated by a delimiter.

    Init Params:
        item (Regex): The expression for a single item.
        delimiter (Regex): The expression that separates items.

    Pattern:
        1. One `item`.
        2. Any number of (`delimiter`, `item`) pairs.

    Example:
        pattern = DELIMITED_BY(WORD, Literal("/"))
        # Regex: \\w+(?:/\\w+)*
        # Matches: "usr", "usr/local/bin"
        # Does not match: "/usr", "usr/", "usr//bin", ""
    """

    # 1. Only regex expressions can be composed
    validate_regex_argument(item, "item")
    validate_regex_argument(delimiter, "delimiter")

    # 2. Compose the term
    return item + ZERO_OR_MORE(delimiter + item)

