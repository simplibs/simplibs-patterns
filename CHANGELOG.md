# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/),
and this project adheres to [Semantic Versioning](https://semver.org/).

---

## [1.0.0] - 2026-12-26

First stable release. Public names and what they accept now follow semantic versioning.

### 🔄 Changed

* `OPERATOR` is now a factory, `OPERATOR(language)`, with one operator set for Python and one for JavaScript.
* `PHONE_NUMBER` requires 7 to 20 digits, with at most three separators between two of them.
* `EMAIL_LOCAL_PART` and the terms built on it refuse a leading, trailing or doubled dot.
* `COOKIE_VALUE`, `URL_USERINFO`, `QUERY_PARAMETER` and the terms built on them accept ASCII only.
* `STRING_LITERAL(Language.PYTHON)` matches triple-quoted strings; `COMMENT(Language.JAVASCRIPT)` matches block comments.
* `IMPORT` matches `import a, b` and the JavaScript default-plus-named and default-plus-namespace forms.
* `KEYWORD(Language.JAVASCRIPT)` includes `enum`, `false`, `null` and `true`.
* A language factory or a composing factory refuses a wrong argument with a `ParamError`; so does `DIGIT_NUMBER(0)`.

### ✨ Added

* `SimplibsPatternsError`, the mark of every exception raised by the library.
* Error names: `PATTERNS_REGEX_ARGUMENT_INVALID_ERROR`, `PATTERNS_LANGUAGE_INVALID_ERROR`, `PATTERNS_DIGIT_COUNT_ZERO_ERROR`
* `__all__` in every domain.

### 🐛 Fixed

* `search` no longer returns a shortened match for `IPV6_ADDRESS`, `IP_ADDRESS`, `NON_NEGATIVE`, `NON_POSITIVE`, `HOST`, `URL_HOST` and the URL terms.
* `TEXT_BETWEEN` can no longer join two enclosed parts under `fullmatch`.

### 📋 Improved

* One test file per source file, with 100 % coverage of lines and branches.
* The helper READMEs are brought in line with the docstrings; the reference of the presets is now the one of `simplibs-regex`.

### 🔗 Dependencies

* `simplibs-exception>=1.5.0` — the error cards
* `simplibs-regex>=1.0.0` — the objects the terms are built from

---

## [0.1.0] - 2026-10-01

### ✨ Added

#### Vocabulary

* **349 ready-made regex expressions** available through `simplibs-patterns`:
  * **308 domain-specific patterns** defined directly by this library, covering 12 domains:
    * `characters` — digits, letters, whitespace, punctuation, symbols, signs and the generic escape sequence.
    * `text` — words, lines, quoted and bracketed text, character-class texts, `WHOLE_WORD`, `TEXT_BETWEEN`, `TEXT_UNTIL`, `TEXT_AFTER`, `TEXT_BEFORE`.
    * `numbers` — integers, decimals, signs, bases, scientific notation, fractions, percentages, fixed-digit numbers, bounded ranges (`0–255`, `0–65535`), months, days, hours, minutes, seconds, latitude and longitude.
    * `identifiers` — plain and dotted identifiers, language-neutral role names, markup tag names, prefix/suffix helpers.
    * `dates` — date components, English month and weekday names, ISO, European, US, ordinal and week dates.
    * `times` — time components, AM/PM, time zones, ISO, 12-hour and 24-hour times, date-times and timestamps.
    * `structured` — `DELIMITED_BY`, `LIST_OF`, `SEQUENCE_OF`, `PAIR_OF`, `WRAPPED_BY`, key=value pairs and separated lists.
    * `formats` — UUID, colors, versions, SemVer, MAC / IPv4 / IPv6 addresses, ISBN, ISSN, IBAN, card numbers, Base64, hashes, ULID, JWT.
    * `addresses` — IP, email, phone numbers, postal codes, ZIP codes, street addresses, P.O. boxes.
    * `communication` — user names, handles, hashtags, display names, message ids, email headers.
    * `web` — URLs and their components, domains and hosts, query strings, HTTP methods, status codes, headers, versions and cookies.
    * `programming` — language-dependent `COMMENT`, `STRING_LITERAL`, `BOOLEAN_LITERAL`, `NULL_LITERAL`, `KEYWORD` and `IMPORT`, selected by the `Language` enum (`PYTHON`, `JAVASCRIPT`), plus `OPERATOR` and `NUMBER_LITERAL`.
  * **41 foundational presets propagated from `simplibs-regex`**, providing reusable building blocks for anchors, character classes, groups, literals, lookarounds and quantifiers. These presets remain fully implemented in `simplibs-regex` and are exposed here as part of the unified vocabulary.

* Each domain is sorted into `pure/` (named concepts), `composed/` (combinations of other terms and parametrized factories) and `custom/` (terms that needed a semantic decision).
* Every term has a hover-friendly docstring with **Init Params**, **Pattern**, optional **Notes** and an **Example** showing text that does and does not match.
* Domain and root `__init__.py` files with a `_DESIGN_NOTES` registry table; the whole vocabulary is importable from `simplibs.patterns`.

#### Documentation

* A main `README.md` and one detailed reference per domain (`docs/README_PATTERNS_*.md`) with a table of contents and one identical card per term.

### 📋 Improved

* **ASCII by default**: numeric and format terms are built on `DECIMAL_DIGIT` (`0`–`9`) instead of the Unicode-aware `DIGIT`, so digits of other scripts never validate as years, ports or IP octets. `UNICODE_LETTER` is provided for human text.
* **Exact ranges**: month, day, hour, minute, second, day of year, week number, port, `0–255`, latitude and longitude are exact and were verified against every value in their range.
* **Verified formats**: `IPV4_ADDRESS` and `IPV6_ADDRESS` were verified against Python's `ipaddress` module.

### ⚠️ Known Limitations

* Check digits (ISBN, ISSN, IBAN, credit cards) and calendar validity (31 February) cannot be verified by a regular expression; each docstring states what is and is not checked.
* Names of months and weekdays are English and case-sensitive.
* Quoted and bracketed text is not nested and has no escape handling; quoted CSV fields are not supported.
* Locale-specific formats (postal codes, phone numbers, street addresses) are lenient generic heuristics.
* Language-dependent terms support `PYTHON` and `JAVASCRIPT` only; block comments, triple-quoted strings and f-strings are not covered yet.

### 🔗 Dependencies

* `simplibs-regex` — the expression tree these definitions are built from.

---

## Legend

* 🔄 **Changed** — modifications to existing functionality
* ✨ **Added** — new features and components
* 🐛 **Fixed** — bug fixes
* 📋 **Improved** — enhancements to existing features
* ⚠️ **Deprecated** — deprecated functionality (not used yet in this project)
* 🗑️ **Removed** — removed functionality (not used yet in this project)
