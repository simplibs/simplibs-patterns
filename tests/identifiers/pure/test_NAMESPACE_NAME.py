from typing import Any
from simplibs.regex.testing import assert_pattern
from simplibs.patterns.identifiers import NAMESPACE_NAME


def test_namespace_name_matches_only_its_form(subtests: Any) -> None:
    assert_pattern(
        subtests,
        NAMESPACE_NAME,
        r"[a-zA-Z_][a-zA-Z0-9_]*(?:\.[a-zA-Z_][a-zA-Z0-9_]*)*",
        matches=["std", "std.io", "a.b.c"],
        non_matches=["", "a.", "1a", "std\n", " std", "std "],
        verbose=False,
    )
