from typing import Any
from simplibs.regex.testing import assert_pattern
from simplibs.patterns.communication import EMAIL_HEADER_NAME


def test_email_header_name_matches_only_its_form(subtests: Any) -> None:
    assert_pattern(
        subtests,
        EMAIL_HEADER_NAME,
        r"[!-9;-\~]+",
        matches=["Subject", "X-Mailer", "Content-Type"],
        non_matches=["Sub ject", "Name:", "", "Subject\n", " Subject", "Subject "],
        verbose=False,
    )
