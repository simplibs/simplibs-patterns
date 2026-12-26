from typing import Any
import pytest
from simplibs.regex import RegexPattern
from simplibs.regex.testing import assert_pattern
from simplibs.patterns.web import URL


def test_url_matches_only_its_form(subtests: Any) -> None:
    assert_pattern(
        subtests,
        URL,
        "[a-zA-Z][a-zA-Z0-9+\\-.]*://(?:[a-zA-Z0-9_\\-.:\\~%]+@)?(?:\\[(?:(?:[0-9a-fA-F]{1,4}:){7}[0-9a-fA-F]{1,4}|[0-9a-fA-F]{1,4}:(?::[0-9a-fA-F]{1,4}){1,6}|(?:[0-9a-fA-F]{1,4}:){1,2}(?::[0-9a-fA-F]{1,4}){1,5}|(?:[0-9a-fA-F]{1,4}:){1,3}(?::[0-9a-fA-F]{1,4}){1,4}|(?:[0-9a-fA-F]{1,4}:){1,4}(?::[0-9a-fA-F]{1,4}){1,3}|(?:[0-9a-fA-F]{1,4}:){1,5}(?::[0-9a-fA-F]{1,4}){1,2}|(?:[0-9a-fA-F]{1,4}:){1,6}:[0-9a-fA-F]{1,4}|(?:[0-9a-fA-F]{1,4}:){1,7}:|:(?:(?::[0-9a-fA-F]{1,4}){1,7}|:))\\]|[a-zA-Z0-9](?:[a-zA-Z0-9\\-]{0,61}[a-zA-Z0-9])?(?:\\.[a-zA-Z0-9](?:[a-zA-Z0-9\\-]{0,61}[a-zA-Z0-9])?)*)(?::(?:6553[0-5]|655[0-2][0-9]|65[0-4][0-9]{2}|6[0-4][0-9]{3}|[1-5][0-9]{4}|[1-9][0-9]{0,3}|0))?(?:/[a-zA-Z0-9\\-._\\~%/:@=!$\\&'()*+,;]*)?(?:\\?(?:[a-zA-Z0-9\\-._\\~%/:@=!$\\&'()*+,;]|\\?)*)?(?:\\#(?:[a-zA-Z0-9\\-._\\~%/:@=!$\\&'()*+,;]|\\?)*)?",
        matches=["https://example.com/path?q=1#frag", "ftp://files.example.org", "git+ssh://user@host:22/repo.git"],
        non_matches=[
            "example.com",
            "http:/example.com",
            "http://",
            "",
            "https://example.com/path?q=1#frag\n",
            " https://example.com/path?q=1#frag",
            "https://example.com/path?q=1#frag ",
            "https://example.com/path?q=٣#frag",
        ],
        verbose=False,
    )


@pytest.mark.parametrize("text", ["https://1.2.3.4.example.com/x"])
def test_url_search_takes_the_whole_url(text: str) -> None:
    assert RegexPattern(URL).search(text).group() == text
