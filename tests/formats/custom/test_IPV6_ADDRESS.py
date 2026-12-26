from typing import Any
import pytest
from simplibs.regex import RegexPattern
from simplibs.regex.testing import assert_pattern
from simplibs.patterns.formats import IPV6_ADDRESS


def test_ipv6_address_matches_only_its_form(subtests: Any) -> None:
    assert_pattern(
        subtests,
        IPV6_ADDRESS,
        "(?:[0-9a-fA-F]{1,4}:){7}[0-9a-fA-F]{1,4}|[0-9a-fA-F]{1,4}:(?::[0-9a-fA-F]{1,4}){1,6}|(?:[0-9a-fA-F]{1,4}:){1,2}(?::[0-9a-fA-F]{1,4}){1,5}|(?:[0-9a-fA-F]{1,4}:){1,3}(?::[0-9a-fA-F]{1,4}){1,4}|(?:[0-9a-fA-F]{1,4}:){1,4}(?::[0-9a-fA-F]{1,4}){1,3}|(?:[0-9a-fA-F]{1,4}:){1,5}(?::[0-9a-fA-F]{1,4}){1,2}|(?:[0-9a-fA-F]{1,4}:){1,6}:[0-9a-fA-F]{1,4}|(?:[0-9a-fA-F]{1,4}:){1,7}:|:(?:(?::[0-9a-fA-F]{1,4}){1,7}|:)",
        matches=["2001:db8::ff00:42:8329", "::1", "::", "fe80::1"],
        non_matches=[
            "1:2:3:4:5:6:7",
            "1::2::3",
            "12345::1",
            "g::1",
            "",
            "2001:db8::ff00:42:8329\n",
            " 2001:db8::ff00:42:8329",
            "2001:db8::ff00:42:8329 ",
            "٣٣٣٣:db٣::ff٣٣:٣٣:٣٣٣٣",
        ],
        verbose=False,
    )


@pytest.mark.parametrize("text", ["2001:db8::ff00:42:8329", "fe80::1", "1:2::3:4:5", "1:2:3:4:5:6::7", "1:2:3:4:5:6:7::"])
def test_ipv6_address_search_takes_the_whole_address(text: str) -> None:
    assert RegexPattern(IPV6_ADDRESS).search(text).group() == text
