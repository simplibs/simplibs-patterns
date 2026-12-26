from simplibs.exception import ParamError
# Outers
from ...exceptions import SimplibsPatternsError
from ..enums.Language import Language


def validate_language(language: Language) -> None:
    """Check that the argument of a language-dependent factory is a member of `Language`.

    Args:
        language: The value passed to the factory.

    Raises:
        ParamError: If `language` is not a `Language` member (also catchable as
            `SimplibsPatternsError` and `TypeError`).
    """

    # 1. Only a member of the enum selects a table
    if isinstance(language, Language):
        return

    # 2. Raise the card
    raise ParamError(
        error_name="PATTERNS_LANGUAGE_INVALID_ERROR",
        label="language",
        value=language,
        expected="a member of the Language enum",
        problem="The programming language must be given as a Language member.",
        how_to_fix="Pass Language.PYTHON or Language.JAVASCRIPT.",
        exception=(SimplibsPatternsError, TypeError),
    )


_DESIGN_NOTES = """
# validate_language — the Entrance of the Language Factories

## Purpose
The check is explicit so that a wrong argument (e.g. the string "python") does not surface as a
bare `KeyError` from the lookup table of a factory.
"""
