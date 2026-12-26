from typing import Any
from simplibs.regex.testing import assert_pattern
from simplibs.patterns.formats import JWT


def test_jwt_matches_only_its_form(subtests: Any) -> None:
    assert_pattern(
        subtests,
        JWT,
        r"[A-Za-z0-9\-_]+\.[A-Za-z0-9\-_]+\.[A-Za-z0-9\-_]+",
        matches=["eyJhbGciOiJIUzI1NiJ9.eyJzdWIiOiIxMjM0NTY3ODkwIn0.dBjftJeZ4CVP-mB92K27uhbUJU1p1r_wW1gFWFOEjXk"],
        non_matches=[
            "a.b",
            "a.b.c.d",
            "abc",
            "",
            "eyJhbGciOiJIUzI1NiJ9.eyJzdWIiOiIxMjM0NTY3ODkwIn0.dBjftJeZ4CVP-mB92K27uhbUJU1p1r_wW1gFWFOEjXk\n",
            " eyJhbGciOiJIUzI1NiJ9.eyJzdWIiOiIxMjM0NTY3ODkwIn0.dBjftJeZ4CVP-mB92K27uhbUJU1p1r_wW1gFWFOEjXk",
            "eyJhbGciOiJIUzI1NiJ9.eyJzdWIiOiIxMjM0NTY3ODkwIn0.dBjftJeZ4CVP-mB92K27uhbUJU1p1r_wW1gFWFOEjXk ",
            "eyJhbGciOiJIUzI٣NiJ٣.eyJzdWIiOiIxMjM٣NTY٣ODkwIn٣.dBjftJeZ٣CVP-mB٣٣K٣٣uhbUJU٣p٣r_wW٣gFWFOEjXk",
        ],
        verbose=False,
    )
