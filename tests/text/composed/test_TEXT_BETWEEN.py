from typing import Any
from simplibs.regex import RegexPattern
from simplibs.regex.testing import assert_pattern
from simplibs.patterns.text import TEXT_BETWEEN


def test_text_between_matches_only_its_form(subtests: Any) -> None:
    assert_pattern(
        subtests,
        TEXT_BETWEEN('<', '>'),
        "<(?:(?!>).)*>",
        matches=["<b>"],
        non_matches=["no brackets", "<a> x <b>", "", "<b>\n", " <b>", "<b> "],
        verbose=False,
    )


def test_text_between_finds_the_nearest_closing_string() -> None:
    assert RegexPattern(TEXT_BETWEEN("[[", "]]")).findall("[[a]] x [[b]c]]") == ["[[a]]", "[[b]c]]"]
