from typing import Any
from simplibs.regex.testing import assert_pattern
from simplibs.patterns.formats import MAC_ADDRESS


def test_mac_address_matches_only_its_form(subtests: Any) -> None:
    assert_pattern(
        subtests,
        MAC_ADDRESS,
        "[0-9a-fA-F]{2}(?::[0-9a-fA-F]{2}){5}",
        matches=["00:1A:2B:3C:4D:5E", "ff:ff:ff:ff:ff:ff"],
        non_matches=[
            "00-1A-2B-3C-4D-5E",
            "00:1A:2B:3C:4D",
            "00:1A:2B:3C:4D:5G",
            "",
            "00:1A:2B:3C:4D:5E\n",
            " 00:1A:2B:3C:4D:5E",
            "00:1A:2B:3C:4D:5E ",
            "٣٣:٣A:٣B:٣C:٣D:٣E",
        ],
        verbose=False,
    )
