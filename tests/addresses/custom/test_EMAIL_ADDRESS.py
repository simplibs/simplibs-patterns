from typing import Any
import pytest
from simplibs.regex import RegexPattern
from simplibs.regex.testing import assert_pattern
from simplibs.patterns.addresses import EMAIL_ADDRESS


def test_email_address_matches_only_its_form(subtests: Any) -> None:
    assert_pattern(
        subtests,
        EMAIL_ADDRESS,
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


@pytest.mark.parametrize("address", [".a@x.cz", "a.@x.cz", "a..b@x.cz"])
def test_email_address_refuses_misplaced_dots(address: str) -> None:
    assert RegexPattern(EMAIL_ADDRESS).fullmatch(address) is None
