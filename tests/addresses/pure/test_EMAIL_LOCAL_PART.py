from typing import Any
from simplibs.regex.testing import assert_pattern
from simplibs.patterns.addresses import EMAIL_LOCAL_PART


def test_email_local_part_matches_only_its_form(subtests: Any) -> None:
    assert_pattern(
        subtests,
        EMAIL_LOCAL_PART,
        r"[a-zA-Z0-9_%+\-]+(?:\.[a-zA-Z0-9_%+\-]+)*",
        matches=["john.doe", "user+tag", "a", "a.b.c"],
        non_matches=["a@b", "", "a b", ".a", "a.", "a..b", "john.doe\n", " john.doe", "john.doe "],
        verbose=False,
    )
