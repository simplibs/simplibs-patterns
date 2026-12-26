from typing import Any
from simplibs.regex.testing import assert_pattern
from simplibs.patterns.numbers import PORT_NUMBER


def test_port_number_matches_only_its_form(subtests: Any) -> None:
    assert_pattern(
        subtests,
        PORT_NUMBER,
        "6553[0-5]|655[0-2][0-9]|65[0-4][0-9]{2}|6[0-4][0-9]{3}|[1-5][0-9]{4}|[1-9][0-9]{0,3}|0",
        matches=["0", "80", "8080", "65535"],
        non_matches=["65536", "099", "-1", "", "0\n", " 0", "0 ", "٣"],
        verbose=False,
    )
