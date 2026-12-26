_DESIGN_NOTES = """
# Times Composed Terms Sub-Package

## Purpose
Explicit combinations of other terms, and parametrized factories.

## Internal Components Registry

| Component | Type | Description |
| :-------- | :--- | :---------- |
| `DATE_TIME` | Regex Expression | Regex expression matching a date and a time together. |
| `ISO_TIME` | Regex Expression | Regex expression matching a time in ISO 8601 form. |
| `MERIDIEM` | Regex Expression | Regex expression matching an AM/PM marker. |
| `MICROSECOND` | Regex Expression | Regex expression matching six digits of microseconds. |
| `MILLISECOND` | Regex Expression | Regex expression matching three digits of milliseconds. |
| `TIMEZONE` | Regex Expression | Regex expression matching an ISO 8601 time zone designator. |
| `TIMEZONE_OFFSET` | Regex Expression | Regex expression matching a UTC offset such as +02:00. |
| `TIMEZONE_TIME` | Regex Expression | Regex expression matching an ISO time with a time zone. |
| `TIME_WITH_FRACTION` | Regex Expression | Regex expression matching a time with seconds and a fractional part. |
| `TIME_WITH_SECONDS` | Regex Expression | Regex expression matching a time in HH:MM:SS form. |
| `TWELVE_HOUR_TIME` | Regex Expression | Regex expression matching a time in 12-hour form with AM/PM. |
| `UTC_OFFSET` | Regex Expression | Regex expression matching a UTC offset. |
| `UTC_TIME` | Regex Expression | Regex expression matching an ISO time in UTC. |
"""
