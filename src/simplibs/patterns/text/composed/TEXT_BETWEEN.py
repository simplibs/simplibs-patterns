from simplibs.regex import (
    Regex,
    Literal,
    NEGATIVE_LOOKAHEAD,
    ANY,
    ZERO_OR_MORE,
)


def TEXT_BETWEEN(opening: str, closing: str) -> Regex:
    """Build a regex expression matching text enclosed by an opening and a closing string.

    Init Params:
        opening (str): The text that starts the enclosed part.
        closing (str): The text that ends the enclosed part.

    Pattern:
        1. The literal `opening`.
        2. Any characters that do not begin the `closing` string.
        3. The literal `closing`.

    Notes:
        Takes the nearest closing string, so `a <b> c <d>` yields `<b>`, not everything up to the last `>`.
        The delimiters are part of the match.

    Example:
        pattern = TEXT_BETWEEN("<", ">")
        # Regex: <(?:(?!>).)*>
        # Finds "<b>" in "a <b> c <d>"
        # No match in: "no brackets"
    """
    # The lookahead keeps `closing` out of the body, so `fullmatch` cannot join two enclosed parts into one
    return Literal(opening) + ZERO_OR_MORE(NEGATIVE_LOOKAHEAD(Literal(closing)) + ANY) + Literal(closing)


_DESIGN_NOTES = """
# TEXT_BETWEEN — a Body Without the Closing String

## Purpose
Text between two markers. A lazy `.*?` finds the same with `search`, but `fullmatch` would stretch
it over `<a> x <b>`.
"""
