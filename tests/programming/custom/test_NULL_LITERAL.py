from typing import Any
import pytest
from simplibs.exception import ParamError
from simplibs.regex import RegexPattern
from simplibs.regex.testing import assert_pattern
from simplibs.patterns import SimplibsPatternsError
from simplibs.patterns.programming import Language, NULL_LITERAL


def test_null_literal_python_matches_only_its_form(subtests: Any) -> None:
    assert_pattern(
        subtests,
        NULL_LITERAL(Language.PYTHON),
        r"\bNone\b",
        matches=["None"],
        non_matches=["null", "nullable", "", "None\n", " None", "None "],
        verbose=False,
    )


def test_null_literal_javascript_matches_only_its_form(subtests: Any) -> None:
    assert_pattern(
        subtests,
        NULL_LITERAL(Language.JAVASCRIPT),
        r"\bnull\b",
        matches=["null"],
        non_matches=["None", "nullable", "", "null\n", " null", "null "],
        verbose=False,
    )


@pytest.mark.parametrize("language", ["python", None, 1, []])
def test_null_literal_refuses_what_is_not_a_language(language: Any) -> None:
    with pytest.raises(ParamError) as caught:
        NULL_LITERAL(language)

    assert caught.value.error_name == "PATTERNS_LANGUAGE_INVALID_ERROR"
    assert isinstance(caught.value, SimplibsPatternsError)
    assert isinstance(caught.value, TypeError)


@pytest.mark.parametrize("language", list(Language))
def test_null_literal_covers_every_language(language: Language) -> None:
    assert RegexPattern(NULL_LITERAL(language)).compiled.pattern
