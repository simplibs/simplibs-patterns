from typing import Any
import pytest
from simplibs.exception import ParamError
from simplibs.regex import RegexPattern
from simplibs.regex.testing import assert_pattern
from simplibs.patterns import SimplibsPatternsError
from simplibs.patterns.programming import IMPORT, Language


def test_import_python_matches_only_its_form(subtests: Any) -> None:
    assert_pattern(
        subtests,
        IMPORT(Language.PYTHON),
        r"import\ +[a-zA-Z_][a-zA-Z0-9_]*(?:\.[a-zA-Z_][a-zA-Z0-9_]*)*(?:\ +as\ +[a-zA-Z_][a-zA-Z0-9_]*)?(?:,\ *[a-zA-Z_][a-zA-Z0-9_]*(?:\.[a-zA-Z_][a-zA-Z0-9_]*)*(?:\ +as\ +[a-zA-Z_][a-zA-Z0-9_]*)?)*|from\ +(?:\.*[a-zA-Z_][a-zA-Z0-9_]*(?:\.[a-zA-Z_][a-zA-Z0-9_]*)*|\.+)\ +import\ +(?:\*|[a-zA-Z_][a-zA-Z0-9_]*(?:\ +as\ +[a-zA-Z_][a-zA-Z0-9_]*)?(?:,\ *[a-zA-Z_][a-zA-Z0-9_]*(?:\ +as\ +[a-zA-Z_][a-zA-Z0-9_]*)?)*)",
        matches=[
            "import os",
            "import os.path as p",
            "import os, sys",
            "import os as o,a.b as c",
            "from os import path",
            "from . import x",
        ],
        non_matches=[
            "import",
            "from os",
            "importos",
            "import os as",
            "import os,",
            "import , os",
            "",
            "import os\n",
            " import os",
            "import os ",
        ],
        finds={
            "import a, b": "import a, b",
        },
        verbose=False,
    )


def test_import_javascript_matches_only_its_form(subtests: Any) -> None:
    assert_pattern(
        subtests,
        IMPORT(Language.JAVASCRIPT),
        'import\\ +(?:[a-zA-Z_][a-zA-Z0-9_]*(?:\\ *,\\ *(?:\\{\\ *[a-zA-Z_][a-zA-Z0-9_]*(?:\\ +as\\ +[a-zA-Z_][a-zA-Z0-9_]*)?(?:,\\ *[a-zA-Z_][a-zA-Z0-9_]*(?:\\ +as\\ +[a-zA-Z_][a-zA-Z0-9_]*)?)*\\ *\\}|\\*\\ +as\\ +[a-zA-Z_][a-zA-Z0-9_]*))?|\\{\\ *[a-zA-Z_][a-zA-Z0-9_]*(?:\\ +as\\ +[a-zA-Z_][a-zA-Z0-9_]*)?(?:,\\ *[a-zA-Z_][a-zA-Z0-9_]*(?:\\ +as\\ +[a-zA-Z_][a-zA-Z0-9_]*)?)*\\ *\\}|\\*\\ +as\\ +[a-zA-Z_][a-zA-Z0-9_]*)\\ +from\\ +(?:\'(?:[^\'\\\\\\n]|\\\\.)*\'|"(?:[^"\\\\\\n]|\\\\.)*"|`(?:[^`\\\\]|\\\\.)*`)|import\\ +(?:\'(?:[^\'\\\\\\n]|\\\\.)*\'|"(?:[^"\\\\\\n]|\\\\.)*"|`(?:[^`\\\\]|\\\\.)*`)',
        matches=[
            'import React from "react"',
            'import { useState } from "react"',
            'import "styles.css"',
            'import React, { useState } from "react"',
            'import a,{ b as c, d } from "m"',
            'import a, * as ns from "m"',
            'import * as ns from "m"',
        ],
        non_matches=[
            "import",
            'from "react"',
            "import React",
            'import a, from "m"',
            'import a, b from "m"',
            'import { a }, b from "m"',
            "",
            'import React from "react"\n',
            ' import React from "react"',
            'import React from "react" ',
        ],
        verbose=False,
    )


@pytest.mark.parametrize("language", ["python", None, 1, []])
def test_import_refuses_what_is_not_a_language(language: Any) -> None:
    with pytest.raises(ParamError) as caught:
        IMPORT(language)

    assert caught.value.error_name == "PATTERNS_LANGUAGE_INVALID_ERROR"
    assert isinstance(caught.value, SimplibsPatternsError)
    assert isinstance(caught.value, TypeError)


@pytest.mark.parametrize("language", list(Language))
def test_import_covers_every_language(language: Language) -> None:
    assert RegexPattern(IMPORT(language)).compiled.pattern
