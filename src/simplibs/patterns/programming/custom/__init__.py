_DESIGN_NOTES = """
# Programming Custom Terms Sub-Package

## Purpose
Terms that needed a semantic decision (ranges, locales, languages).

## Internal Components Registry

| Component | Type | Description |
| :-------- | :--- | :---------- |
| `BOOLEAN_LITERAL` | Factory | Build a regex expression matching a boolean literal in the given language. |
| `COMMENT` | Factory | Build a regex expression matching a comment in the given language. |
| `IMPORT` | Factory | Build a regex expression matching an import statement in the given language. |
| `KEYWORD` | Factory | Build a regex expression matching a reserved keyword of the given language. |
| `NULL_LITERAL` | Factory | Build a regex expression matching the null literal of the given language. |
| `OPERATOR` | Factory | Build a regex expression matching a symbolic operator of the given language. |
| `STRING_LITERAL` | Factory | Build a regex expression matching a string literal in the given language. |
"""
