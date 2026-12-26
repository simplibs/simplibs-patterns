from typing import Any
from simplibs.regex.testing import assert_pattern
from simplibs.patterns.formats import CREDIT_CARD_NUMBER


def test_credit_card_number_matches_only_its_form(subtests: Any) -> None:
    assert_pattern(
        subtests,
        CREDIT_CARD_NUMBER,
        "[0-9]{13,19}",
        matches=["4111111111111111", "378282246310005"],
        non_matches=[
            "411111111111",
            "41111 1111 1111 1111",
            "41111111111111111111",
            "",
            "4111111111111111\n",
            " 4111111111111111",
            "4111111111111111 ",
            "٣٣٣٣٣٣٣٣٣٣٣٣٣٣٣٣",
        ],
        verbose=False,
    )
