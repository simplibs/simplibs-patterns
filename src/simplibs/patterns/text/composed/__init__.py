_DESIGN_NOTES = """
# Text Composed Terms Sub-Package

## Purpose
Explicit combinations of other terms, and parametrized factories.

## Internal Components Registry

| Component | Type | Description |
| :-------- | :--- | :---------- |
| `COMMA_SEPARATED_TEXT` | Regex Expression | Regex expression matching words separated by commas. |
| `MULTILINE_TEXT` | Regex Expression | Regex expression matching text spanning two or more lines. |
| `PREFIXED_TEXT` | Factory | Build a regex expression matching text that starts with the given prefix. |
| `QUOTED_TEXT` | Regex Expression | Regex expression matching text in single or double quotes. |
| `SPACE_SEPARATED_WORDS` | Regex Expression | Regex expression matching words separated by exactly one space. |
| `SUFFIXED_TEXT` | Factory | Build a regex expression matching text that ends with the given suffix. |
| `TEXT_BETWEEN` | Factory | Build a regex expression matching text enclosed by an opening and a closing string. |
| `TEXT_OF_LENGTH` | Factory | Build a regex expression matching text of an exact length. |
| `TEXT_OF_LENGTH_RANGE` | Factory | Build a regex expression matching text whose length lies in an inclusive range. |
| `WHOLE_WORD` | Factory | Build a regex expression matching the given text as a complete word. |
| `WORDS` | Regex Expression | Regex expression matching one or more words separated by whitespace. |
| `WORD_LIST` | Regex Expression | Regex expression matching a list of words. |
"""
