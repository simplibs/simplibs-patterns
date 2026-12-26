from .validate_regex_argument import validate_regex_argument


_DESIGN_NOTES = """
# Root Validations Sub-Package

## Purpose
Argument checks shared by factories of several domains.

## Internal Components Registry

| Component                 | Type     | Description                                |
| :------------------------ | :------- | :----------------------------------------- |
| `validate_regex_argument` | Function | Refuses anything that is not a `Regex`.    |
"""
