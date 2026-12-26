from typing import Any
import pytest
from simplibs.exception import ParamError
from simplibs.regex import RegexPattern
from simplibs.regex.testing import assert_pattern
from simplibs.patterns import SimplibsPatternsError
from simplibs.patterns.programming import BOOLEAN_LITERAL, Language


def test_boolean_literal_python_matches_only_its_form(subtests: Any) -> None:
    assert_pattern(
        subtests,
        BOOLEAN_LITERAL(Language.PYTHON),
        r"\bTrue\b|\bFalse\b",
        matches=["True", "False"],
        non_matches=["true", "false", "Truely", "", "True\n", " True", "True "],
        verbose=False,
    )


def test_boolean_literal_javascript_matches_only_its_form(subtests: Any) -> None:
    assert_pattern(
        subtests,
        BOOLEAN_LITERAL(Language.JAVASCRIPT),
        r"\btrue\b|\bfalse\b",
        matches=["true", "false"],
        non_matches=["True", "False", "", "true\n", " true", "true "],
        verbose=False,
    )


@pytest.mark.parametrize("language", ["python", None, 1, []])
def test_boolean_literal_refuses_what_is_not_a_language(language: Any) -> None:
    with pytest.raises(ParamError) as caught:
        BOOLEAN_LITERAL(language)

    assert caught.value.error_name == "PATTERNS_LANGUAGE_INVALID_ERROR"
    assert isinstance(caught.value, SimplibsPatternsError)
    assert isinstance(caught.value, TypeError)


@pytest.mark.parametrize("language", list(Language))
def test_boolean_literal_covers_every_language(language: Language) -> None:
    assert RegexPattern(BOOLEAN_LITERAL(language)).compiled.pattern
