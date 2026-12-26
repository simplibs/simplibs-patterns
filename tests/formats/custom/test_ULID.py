from typing import Any
from simplibs.regex.testing import assert_pattern
from simplibs.patterns.formats import ULID


def test_ulid_matches_only_its_form(subtests: Any) -> None:
    assert_pattern(
        subtests,
        ULID,
        "[0-7][0-9A-HJKMNP-TV-Z]{25}",
        matches=["01ARZ3NDEKTSV4RRFFQ69G5FAV", "7ZZZZZZZZZZZZZZZZZZZZZZZZZ"],
        non_matches=[
            "81ARZ3NDEKTSV4RRFFQ69G5FAV",
            "01ARZ3NDEKTSV4RRFFQ69G5FAI",
            "01arz3ndektsv4rrffq69g5fav",
            "01ARZ3NDEKTSV4RRFFQ69G5FA",
            "",
            "01ARZ3NDEKTSV4RRFFQ69G5FAV\n",
            " 01ARZ3NDEKTSV4RRFFQ69G5FAV",
            "01ARZ3NDEKTSV4RRFFQ69G5FAV ",
            "٣٣ARZ٣NDEKTSV٣RRFFQ٣٣G٣FAV",
        ],
        verbose=False,
    )
