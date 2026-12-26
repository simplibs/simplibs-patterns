from typing import Any
import pytest
from simplibs.exception import ParamError
from simplibs.regex import RegexPattern
from simplibs.regex.testing import assert_pattern
from simplibs.patterns import SimplibsPatternsError
from simplibs.patterns.programming import COMMENT, Language


def test_comment_python_matches_only_its_form(subtests: Any) -> None:
    assert_pattern(
        subtests,
        COMMENT(Language.PYTHON),
        r"\#.*",
        matches=["# set x"],
        non_matches=["x = 1", "", "# set x\n", " # set x"],
        verbose=False,
    )


def test_comment_javascript_matches_only_its_form(subtests: Any) -> None:
    assert_pattern(
        subtests,
        COMMENT(Language.JAVASCRIPT),
        r"//.*|/\*(?:(?!\*/)[\s\S])*\*/",
        matches=["// set x", "/* a */", "/* a\n * b\n */", "/**/"],
        non_matches=["x = 1", "/* open", "# x", "/* a */ x /* b */", "", "// set x\n", " // set x"],
        finds={
            "x = 1 /* one */ + 2 /* two */": "/* one */",
            "a // b": "// b",
        },
        verbose=False,
    )


@pytest.mark.parametrize("language", ["python", None, 1, []])
def test_comment_refuses_what_is_not_a_language(language: Any) -> None:
    with pytest.raises(ParamError) as caught:
        COMMENT(language)

    assert caught.value.error_name == "PATTERNS_LANGUAGE_INVALID_ERROR"
    assert isinstance(caught.value, SimplibsPatternsError)
    assert isinstance(caught.value, TypeError)


@pytest.mark.parametrize("language", list(Language))
def test_comment_covers_every_language(language: Language) -> None:
    assert RegexPattern(COMMENT(language)).compiled.pattern
