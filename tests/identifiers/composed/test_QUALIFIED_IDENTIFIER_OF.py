from typing import Any
from simplibs.regex.testing import assert_pattern
from simplibs.patterns.identifiers import QUALIFIED_IDENTIFIER_OF


def test_qualified_identifier_of_matches_only_its_form(subtests: Any) -> None:
    assert_pattern(
        subtests,
        QUALIFIED_IDENTIFIER_OF(3),
        r"[a-zA-Z_][a-zA-Z0-9_]*(?:\.[a-zA-Z_][a-zA-Z0-9_]*){2}",
        matches=["a.b.c", "os.path.join"],
        non_matches=["a.b", "a.b.c.d", "abc", "", "a.b.c\n", " a.b.c", "a.b.c "],
        verbose=False,
    )
