from typing import Any
from simplibs.regex.testing import assert_pattern
from simplibs.patterns.numbers import PERMILLE


def test_permille_matches_only_its_form(subtests: Any) -> None:
    assert_pattern(
        subtests,
        PERMILLE,
        r"(?:[0-9]+\.[0-9]+|[0-9]+)‰",
        matches=["5‰", "0.5‰"],
        non_matches=["5", "‰", "", "5‰\n", " 5‰", "5‰ ", "٣‰"],
        verbose=False,
    )
