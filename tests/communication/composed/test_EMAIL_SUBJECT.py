from typing import Any
from simplibs.regex.testing import assert_pattern
from simplibs.patterns.communication import EMAIL_SUBJECT


def test_email_subject_matches_only_its_form(subtests: Any) -> None:
    assert_pattern(
        subtests,
        EMAIL_SUBJECT,
        r"Subject:\ *.+",
        matches=["Subject: Meeting tomorrow"],
        non_matches=["Subject:", "From: a", "", "Subject: Meeting tomorrow\n", " Subject: Meeting tomorrow"],
        verbose=False,
    )
