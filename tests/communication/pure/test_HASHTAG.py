from typing import Any
from simplibs.regex.testing import assert_pattern
from simplibs.patterns.communication import HASHTAG


def test_hashtag_matches_only_its_form(subtests: Any) -> None:
    assert_pattern(
        subtests,
        HASHTAG,
        r"\#\w+",
        matches=["#python", "#2026", "#ahoj_světe"],
        non_matches=["python", "#", "# tag", "", "#python\n", " #python", "#python "],
        verbose=False,
    )
