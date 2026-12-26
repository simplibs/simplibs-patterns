from typing import Any
import pytest
from simplibs.exception import ParamError
from simplibs.exception.testing import assert_exception_function
from simplibs.patterns import SimplibsPatternsError
from simplibs.patterns.programming import Language
from simplibs.patterns.programming._validations import validate_language


@pytest.mark.parametrize("value", ["python", None, 1], ids=["text", "none", "number"])
def test_validate_language_contract(subtests: Any, value: Any) -> None:
    exc = assert_exception_function(
        subtests,
        validate_language,
        invalid_params=(value,),
        valid_params=(Language.PYTHON,),
        exception_type=ParamError,
        error_name="PATTERNS_LANGUAGE_INVALID_ERROR",
        label="language",
        value=value,
        expected="a member of the Language enum",
        problem="The programming language must be given as a Language member.",
        how_to_fix="Pass Language.PYTHON or Language.JAVASCRIPT.",
        exception=(SimplibsPatternsError, TypeError),
        verbose=False,
    )

    assert isinstance(exc, SimplibsPatternsError)
    assert isinstance(exc, TypeError)
