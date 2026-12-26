from typing import Any
from simplibs.regex.testing import assert_pattern
from simplibs.patterns.structured import KEY_VALUE_PAIR


def test_key_value_pair_matches_only_its_form(subtests: Any) -> None:
    assert_pattern(
        subtests,
        KEY_VALUE_PAIR,
        r"[a-zA-Z_][a-zA-Z0-9_]*=\S+",
        matches=["name=value", "a=1", "path=/usr/bin"],
        non_matches=["name", "=value", "a= b", "", "name=value\n", " name=value", "name=value "],
        verbose=False,
    )
