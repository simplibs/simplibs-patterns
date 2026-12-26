from typing import Any
from simplibs.regex.testing import assert_pattern
from simplibs.patterns.formats import SEMVER


def test_semver_matches_only_its_form(subtests: Any) -> None:
    assert_pattern(
        subtests,
        SEMVER,
        r"(?:0|[1-9][0-9]*)\.(?:0|[1-9][0-9]*)\.(?:0|[1-9][0-9]*)(?:\-[a-zA-Z0-9\-]+(?:\.[a-zA-Z0-9\-]+)*)?(?:\+[a-zA-Z0-9\-]+(?:\.[a-zA-Z0-9\-]+)*)?",
        matches=["1.2.3", "1.0.0-alpha.1", "1.0.0+build.5", "2.1.0-rc.1+sha.ab12"],
        non_matches=["1.2", "01.2.3", "1.2.3.4", "v1.2.3", "", "1.2.3\n", " 1.2.3", "1.2.3 ", "٣.٣.٣"],
        verbose=False,
    )
