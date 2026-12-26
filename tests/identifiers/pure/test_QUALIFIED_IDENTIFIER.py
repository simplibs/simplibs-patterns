from typing import Any
from simplibs.regex.testing import assert_pattern
from simplibs.patterns.identifiers import QUALIFIED_IDENTIFIER


def test_qualified_identifier_matches_only_its_form(subtests: Any) -> None:
    assert_pattern(
        subtests,
        QUALIFIED_IDENTIFIER,
        r"[a-zA-Z_][a-zA-Z0-9_]*(?:\.[a-zA-Z_][a-zA-Z0-9_]*)+",
        matches=["os.path", "a.b.c"],
        non_matches=["os", "os.", "a..b", ".a", "", "os.path\n", " os.path", "os.path "],
        verbose=False,
    )
