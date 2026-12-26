_DESIGN_NOTES = """
# Text Custom Terms Sub-Package

## Purpose
Terms that needed a semantic decision (ranges, locales, languages).

## Internal Components Registry

| Component | Type | Description |
| :-------- | :--- | :---------- |
| `CSV_LINE` | Regex Expression | Regex expression matching one line of comma-separated fields. |
| `MIXED_CASE_TEXT` | Regex Expression | Regex expression matching text containing both lowercase and uppercase letters. |
| `TEXT_AFTER` | Factory | Build a regex expression matching the text that follows the given text. |
| `TEXT_BEFORE` | Factory | Build a regex expression matching the text that comes before the given text. |
| `TEXT_UNTIL` | Factory | Build a regex expression matching all text up to (not including) the given text. |
"""
