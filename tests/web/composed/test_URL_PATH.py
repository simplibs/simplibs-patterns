from typing import Any
from simplibs.regex.testing import assert_pattern
from simplibs.patterns.web import URL_PATH


def test_url_path_matches_only_its_form(subtests: Any) -> None:
    assert_pattern(
        subtests,
        URL_PATH,
        r"/[a-zA-Z0-9\-._\~%/:@=!$\&'()*+,;]*",
        matches=["/", "/a/b.html", "/path/to/file"],
        non_matches=["a/b", "/a?b", "/a b", "", "/\n", " /", "/ "],
        verbose=False,
    )
