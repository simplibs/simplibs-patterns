from typing import Any
from simplibs.regex.testing import assert_pattern
from simplibs.patterns.communication import MESSAGE_ID


def test_message_id_matches_only_its_form(subtests: Any) -> None:
    assert_pattern(
        subtests,
        MESSAGE_ID,
        r"<[^@<>\s]+@[^@<>\s]+>",
        matches=["<abc123@mail.example.com>"],
        non_matches=[
            "abc@x",
            "<abc>",
            "<a@b@c>",
            "",
            "<abc123@mail.example.com>\n",
            " <abc123@mail.example.com>",
            "<abc123@mail.example.com> ",
        ],
        verbose=False,
    )
