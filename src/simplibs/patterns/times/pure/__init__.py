_DESIGN_NOTES = """
# Times Pure Terms Sub-Package

## Purpose
Named concepts with a standalone definition.

## Internal Components Registry

| Component | Type | Description |
| :-------- | :--- | :---------- |
| `AM` | Regex Expression | Regex expression matching the AM marker. |
| `COMPACT_TIME` | Regex Expression | Regex expression matching a time written without separators. |
| `HOUR` | Regex Expression | Regex expression matching a two-digit hour (00–23). |
| `HOUR_12` | Regex Expression | Regex expression matching a two-digit hour in 12-hour form. |
| `MINUTE` | Regex Expression | Regex expression matching a two-digit minute (00–59). |
| `PM` | Regex Expression | Regex expression matching the PM marker. |
| `SECOND` | Regex Expression | Regex expression matching a two-digit second (00–59). |
| `TIME` | Regex Expression | Regex expression matching a time in HH:MM form. |
| `TIME_WITHOUT_COLONS` | Regex Expression | Regex expression matching a time written without colons. |
| `TIME_WITH_COLONS` | Regex Expression | Regex expression matching a time written with colons. |
| `TWENTY_FOUR_HOUR_TIME` | Regex Expression | Regex expression matching a time in 24-hour form. |
"""
