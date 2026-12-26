from typing import Any
from simplibs.regex.testing import assert_pattern
from simplibs.patterns.web import URL_PORT


def test_url_port_matches_only_its_form(subtests: Any) -> None:
    assert_pattern(
        subtests,
        URL_PORT,
        ":(?:6553[0-5]|655[0-2][0-9]|65[0-4][0-9]{2}|6[0-4][0-9]{3}|[1-5][0-9]{4}|[1-9][0-9]{0,3}|0)",
        matches=[":80", ":8080", ":65535"],
        non_matches=["80", ":65536", ":", "", ":80\n", " :80", ":80 ", ":٣٣"],
        verbose=False,
    )
