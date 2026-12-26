from typing import Any
from simplibs.regex.testing import assert_pattern
from simplibs.patterns.addresses import ZIP_CODE


def test_zip_code_matches_only_its_form(subtests: Any) -> None:
    assert_pattern(
        subtests,
        ZIP_CODE,
        r"[0-9]{5}(?:\-[0-9]{4})?",
        matches=["90210", "90210-1234"],
        non_matches=["9021", "90210-12", "902101234", "", "90210\n", " 90210", "90210 ", "٣٣٣٣٣"],
        verbose=False,
    )
