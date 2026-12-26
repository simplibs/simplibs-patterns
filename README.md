# 📚 `simplibs-patterns`

[![PyPI](https://img.shields.io/pypi/v/simplibs-patterns)](https://pypi.org/project/simplibs-patterns/)
[![Python](https://img.shields.io/badge/python-3.11%2B-blue)](https://www.python.org/downloads/)
[![Licence](https://img.shields.io/badge/licence-MIT-green)](https://github.com/simplibs/simplibs-patterns/blob/main/LICENSE)
[![tests](https://github.com/simplibs/simplibs-patterns/actions/workflows/tests.yml/badge.svg)](https://github.com/simplibs/simplibs-patterns/actions)

**A ready-made vocabulary of regular expressions: dates, numbers, URLs, identifiers and more, each under a name you can read.**

`simplibs-regex` builds regular expressions out of objects. `simplibs-patterns` gives the common ones
a name: 307 documented terms in twelve domains, which you use as they are or combine into your own.

```python
from simplibs.regex import RegexPattern
from simplibs.patterns import ISO_DATE

pattern = RegexPattern(ISO_DATE)
pattern.search("Released on 2026-09-30.").group()   # -> '2026-09-30'
```

> The logic (containers, elements, compiling) lives in
> [`simplibs-regex`](https://pypi.org/project/simplibs-regex/). This library holds definitions only.

---

## 🧭 The Core Philosophy

A regular expression is usually written on the spot, copied from somewhere, and trusted until it
meets the input it was never tried on. Nobody can tell from the line what it was meant to accept.
`simplibs-patterns` takes those traps seriously:

* **One term, one file, one docstring.** Hovering over a name shows what it matches, the equivalent
  regex and examples of what it does and does not accept.
* **Composable.** Small terms are combined by factories such as `LIST_OF` and `PAIR_OF`, instead of
  a flat list of hundreds of special cases.
* **A language is a parameter.** `COMMENT(Language.PYTHON)`, not one term per language.
* **ASCII where the format is ASCII.** Numbers, formats and web terms do not accept digits or letters
  of other scripts.
* **Shape, not truth.** A regex cannot verify a check digit or that 31 February does not exist. Each
  docstring says what is not checked.

```python
from simplibs.regex import RegexPattern
from simplibs.patterns import INTEGER, LIST_OF

RegexPattern(LIST_OF(INTEGER)).fullmatch("1,22,333").group()   # -> '1,22,333'
LIST_OF("1")                                                   # -> raises: not a regex expression
```

---

## 📦 Installation

```bash
pip install simplibs-patterns
```

Requires Python 3.11+. Runtime dependencies (installed automatically):
[`simplibs-exception`](https://pypi.org/project/simplibs-exception/) (the error cards) and
[`simplibs-regex`](https://pypi.org/project/simplibs-regex/) (the objects the terms are built from).

---

## 🚀 Quick Start in 60 Seconds

### Level 1: Use a term

```python
from simplibs.regex import RegexPattern
from simplibs.patterns import IPV4_ADDRESS

RegexPattern(IPV4_ADDRESS).fullmatch("192.168.0.1") is not None   # -> True
RegexPattern(IPV4_ADDRESS).fullmatch("192.168.0.256") is None     # -> True
```

### Level 2: Combine terms

```python
from simplibs.regex import RegexPattern
from simplibs.patterns import IDENTIFIER, INTEGER, PAIR_OF

setting = RegexPattern(PAIR_OF(IDENTIFIER, INTEGER))
setting.fullmatch("retries=3").group()   # -> 'retries=3'
setting.fullmatch("retries=x") is None   # -> True
```

### Level 3: Choose a language

```python
from simplibs.regex import RegexPattern
from simplibs.patterns import COMMENT, Language

comment = RegexPattern(COMMENT(Language.JAVASCRIPT))
comment.findall("a = 1 /* one */ // two")   # -> ['/* one */', '// two']
```

### Level 4: Build your own term

```python
from simplibs.regex import RegexPattern, NAMED_GROUP
from simplibs.patterns import DASH, DIGIT_NUMBER, YEAR

invoice = NAMED_GROUP(YEAR, "year") + DASH + NAMED_GROUP(DIGIT_NUMBER(4), "number")
RegexPattern(invoice).search("Invoice 2026-0042").group("number")   # -> '0042'
```

A term matches anywhere in a text with `search`. Use `fullmatch` to check a whole value.

---

## 🛠️ Architecture & Package Structure

```text
src/simplibs/patterns/
├── characters/ … programming/   ◄── twelve domains of terms (see Quick Reference)
│   ├── pure/                    ◄── named concepts
│   ├── composed/                ◄── combinations of other terms, factories
│   └── custom/                  ◄── terms that needed a decision (ranges, locales, languages)
├── exceptions/                  ◄── SimplibsPatternsError
└── _validations/                ◄── argument checks (private)
```

The root exports every term, the `Language` enum, `SimplibsPatternsError` and the presets of
`simplibs-regex`. Each domain can also be imported on its own.

```python
from simplibs.patterns import ISO_DATE, PORT_NUMBER   # everything, from the root
from simplibs.patterns.dates import ISO_DATE          # the same object, from its domain
from simplibs.patterns.web import URL
```

---

## 📖 Quick Reference

307 terms are defined by this library. Every name, with its full description, is in the reference
of its domain.

| Domain | Terms | What it covers | Reference |
|---|---|---|---|
| 🔡 `characters` | 37 | Single characters and character classes: digits, punctuation, symbols, the escape syntax | [README_PATTERNS_CHARACTERS](https://github.com/simplibs/simplibs-patterns/blob/main/docs/README_PATTERNS_CHARACTERS.md) |
| 📝 `text` | 38 | Words, lines, quoted and bracketed text, `TEXT_BETWEEN`, `TEXT_UNTIL` | [README_PATTERNS_TEXT](https://github.com/simplibs/simplibs-patterns/blob/main/docs/README_PATTERNS_TEXT.md) |
| 🔢 `numbers` | 42 | Integers, decimals, signs, bases, scientific notation, bounded ranges | [README_PATTERNS_NUMBERS](https://github.com/simplibs/simplibs-patterns/blob/main/docs/README_PATTERNS_NUMBERS.md) |
| 🏷️ `identifiers` | 31 | Plain and dotted identifiers, role names, tag names, prefixes and suffixes | [README_PATTERNS_IDENTIFIERS](https://github.com/simplibs/simplibs-patterns/blob/main/docs/README_PATTERNS_IDENTIFIERS.md) |
| 📅 `dates` | 20 | Date components, month and weekday names, ISO, European, US and week dates | [README_PATTERNS_DATES](https://github.com/simplibs/simplibs-patterns/blob/main/docs/README_PATTERNS_DATES.md) |
| 🕒 `times` | 26 | Time components, time zones, date-times and timestamps | [README_PATTERNS_TIMES](https://github.com/simplibs/simplibs-patterns/blob/main/docs/README_PATTERNS_TIMES.md) |
| 🧱 `structured` | 15 | Lists, pairs, delimited and wrapped items, mostly as factories | [README_PATTERNS_STRUCTURED](https://github.com/simplibs/simplibs-patterns/blob/main/docs/README_PATTERNS_STRUCTURED.md) |
| 🧬 `formats` | 27 | UUID, colors, versions, MAC and IP addresses, ISBN, IBAN, Base64, hashes, JWT | [README_PATTERNS_FORMATS](https://github.com/simplibs/simplibs-patterns/blob/main/docs/README_PATTERNS_FORMATS.md) |
| 📬 `addresses` | 9 | IP, email, phone numbers, postal codes, street addresses | [README_PATTERNS_ADDRESSES](https://github.com/simplibs/simplibs-patterns/blob/main/docs/README_PATTERNS_ADDRESSES.md) |
| 💬 `communication` | 16 | Handles, hashtags, display names, message ids, email headers | [README_PATTERNS_COMMUNICATION](https://github.com/simplibs/simplibs-patterns/blob/main/docs/README_PATTERNS_COMMUNICATION.md) |
| 🌐 `web` | 38 | URLs and their parts, hosts, query strings, HTTP, cookies | [README_PATTERNS_WEB](https://github.com/simplibs/simplibs-patterns/blob/main/docs/README_PATTERNS_WEB.md) |
| 💻 `programming` | 8 | Comments, strings, keywords, imports, literals and operators per language | [README_PATTERNS_PROGRAMMING](https://github.com/simplibs/simplibs-patterns/blob/main/docs/README_PATTERNS_PROGRAMMING.md) |

---

## 🧩 Propagated Regex Presets

The presets of `simplibs-regex` (anchors, character classes, literals, lookarounds, quantifiers and
groups) can be imported from `simplibs.patterns` too. They are the same objects, not copies.

➡️ [README_REGEX_PRESETS of simplibs-regex](https://github.com/simplibs/simplibs-regex/blob/main/docs/README_REGEX_PRESETS.md)

---

## 🔤 Good to Know

* **`WORD` is a whole word** (one or more word characters); a single one is `WORD_CHARACTER`.
* **Text terms follow Unicode, format terms do not.** Use `UNICODE_LETTER` or `WORD_CHARACTER` for
  human text.
* **Case-sensitive.** `January` or `GET` match exactly; pass the `IGNORECASE` flag to `RegexPattern`
  to relax it.

---

## 🎯 A Note on Scope

The terms are a shared vocabulary, not validators of meaning, and not parsers of a language. From
version 1.0.0 the public names and what they accept follow semantic versioning; the vocabulary grows
by adding terms.

---

## ⚠️ Exceptions

The library raises few errors of its own. Each is a structured
[`simplibs.exception`](https://pypi.org/project/simplibs-exception/) card and also a
`SimplibsPatternsError`. Other wrong arguments are refused by `simplibs-regex` with a
`SimplibsRegexError`, which `SimplibsPatternsError` does not catch.

| Error name | Class | Wraps | Raised when |
|------------|-------|-------|-------------|
| `PATTERNS_REGEX_ARGUMENT_INVALID_ERROR` | `ParamError` | `TypeError` | A composing factory gets something that is not a regex expression |
| `PATTERNS_LANGUAGE_INVALID_ERROR` | `ParamError` | `TypeError` | A language factory gets something that is not a `Language` member |
| `PATTERNS_DIGIT_COUNT_ZERO_ERROR` | `ParamError` | `ValueError` | `DIGIT_NUMBER` is asked for zero digits |

---

## 🔗 Related libraries

* **[`simplibs-regex`](https://pypi.org/project/simplibs-regex/)** — the objects every term is built from, and the compiler.
* **[`simplibs-exception`](https://pypi.org/project/simplibs-exception/)** — the error cards raised for a wrong argument.

---

## ☯️ About simplibs

All libraries in the **simplibs** (Simple Libraries) ecosystem share a common
engineering philosophy:

* **Dyslexia-friendly:**
We actively minimize cognitive load. Code is atomized into small, self-contained units,
files are named directly after the logical task they perform, and explanations describe
*why* something is designed, not just *what* it is.
* **Programmer's Zen:**
Nothing should be missing, and nothing should be superfluous. We value clean execution
paths and robust, understandable code architectures over rushed, messy feature sets.
* **Defensive Style:**
We actively anticipate edge cases and failure modes so that only safe operational paths
remain. Our code is built to degrade gracefully rather than crash unexpectedly.
* **Minimalism:**
Find the most direct path to the goal in as few operational steps as possible without
taking shortcuts on safety, readability, or completeness.
* **Code as Craft:**
Code should be pleasant to look at, readable at a glance, and evoke structural harmony.
We treat software engineering as a precision trade.

---

### 🤝 Contributing & Community

This is an **open-source project** built with love and care. We strongly believe in
community collaboration and welcome any feedback, bug reports, or feature ideas!

* **Want to contribute?** Feel free to open an Issue or submit a Pull Request.
* **Want to get in touch?** If you'd like to discuss the project further, collaborate,
  or just say hello, feel free to open a GitHub Issue or start a Discussion.

---

### 📝 License

This library is released under the **MIT License**. Build great things!

---
