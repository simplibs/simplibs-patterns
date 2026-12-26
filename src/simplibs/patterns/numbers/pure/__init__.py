_DESIGN_NOTES = """
# Numbers Pure Terms Sub-Package

## Purpose
Named concepts with a standalone definition.

## Internal Components Registry

| Component | Type | Description |
| :-------- | :--- | :---------- |
| `BINARY` | Regex Expression | Regex expression matching a binary number literal. |
| `DECIMAL` | Regex Expression | Regex expression matching an unsigned decimal number with a dot. |
| `DECIMAL_SEPARATOR` | Regex Expression | Regex expression matching the decimal separator. |
| `EXPONENT` | Regex Expression | Regex expression matching the exponent marker of scientific notation. |
| `FRACTION` | Regex Expression | Regex expression matching a fraction written with a slash. |
| `FRACTIONAL_PART` | Regex Expression | Regex expression matching the fractional part of a decimal number. |
| `HEX` | Regex Expression | Regex expression matching a hexadecimal number literal. |
| `INTEGER` | Regex Expression | Regex expression matching an unsigned whole number. |
| `INTEGER_PART` | Regex Expression | Regex expression matching the integer part of a decimal number. |
| `OCTAL` | Regex Expression | Regex expression matching an octal number literal. |
| `ZERO_TO_NINE` | Regex Expression | Regex expression matching a single digit from 0 to 9. |
"""
