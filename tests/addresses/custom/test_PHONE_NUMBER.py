from typing import Any
from simplibs.regex.testing import assert_pattern
from simplibs.patterns.addresses import PHONE_NUMBER


def test_phone_number_matches_only_its_form(subtests: Any) -> None:
    assert_pattern(
        subtests,
        PHONE_NUMBER,
        r"\+?\(?[0-9](?:[ \-()]{0,3}[0-9]){6,19}",
        matches=[
            "+420 123 456 789",
            "(555) 123-4567",
            "555-1234",
            "+420123456789",
            "+1 (555) 123 - 4567",
            "1234567",
        ],
        non_matches=[
            "12345",
            "123456",
            "abc",
            "+",
            "((((((((1",
            "1     1",
            "((555) 1234567",
            "555-1234-",
            "",
            "+420 123 456 789\n",
            " +420 123 456 789",
            "+420 123 456 789 ",
            "+٣٣٣ ٣٣٣ ٣٣٣ ٣٣٣",
        ],
        finds={
            "call 555-1234 now": "555-1234",
        },
        verbose=False,
    )
