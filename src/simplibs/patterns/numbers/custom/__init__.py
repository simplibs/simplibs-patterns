_DESIGN_NOTES = """
# Numbers Custom Terms Sub-Package

## Purpose
Terms that needed a semantic decision (ranges, locales, languages).

## Internal Components Registry

| Component | Type | Description |
| :-------- | :--- | :---------- |
| `DAY_NUMBER` | Regex Expression | Regex expression matching a two-digit day-of-month number. |
| `HOUR_NUMBER` | Regex Expression | Regex expression matching a two-digit hour in 24-hour form. |
| `LATITUDE` | Regex Expression | Regex expression matching a latitude in decimal degrees. |
| `LONGITUDE` | Regex Expression | Regex expression matching a longitude in decimal degrees. |
| `MINUTE_NUMBER` | Regex Expression | Regex expression matching a two-digit minute. |
| `MONTH_NUMBER` | Regex Expression | Regex expression matching a two-digit month number. |
| `NEGATIVE` | Regex Expression | Regex expression matching an integer less than zero. |
| `PORT_NUMBER` | Regex Expression | Regex expression matching a network port number. |
| `POSITIVE` | Regex Expression | Regex expression matching an integer greater than zero. |
| `SECOND_NUMBER` | Regex Expression | Regex expression matching a two-digit second. |
| `YEAR_NUMBER` | Regex Expression | Regex expression matching a four-digit year. |
| `ZERO` | Regex Expression | Regex expression matching an integer equal to zero. |
| `ZERO_TO_NINETY_NINE` | Regex Expression | Regex expression matching an integer from 0 to 99 without leading zeros. |
| `ZERO_TO_TWO_HUNDRED_FIFTY_FIVE` | Regex Expression | Regex expression matching an integer from 0 to 255 without leading zeros. |
"""
