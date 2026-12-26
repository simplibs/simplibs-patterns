from typing import Any
from simplibs.regex.testing import assert_pattern
from simplibs.patterns.addresses import INTERNATIONAL_PHONE_NUMBER


def test_international_phone_number_matches_only_its_form(subtests: Any) -> None:
    assert_pattern(
        subtests,
        INTERNATIONAL_PHONE_NUMBER,
        r"\+[1-9][0-9]{6,14}",
        matches=["+420123456789", "+14155552671"],
        non_matches=[
            "420123456789",
            "+0123456789",
            "+123",
            "+420 123 456 789",
            "",
            "+420123456789\n",
            " +420123456789",
            "+420123456789 ",
            "+٣٣٣٣٣٣٣٣٣٣٣٣",
        ],
        verbose=False,
    )
