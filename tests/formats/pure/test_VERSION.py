from typing import Any
from simplibs.regex.testing import assert_pattern
from simplibs.patterns.formats import VERSION


def test_version_matches_only_its_form(subtests: Any) -> None:
    assert_pattern(
        subtests,
        VERSION,
        r"[0-9]+(?:\.[0-9]+)+",
        matches=["1.2", "10.0.3", "2026.9.30"],
        non_matches=["1", "1.", "v1.2", "1.a", "", "1.2\n", " 1.2", "1.2 ", "٣.٣"],
        verbose=False,
    )
