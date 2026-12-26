_DESIGN_NOTES = """
# Structured Composed Terms Sub-Package

## Purpose
Explicit combinations of other terms, and parametrized factories.

## Internal Components Registry

| Component | Type | Description |
| :-------- | :--- | :---------- |
| `DELIMITED_BY` | Factory | Build a regex expression matching one or more items separated by a delimiter. |
| `KEY_VALUE` | Regex Expression | Regex expression matching a key=value pair. |
| `KEY_VALUE_PAIR` | Regex Expression | Regex expression matching a key=value pair. |
| `LIST_OF` | Factory | Build a regex expression matching a list of items, comma-separated by default. |
| `PAIR_OF` | Factory | Build a regex expression matching a key and a value joined by a separator. |
| `SEQUENCE_OF` | Factory | Build a regex expression matching one or more consecutive items without separators. |
| `WRAPPED_BY` | Factory | Build a regex expression matching an item wrapped between an opening and a closing expression. |
"""
