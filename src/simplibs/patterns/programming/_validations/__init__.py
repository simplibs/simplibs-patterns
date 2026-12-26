from .validate_language import validate_language


_DESIGN_NOTES = """
# Programming Validations

## Purpose
Argument checks shared by the language-dependent factories of `programming`.

## Internal Components Registry

| Component           | Type     | Description                                    |
| :------------------ | :------- | :--------------------------------------------- |
| `validate_language` | Function | Refuses anything that is not a `Language`.     |
"""
