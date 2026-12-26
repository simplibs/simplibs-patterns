from typing import Any
from simplibs.regex.testing import assert_pattern
from simplibs.patterns.formats import IPV4_ADDRESS


def test_ipv4_address_matches_only_its_form(subtests: Any) -> None:
    assert_pattern(
        subtests,
        IPV4_ADDRESS,
        r"(?:25[0-5]|2[0-4][0-9]|1[0-9][0-9]|[1-9][0-9]|[0-9])(?:\.(?:25[0-5]|2[0-4][0-9]|1[0-9][0-9]|[1-9][0-9]|[0-9])){3}",
        matches=["192.168.0.1", "0.0.0.0", "255.255.255.255"],
        non_matches=[
            "256.1.1.1",
            "1.2.3",
            "01.2.3.4",
            "1.2.3.4.5",
            "",
            "192.168.0.1\n",
            " 192.168.0.1",
            "192.168.0.1 ",
            "٣٣٣.٣٣٣.٣.٣",
        ],
        verbose=False,
    )
