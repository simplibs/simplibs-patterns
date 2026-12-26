from typing import Any
from simplibs.regex.testing import assert_pattern
from simplibs.patterns.addresses import PO_BOX


def test_po_box_matches_only_its_form(subtests: Any) -> None:
    assert_pattern(
        subtests,
        PO_BOX,
        r"P\.?O\.?\ Box\ [0-9]+",
        matches=["P.O. Box 123", "PO Box 45", "P.O Box 7"],
        non_matches=[
            "Box 123",
            "P.O. Box",
            "po box 5",
            "",
            "P.O. Box 123\n",
            " P.O. Box 123",
            "P.O. Box 123 ",
            "P.O. Box ٣٣٣",
        ],
        verbose=False,
    )
