from typing import Any
from simplibs.regex.testing import assert_pattern
from simplibs.patterns.addresses import POSTAL_CODE


def test_postal_code_matches_only_its_form(subtests: Any) -> None:
    assert_pattern(
        subtests,
        POSTAL_CODE,
        r"[a-zA-Z0-9][a-zA-Z0-9 \-]{1,8}[a-zA-Z0-9]",
        matches=["110 00", "SW1A 1AA", "90210", "10115"],
        non_matches=["1", "12", "-1234", "12 ", "", "110 00\n", " 110 00", "110 00 ", "٣٣٣ ٣٣"],
        verbose=False,
    )
