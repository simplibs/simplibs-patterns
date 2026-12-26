from typing import Any
import pytest
from simplibs.regex import RegexPattern
from simplibs.regex.testing import assert_pattern
from simplibs.patterns.web import HTTP_URL


def test_http_url_matches_only_its_form(subtests: Any) -> None:
    assert_pattern(
        subtests,
        HTTP_URL,
        "http://(?:[a-zA-Z0-9_\\-.:\\~%]+@)?(?:\\[(?:(?:[0-9a-fA-F]{1,4}:){7}[0-9a-fA-F]{1,4}|[0-9a-fA-F]{1,4}:(?::[0-9a-fA-F]{1,4}){1,6}|(?:[0-9a-fA-F]{1,4}:){1,2}(?::[0-9a-fA-F]{1,4}){1,5}|(?:[0-9a-fA-F]{1,4}:){1,3}(?::[0-9a-fA-F]{1,4}){1,4}|(?:[0-9a-fA-F]{1,4}:){1,4}(?::[0-9a-fA-F]{1,4}){1,3}|(?:[0-9a-fA-F]{1,4}:){1,5}(?::[0-9a-fA-F]{1,4}){1,2}|(?:[0-9a-fA-F]{1,4}:){1,6}:[0-9a-fA-F]{1,4}|(?:[0-9a-fA-F]{1,4}:){1,7}:|:(?:(?::[0-9a-fA-F]{1,4}){1,7}|:))\\]|[a-zA-Z0-9](?:[a-zA-Z0-9\\-]{0,61}[a-zA-Z0-9])?(?:\\.[a-zA-Z0-9](?:[a-zA-Z0-9\\-]{0,61}[a-zA-Z0-9])?)*)(?::(?:6553[0-5]|655[0-2][0-9]|65[0-4][0-9]{2}|6[0-4][0-9]{3}|[1-5][0-9]{4}|[1-9][0-9]{0,3}|0))?(?:/[a-zA-Z0-9\\-._\\~%/:@=!$\\&'()*+,;]*)?(?:\\?(?:[a-zA-Z0-9\\-._\\~%/:@=!$\\&'()*+,;]|\\?)*)?(?:\\#(?:[a-zA-Z0-9\\-._\\~%/:@=!$\\&'()*+,;]|\\?)*)?",
        matches=["http://example.com", "http://localhost:8080/a?b=1"],
        non_matches=[
            "https://example.com",
            "example.com",
            "",
            "http://example.com\n",
            " http://example.com",
            "http://example.com ",
        ],
        verbose=False,
    )


@pytest.mark.parametrize("text", ["http://1.2.3.4.example.com/x"])
def test_http_url_search_takes_the_whole_url(text: str) -> None:
    assert RegexPattern(HTTP_URL).search(text).group() == text
