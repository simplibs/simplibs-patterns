_DESIGN_NOTES = """
# Identifiers Composed Terms Sub-Package

## Purpose
Explicit combinations of other terms, and parametrized factories.

## Internal Components Registry

| Component | Type | Description |
| :-------- | :--- | :---------- |
| `IDENTIFIER_WITH_PREFIX` | Factory | Build a regex expression matching an identifier part that follows a fixed prefix. |
| `IDENTIFIER_WITH_SUFFIX` | Factory | Build a regex expression matching an identifier part followed by a fixed suffix. |
| `QUALIFIED_IDENTIFIER_OF` | Factory | Build a regex expression matching a dotted identifier with an exact number of parts. |
"""
