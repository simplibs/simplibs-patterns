from typing import Any
import pytest
from simplibs.exception import ParamError
from simplibs.regex import RegexPattern
from simplibs.regex.testing import assert_pattern
from simplibs.patterns import SimplibsPatternsError
from simplibs.patterns.programming import KEYWORD, Language


def test_keyword_python_matches_only_its_form(subtests: Any) -> None:
    assert_pattern(
        subtests,
        KEYWORD(Language.PYTHON),
        r"\b(?:False|None|True|and|as|assert|async|await|break|class|continue|def|del|elif|else|except|finally|for|from|global|if|import|in|is|lambda|nonlocal|not|or|pass|raise|return|try|while|with|yield)\b",
        matches=["def", "lambda", "return"],
        non_matches=["define", "x = 1", "", "def\n", " def", "def "],
        verbose=False,
    )


def test_keyword_javascript_matches_only_its_form(subtests: Any) -> None:
    assert_pattern(
        subtests,
        KEYWORD(Language.JAVASCRIPT),
        r"\b(?:async|await|break|case|catch|class|const|continue|debugger|default|delete|do|else|enum|export|extends|false|finally|for|function|if|import|in|instanceof|let|new|null|return|static|super|switch|this|throw|true|try|typeof|var|void|while|with|yield)\b",
        matches=["function", "const", "return", "enum", "null", "true", "false"],
        non_matches=["functional", "x = 1", "nullable", "None", "", "function\n", " function", "function "],
        verbose=False,
    )


@pytest.mark.parametrize("language", ["python", None, 1, []])
def test_keyword_refuses_what_is_not_a_language(language: Any) -> None:
    with pytest.raises(ParamError) as caught:
        KEYWORD(language)

    assert caught.value.error_name == "PATTERNS_LANGUAGE_INVALID_ERROR"
    assert isinstance(caught.value, SimplibsPatternsError)
    assert isinstance(caught.value, TypeError)


@pytest.mark.parametrize("language", list(Language))
def test_keyword_covers_every_language(language: Language) -> None:
    assert RegexPattern(KEYWORD(language)).compiled.pattern
