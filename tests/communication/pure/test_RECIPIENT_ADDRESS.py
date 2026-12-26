from typing import Any
from simplibs.regex.testing import assert_pattern
from simplibs.patterns.communication import RECIPIENT_ADDRESS


def test_recipient_address_matches_only_its_form(subtests: Any) -> None:
    assert_pattern(
        subtests,
        RECIPIENT_ADDRESS,
        r"[a-zA-Z0-9_%+\-]+(?:\.[a-zA-Z0-9_%+\-]+)*@[a-zA-Z0-9](?:[a-zA-Z0-9\-]{0,61}[a-zA-Z0-9])?(?:\.[a-zA-Z0-9](?:[a-zA-Z0-9\-]{0,61}[a-zA-Z0-9])?)+",
        matches=["john.doe@example.com", "a+b@sub.example.co.uk"],
        non_matches=[
            "john@localhost",
            "@example.com",
            "john@",
            "a b@x.com",
            "",
            "john.doe@example.com\n",
            " john.doe@example.com",
            "john.doe@example.com ",
        ],
        verbose=False,
    )
