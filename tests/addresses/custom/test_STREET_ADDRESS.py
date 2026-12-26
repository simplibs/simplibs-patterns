from typing import Any
from simplibs.regex.testing import assert_pattern
from simplibs.patterns.addresses import STREET_ADDRESS


def test_street_address_matches_only_its_form(subtests: Any) -> None:
    assert_pattern(
        subtests,
        STREET_ADDRESS,
        r"(?=.*\d)(?=.*[^\W\d_])[\w .,'\-/]+",
        matches=["Václavské náměstí 1", "221B Baker Street", "5 Main St.", "Hlavní 12/3"],
        non_matches=["Main Street", "12345", "", "12 @ home", "Václavské náměstí 1\n"],
        verbose=False,
    )
