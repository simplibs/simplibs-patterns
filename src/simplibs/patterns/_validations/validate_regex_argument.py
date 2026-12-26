from typing import Any
from simplibs.exception import ParamError
from simplibs.regex import Regex
# Outers
from ..exceptions import SimplibsPatternsError


def validate_regex_argument(
    value: Any,
    name: str,
) -> None:
    """Check that an argument of a factory is a regex expression.

    Args:
        value: The value passed to the factory.
        name: The name of the parameter, shown on the card.

    Raises:
        ParamError: If `value` is not a `Regex` (also catchable as `SimplibsPatternsError` and
            `TypeError`).
    """

    # 1. Every node of simplibs-regex is a Regex
    if isinstance(value, Regex):
        return

    # 2. Raise the card
    raise ParamError(
        error_name="PATTERNS_REGEX_ARGUMENT_INVALID_ERROR",
        label=name,
        value=value,
        expected="a regex expression (Regex)",
        problem="A term can only be composed from regex expressions.",
        how_to_fix=(
            "Pass a term of the library, such as INTEGER.",
            "Wrap a plain text in Literal(...) from simplibs.regex.",
        ),
        exception=(SimplibsPatternsError, TypeError),
    )


_DESIGN_NOTES = """
# validate_regex_argument — the Entrance of the Composing Factories

## Purpose
Refuses a wrong argument where the caller passed it. Without it, a plain string would fail deep
inside the composition with a bare `TypeError` about the `+` operator.

## One Validator, One Code
Shared by the factories of several domains; the `label` of the card says which argument failed.
"""
