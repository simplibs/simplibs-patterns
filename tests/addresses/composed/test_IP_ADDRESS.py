from typing import Any
import pytest
from simplibs.regex import RegexPattern
from simplibs.regex.testing import assert_pattern
from simplibs.patterns.addresses import IP_ADDRESS


def test_ip_address_matches_only_its_form(subtests: Any) -> None:
    assert_pattern(
        subtests,
        IP_ADDRESS,
        r"(?:25[0-5]|2[0-4][0-9]|1[0-9][0-9]|[1-9][0-9]|[0-9])(?:\.(?:25[0-5]|2[0-4][0-9]|1[0-9][0-9]|[1-9][0-9]|[0-9])){3}|(?:[0-9a-fA-F]{1,4}:){7}[0-9a-fA-F]{1,4}|[0-9a-fA-F]{1,4}:(?::[0-9a-fA-F]{1,4}){1,6}|(?:[0-9a-fA-F]{1,4}:){1,2}(?::[0-9a-fA-F]{1,4}){1,5}|(?:[0-9a-fA-F]{1,4}:){1,3}(?::[0-9a-fA-F]{1,4}){1,4}|(?:[0-9a-fA-F]{1,4}:){1,4}(?::[0-9a-fA-F]{1,4}){1,3}|(?:[0-9a-fA-F]{1,4}:){1,5}(?::[0-9a-fA-F]{1,4}){1,2}|(?:[0-9a-fA-F]{1,4}:){1,6}:[0-9a-fA-F]{1,4}|(?:[0-9a-fA-F]{1,4}:){1,7}:|:(?:(?::[0-9a-fA-F]{1,4}){1,7}|:)",
        matches=["192.168.0.1", "::1", "2001:db8::ff00:42:8329"],
        non_matches=["256.1.1.1", "1.2.3", "", "192.168.0.1\n", " 192.168.0.1", "192.168.0.1 ", "٣٣٣.٣٣٣.٣.٣"],
        verbose=False,
    )


@pytest.mark.parametrize("text", ["2001:db8::1", "192.168.0.1"])
def test_ip_address_search_takes_the_whole_address(text: str) -> None:
    assert RegexPattern(IP_ADDRESS).search(text).group() == text
