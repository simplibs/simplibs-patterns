from typing import Any
import pytest
from simplibs.exception import ParamError
from simplibs.regex import RegexPattern
from simplibs.regex.testing import assert_pattern
from simplibs.patterns import SimplibsPatternsError
from simplibs.patterns.programming import Language, STRING_LITERAL


def test_string_literal_python_matches_only_its_form(subtests: Any) -> None:
    assert_pattern(
        subtests,
        STRING_LITERAL(Language.PYTHON),
        '\'\'\'(?:(?!\'\'\')(?:[^\\\\]|\\\\[\\s\\S]))*\'\'\'|"""(?:(?!""")(?:[^\\\\]|\\\\[\\s\\S]))*"""|\'(?:[^\'\\\\\\n]|\\\\.)*\'|"(?:[^"\\\\\\n]|\\\\.)*"',
        matches=[
            "'hi'",
            '"a \\" b"',
            "''",
            '""',
            '"""doc"""',
            "'''doc'''",
            '"""two\nlines"""',
            '""" say "hi" """',
            '"""a \\""" b"""',
        ],
        non_matches=[
            "x = 1",
            "'open",
            '"""open',
            '"two\nlines"',
            '"""a""" + """b"""',
            "'''a''' '''b'''",
            "",
            "'hi'\n",
            " 'hi'",
            "'hi' ",
        ],
        finds={
            'x = """doc""" + "b"': '"""doc"""',
        },
        verbose=False,
    )


def test_string_literal_javascript_matches_only_its_form(subtests: Any) -> None:
    assert_pattern(
        subtests,
        STRING_LITERAL(Language.JAVASCRIPT),
        '\'(?:[^\'\\\\\\n]|\\\\.)*\'|"(?:[^"\\\\\\n]|\\\\.)*"|`(?:[^`\\\\]|\\\\.)*`',
        matches=["'hi'", '"a \\" b"', "`template`"],
        non_matches=["x = 1", "'open", "", "'hi'\n", " 'hi'", "'hi' "],
        verbose=False,
    )


@pytest.mark.parametrize("language", ["python", None, 1, []])
def test_string_literal_refuses_what_is_not_a_language(language: Any) -> None:
    with pytest.raises(ParamError) as caught:
        STRING_LITERAL(language)

    assert caught.value.error_name == "PATTERNS_LANGUAGE_INVALID_ERROR"
    assert isinstance(caught.value, SimplibsPatternsError)
    assert isinstance(caught.value, TypeError)


@pytest.mark.parametrize("language", list(Language))
def test_string_literal_covers_every_language(language: Language) -> None:
    assert RegexPattern(STRING_LITERAL(language)).compiled.pattern
