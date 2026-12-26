from typing import Any
from simplibs.regex.testing import assert_pattern
from simplibs.patterns.formats import ISSN


def test_issn_matches_only_its_form(subtests: Any) -> None:
    assert_pattern(
        subtests,
        ISSN,
        r"[0-9]{4}\-[0-9]{3}[0-9Xx]",
        matches=["0317-8471", "2434-561X"],
        non_matches=["03178471", "0317-847", "0317-84711", "", "0317-8471\n", " 0317-8471", "0317-8471 ", "٣٣٣٣-٣٣٣٣"],
        verbose=False,
    )
