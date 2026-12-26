class SimplibsPatternsError(Exception):
    """Marks every exception raised by simplibs-patterns.

    It is mixed into each error card the library raises, so a caller can catch everything that came
    from this library with one `except SimplibsPatternsError`. A refusal made by `simplibs-regex`
    while a term is built carries the mark of that library instead.
    """


_DESIGN_NOTES = """
# SimplibsPatternsError — Origin Marker of simplibs-patterns

## Purpose
A tag that says "this exception came from simplibs-patterns".

## A Marker, Not a Card
It inherits only from `Exception` and has no body. The cards carry the logic of `simplibs-exception`;
each is raised with `exception=(SimplibsPatternsError, <builtin>)`.
"""
