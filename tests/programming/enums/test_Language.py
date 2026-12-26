from simplibs.patterns.programming import Language


def test_language_lists_the_supported_languages() -> None:
    assert [(member.name, member.value) for member in Language] == [("PYTHON", "python"), ("JAVASCRIPT", "javascript")]
