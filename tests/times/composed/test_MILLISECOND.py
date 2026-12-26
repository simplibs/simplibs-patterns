from typing import Any
from simplibs.regex.testing import assert_pattern
from simplibs.patterns.times import MILLISECOND


def test_millisecond_matches_only_its_form(subtests: Any) -> None:
    assert_pattern(
        subtests,
        MILLISECOND,
        "[0-9]{3}",
        matches=["000", "123"],
        non_matches=["12", "1234", "", "000\n", " 000", "000 ", "٣٣٣"],
        verbose=False,
    )
