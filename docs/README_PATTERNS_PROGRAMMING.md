# 💻 `patterns/programming` — Detailed Reference

Source-code constructs that depend on the language — comments, strings, keywords, imports, literals — selected with a `Language` enum, plus a language-neutral numeric literal.

Every card below is the term's full docstring. Terms are grouped by how they are defined: **composed** (built from other terms, or a parametrized factory) and **custom** (needed a semantic decision — read its notes).

All expressions are `simplibs.regex` objects: combine them with `+` (sequence) and `|` (alternation), wrap them with the presets (`ONE_OR_MORE`, `NAMED_GROUP`, …) and compile with `RegexPattern`.

---

## 🧭 Table of Contents

**composed**:

- [`NUMBER_LITERAL`](#number_literal)

**custom**:

- [`OPERATOR`](#operator)
- [`COMMENT`](#comment)
- [`STRING_LITERAL`](#string_literal)
- [`BOOLEAN_LITERAL`](#boolean_literal)
- [`NULL_LITERAL`](#null_literal)
- [`KEYWORD`](#keyword)
- [`IMPORT`](#import)

**enums**:

- [`Language`](#language)

- [Errors of this package](#errors-of-this-package)

[⬅️ Back to main README](../README.md#-quick-reference)

---

### `NUMBER_LITERAL`

Regex expression matching an unsigned numeric literal.

**Init Params:**
*(no parameters)*

**Pattern:**
A `SCIENTIFIC` number, a `DECIMAL` or an `INTEGER`.

```regex
(?:[0-9]+\.[0-9]+|[0-9]+)[eE][+\-]?[0-9]+|[0-9]+\.[0-9]+|[0-9]+
```

**Notes:**

Unsigned: a leading minus is an operator in source code. Language-specific forms (0x, 1_000, 10n) are not covered.

**Example usage:**
```python
NUMBER_LITERAL
# Matches: "42", "3.14", "1e10", "2.5E-3"
# Does not match: "", "abc", "1.", "-5"
```

[▲ Back to top](#-table-of-contents)

---

### `OPERATOR`

Build a regex expression matching a symbolic operator of the given language.

**Init Params:**
* `language` (*Language*): The programming language whose operators are used.

**Pattern:**
Arithmetic, comparison, assignment, bitwise and (JavaScript) logical and optional-chaining
operators, longest first.

**Notes:**

Word operators (`and`, `not`, `in`, `typeof` ...) are keywords, see `KEYWORD`.
Punctuators such as `->`, `=>`, `.` and the ternary `? :` are not operators here.
The context is not examined: an operator inside a string or a comment is found too.

**Example usage:**
```python
pattern = OPERATOR(Language.JAVASCRIPT)
# Matches: "===", "!==", "&&", "??=", "+"
# Does not match: "=>", "a", "", "and"
```

[▲ Back to top](#-table-of-contents)

---

### `COMMENT`

Build a regex expression matching a comment in the given language.

**Init Params:**
* `language` (*Language*): The programming language whose comment syntax is used.

**Pattern:**
Python: from `#` to the end of the line. JavaScript: from `//` to the end of the line, or a
`/* ... */` block, which may span lines.

**Notes:**

A comment marker inside a string literal is not distinguished from a real one.
Python docstrings are strings, see `STRING_LITERAL`.

**Example usage:**
```python
pattern = COMMENT(Language.PYTHON)
# Regex: \#.*
# Finds "# set x" in "x = 1  # set x"
# No match in: "x = 1"
```

[▲ Back to top](#-table-of-contents)

---

### `STRING_LITERAL`

Build a regex expression matching a string literal in the given language.

**Init Params:**
* `language` (*Language*): The programming language whose string syntax is used.

**Pattern:**
A quoted string with backslash escapes: single or double quotes, plus triple quotes (Python)
or backticks (JavaScript).

**Notes:**

Only triple-quoted and backtick strings may span lines. Prefixes (f, r, b) are not part of the match
and template-literal interpolation is not examined.

**Example usage:**
```python
pattern = STRING_LITERAL(Language.PYTHON)
# Finds "'hi'" in "x = 'hi'"
# Finds '"a \" b"' in 'print("a \" b")'
# No match in: "x = 1", "'open"
```

[▲ Back to top](#-table-of-contents)

---

### `BOOLEAN_LITERAL`

Build a regex expression matching a boolean literal in the given language.

**Init Params:**
* `language` (*Language*): The programming language whose boolean literals are used.

**Pattern:**
`True` / `False` for Python, `true` / `false` for JavaScript, as whole words.

**Example usage:**
```python
pattern = BOOLEAN_LITERAL(Language.PYTHON)
# Regex: \bTrue\b|\bFalse\b
# Finds "True" in "flag = True"
# No match in: "flag = true", "Truely"
```

[▲ Back to top](#-table-of-contents)

---

### `NULL_LITERAL`

Build a regex expression matching the null literal of the given language.

**Init Params:**
* `language` (*Language*): The programming language whose null literal is used.

**Pattern:**
`None` for Python, `null` for JavaScript, as a whole word.

**Example usage:**
```python
pattern = NULL_LITERAL(Language.JAVASCRIPT)
# Regex: \bnull\b
# Finds "null" in "x = null"
# No match in: "x = None", "nullable"
```

[▲ Back to top](#-table-of-contents)

---

### `KEYWORD`

Build a regex expression matching a reserved keyword of the given language.

**Init Params:**
* `language` (*Language*): The programming language whose keywords are used.

**Pattern:**
Any reserved word of the language, as a whole word.

**Notes:**

Reserved words, including the literals (`True`, `None`, `null` ...). Soft keywords (Python `match`, `case`, `type`)
are not included.

**Example usage:**
```python
pattern = KEYWORD(Language.PYTHON)
# Finds "def" in "def main():"
# Finds "lambda" in "x = lambda: 0"
# No match in: "define", "x = 1"
```

[▲ Back to top](#-table-of-contents)

---

### `IMPORT`

Build a regex expression matching an import statement in the given language.

**Init Params:**
* `language` (*Language*): The programming language whose import syntax is used.

**Pattern:**
Python: `import a.b [as c], d` or `from a.b import x [as y], z` (relative dots and `*` allowed).
JavaScript: `import x from "m"`, `import { a, b as c } from "m"`, `import * as ns from "m"`, `import x, { a } from "m"`, `import x, * as ns from "m"` or `import "m"`.

**Notes:**

Matches one statement on one line. Parenthesised or multi-line imports are not covered.

**Example usage:**
```python
pattern = IMPORT(Language.PYTHON)
# Matches: "import os", "import os.path as p", "from os import path", "from . import x"
# Does not match: "import", "from os", "importos", "import os as"
```

[▲ Back to top](#-table-of-contents)

---

### `Language`

Programming language selector for language-dependent regex expressions.

Members:
    PYTHON: The Python language.
    JAVASCRIPT: The JavaScript language.

**Example usage:**
```python
COMMENT(Language.PYTHON)
# Matches: "# a comment"
COMMENT(Language.JAVASCRIPT)
# Matches: "// a comment"
```

[▲ Back to top](#-table-of-contents)

---

## Errors of this package

| Error name | Card | Wraps | Raised by | When |
|---|---|---|---|---|
| `PATTERNS_LANGUAGE_INVALID_ERROR` | `ParamError` | `TypeError` | every factory of this domain | `language` is not a `Language` member |

Every card is also a `SimplibsPatternsError`. Other wrong values are refused by `simplibs-regex`
with its own cards (`SimplibsRegexError`).

---

[⬅️ Back to main README](../README.md#-quick-reference)
