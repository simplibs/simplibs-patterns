from typing import Any
from simplibs.regex.testing import assert_pattern
from simplibs.patterns.communication import EMAIL_HEADER


def test_email_header_matches_only_its_form(subtests: Any) -> None:
    assert_pattern(
        subtests,
        EMAIL_HEADER,
        r"[!-9;-\~]+:\ *.*",
        matches=["Subject: Hello", "From:x@y.com", "X-Empty:"],
        non_matches=["no header", "Name value", "", "Subject: Hello\n", " Subject: Hello"],
        verbose=False,
    )
