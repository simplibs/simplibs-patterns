from typing import Any
from simplibs.regex.testing import assert_pattern
from simplibs.patterns.formats import IBAN


def test_iban_matches_only_its_form(subtests: Any) -> None:
    assert_pattern(
        subtests,
        IBAN,
        "[A-Z]{2}[0-9]{2}[A-Z0-9]{11,30}",
        matches=["CZ6508000000192000145399", "GB82WEST12345698765432"],
        non_matches=[
            "cz6508000000192000145399",
            "CZ65",
            "CZ65 0800 0000 1920 0014 5399",
            "",
            "CZ6508000000192000145399\n",
            " CZ6508000000192000145399",
            "CZ6508000000192000145399 ",
            "CZ٣٣٣٣٣٣٣٣٣٣٣٣٣٣٣٣٣٣٣٣٣٣",
        ],
        verbose=False,
    )
