from simplibs.regex import Regex, ONE_OR_MORE
# Outers
from ..._validations import validate_regex_argument


def SEQUENCE_OF(item: Regex) -> Regex:
    """Build a regex expression matching one or more consecutive items without separators.

    Init Params:
        item (Regex): The expression to repeat.

    Pattern:
        `item` repeated one or more times.

        Example:
        pattern = SEQUENCE_OF(Literal("ab"))
        # Regex: (?:ab)+
        # Matches: "ab", "ababab"
        # Does not match: "", "aba"
    """

    # 1. Only regex expressions can be composed
    validate_regex_argument(item, "item")

    # 2. Compose the term
    return ONE_OR_MORE(item)


_DESIGN_NOTES = """
# SEQUENCE_OF — Repetition of a Term

## Purpose
One or more occurrences in a row. The item is wrapped by `ONE_OR_MORE`, never followed by a bare
`+`: after an already quantified item that would change the meaning.
"""
