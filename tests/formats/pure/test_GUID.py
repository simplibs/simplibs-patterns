from typing import Any
from simplibs.regex.testing import assert_pattern
from simplibs.patterns.formats import GUID


def test_guid_matches_only_its_form(subtests: Any) -> None:
    assert_pattern(
        subtests,
        GUID,
        r"[0-9a-fA-F]{8}\-[0-9a-fA-F]{4}\-[0-9a-fA-F]{4}\-[0-9a-fA-F]{4}\-[0-9a-fA-F]{12}",
        matches=["123e4567-e89b-12d3-a456-426614174000", "00000000-0000-0000-0000-000000000000"],
        non_matches=[
            "123e4567e89b12d3a456426614174000",
            "123e4567-e89b-12d3-a456-42661417400",
            "g23e4567-e89b-12d3-a456-426614174000",
            "",
            "123e4567-e89b-12d3-a456-426614174000\n",
            " 123e4567-e89b-12d3-a456-426614174000",
            "123e4567-e89b-12d3-a456-426614174000 ",
            "٣٣٣e٣٣٣٣-e٣٣b-٣٣d٣-a٣٣٣-٣٣٣٣٣٣٣٣٣٣٣٣",
        ],
        verbose=False,
    )
