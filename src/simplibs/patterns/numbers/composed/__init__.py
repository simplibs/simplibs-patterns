_DESIGN_NOTES = """
# Numbers Composed Terms Sub-Package

## Purpose
Explicit combinations of other terms, and parametrized factories.

## Internal Components Registry

| Component | Type | Description |
| :-------- | :--- | :---------- |
| `DIGIT_NUMBER` | Factory | Build a regex expression matching a number made of an exact count of digits. |
| `EXPONENT_PART` | Regex Expression | Regex expression matching the exponent part of a number in scientific notation. |
| `FOUR_DIGIT_NUMBER` | Regex Expression | Regex expression matching a number of exactly four digits. |
| `NON_NEGATIVE` | Regex Expression | Regex expression matching an integer greater than or equal to zero. |
| `NON_POSITIVE` | Regex Expression | Regex expression matching an integer less than or equal to zero. |
| `NON_ZERO` | Regex Expression | Regex expression matching an integer different from zero. |
| `NUMBER` | Regex Expression | Regex expression matching an unsigned integer or decimal number. |
| `ONE_DIGIT_NUMBER` | Regex Expression | Regex expression matching a number of exactly one digit. |
| `PERCENTAGE` | Regex Expression | Regex expression matching a number followed by a percent sign. |
| `PERMILLE` | Regex Expression | Regex expression matching a number followed by a per-mille sign. |
| `RATIONAL_NUMBER` | Regex Expression | Regex expression matching a fraction with an optional sign. |
| `SCIENTIFIC` | Regex Expression | Regex expression matching an unsigned number in scientific notation. |
| `SIGNED` | Factory | Build a regex expression matching the given number preceded by an optional sign. |
| `SIGNED_INTEGER` | Regex Expression | Regex expression matching an integer with an optional sign. |
| `SIGNED_NUMBER` | Regex Expression | Regex expression matching an integer or decimal number with an optional sign. |
| `THREE_DIGIT_NUMBER` | Regex Expression | Regex expression matching a number of exactly three digits. |
| `TWO_DIGIT_NUMBER` | Regex Expression | Regex expression matching a number of exactly two digits. |
| `_validations` | Folder | Argument checks of the factories. |
"""
