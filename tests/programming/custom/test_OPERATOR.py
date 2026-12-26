from typing import Any
import pytest
from simplibs.exception import ParamError
from simplibs.regex import RegexPattern
from simplibs.regex.testing import assert_pattern
from simplibs.patterns import SimplibsPatternsError
from simplibs.patterns.programming import Language, OPERATOR


def test_operator_python_matches_only_its_form(subtests: Any) -> None:
    assert_pattern(
        subtests,
        OPERATOR(Language.PYTHON),
        r"\*\*=|//=|>>=|<<=|!=|%=|\&=|\*\*|\*=|\+=|\-=|//|/=|:=|<<|<=|==|>=|>>|@=|\^=|\|=|%|\&|\*|\+|\-|/|<|=|>|@|\^|\||\~",
        matches=["==", "**", ":=", "//=", "@", "%", "<<="],
        non_matches=["===", "&&", "=>", "->", "a", "", "and", "==\n", " ==", "== "],
        finds={
            "a **= 2": "**=",
            "x // y": "//",
            "n % 2": "%",
            "x := 1": ":=",
        },
        verbose=False,
    )


def test_operator_javascript_matches_only_its_form(subtests: Any) -> None:
    assert_pattern(
        subtests,
        OPERATOR(Language.JAVASCRIPT),
        r">>>=|!==|\*\*=|\&\&=|<<=|===|>>=|>>>|\?\?=|\|\|=|!=|%=|\&\&|\&=|\*\*|\*=|\+\+|\+=|\-\-|\-=|/=|<<|<=|==|>=|>>|\?\.|\?\?|\^=|\|=|\|\||!|%|\&|\*|\+|\-|/|<|=|>|\^|\||\~",
        matches=["===", "!==", "&&", "||", "??=", ">>>=", "++", "?.", "%"],
        non_matches=["=>", "a", "", "typeof", ":=", "===\n", " ===", "=== "],
        finds={
            "a === b": "===",
            "x ??= y": "??=",
            "n >>>= 1": ">>>=",
            "i++": "++",
        },
        verbose=False,
    )


@pytest.mark.parametrize("language", ["python", None, 1, []])
def test_operator_refuses_what_is_not_a_language(language: Any) -> None:
    with pytest.raises(ParamError) as caught:
        OPERATOR(language)

    assert caught.value.error_name == "PATTERNS_LANGUAGE_INVALID_ERROR"
    assert isinstance(caught.value, SimplibsPatternsError)
    assert isinstance(caught.value, TypeError)


@pytest.mark.parametrize("language", list(Language))
def test_operator_covers_every_language(language: Language) -> None:
    assert RegexPattern(OPERATOR(language)).compiled.pattern
