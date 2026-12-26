import importlib
from pathlib import Path

import pytest

PACKAGE_NAME = "patterns"  # the part after `simplibs.`

package = importlib.import_module(f"simplibs.{PACKAGE_NAME}")

# The public names, written out. Adding or removing one is a decision.
DOMAINS: dict[str, set[str]] = {
    "addresses": {
        "EMAIL_LOCAL_PART", "IP_ADDRESS", "PO_BOX", "EMAIL_ADDRESS", "PHONE_NUMBER", "INTERNATIONAL_PHONE_NUMBER",
        "POSTAL_CODE", "ZIP_CODE", "STREET_ADDRESS",
    },
    "characters": {
        "DECIMAL_DIGIT", "NON_ZERO_DIGIT", "BINARY_DIGIT", "OCTAL_DIGIT", "SPACE", "PLUS_SIGN", "MINUS_SIGN", "DASH",
        "DOT", "COMMA", "COLON", "SEMICOLON", "SLASH", "SINGLE_QUOTE", "DOUBLE_QUOTE", "UNDERSCORE", "AT_SIGN",
        "HASH_SIGN", "DOLLAR", "PERCENT", "AMPERSAND", "ASTERISK", "EQUALS", "PIPE", "CARET", "TILDE",
        "QUESTION_MARK", "PARENTHESIS", "BRACKET", "BRACE", "PUNCTUATION", "SYMBOL", "UNICODE_LETTER", "SIGN",
        "QUOTE", "SPECIAL_CHARACTER", "ESCAPED_CHARACTER",
    },
    "communication": {
        "EMAIL", "USER_HANDLE", "MENTION", "SOCIAL_HANDLE", "HASHTAG", "SUBJECT", "REPLY_ADDRESS", "SENDER_ADDRESS",
        "RECIPIENT_ADDRESS", "EMAIL_HEADER_NAME", "EMAIL_HEADER_VALUE", "EMAIL_HEADER", "EMAIL_SUBJECT", "USERNAME",
        "DISPLAY_NAME", "MESSAGE_ID",
    },
    "dates": {
        "YEAR", "MONTH", "DAY", "DAY_OF_MONTH", "WEEKDAY", "QUARTER", "ISO_DATE", "DATE", "CALENDAR_DATE",
        "EUROPEAN_DATE", "US_DATE", "ORDINAL_DATE", "WEEK_DATE", "DATE_WITH_SEPARATOR", "DAY_OF_YEAR", "WEEK_NUMBER",
        "MONTH_NAME", "MONTH_ABBREVIATION", "WEEKDAY_NAME", "WEEKDAY_ABBREVIATION",
    },
    "formats": {
        "UUID", "GUID", "HEX_COLOR", "VERSION", "MAC_ADDRESS", "IPV4_ADDRESS", "ISBN10", "ISBN13", "ISSN",
        "BASE64_CHARACTER", "BASE64_URL_CHARACTER", "HEX_STRING", "MD5", "SHA1", "SHA256", "RGB_COLOR", "RGBA_COLOR",
        "ISBN", "HASH", "SEMVER", "IPV6_ADDRESS", "CREDIT_CARD_NUMBER", "IBAN", "BASE64", "BASE64_URL", "ULID",
        "JWT",
    },
    "identifiers": {
        "IDENTIFIER_START_CHARACTER", "IDENTIFIER_CHARACTER", "IDENTIFIER", "SIMPLE_IDENTIFIER", "NAME",
        "QUALIFIED_IDENTIFIER", "QUALIFIED_NAME", "NAMESPACE", "NAMESPACE_NAME", "VARIABLE_NAME", "CONSTANT_NAME",
        "FUNCTION_NAME", "METHOD_NAME", "CLASS_NAME", "TYPE_NAME", "MODULE_NAME", "PACKAGE_NAME", "ATTRIBUTE_NAME",
        "PROPERTY_NAME", "PARAMETER_NAME", "ARGUMENT_NAME", "ENUM_NAME", "ENUM_MEMBER_NAME", "KEY", "VALUE_NAME",
        "LABEL", "QUALIFIED_IDENTIFIER_OF", "IDENTIFIER_WITH_PREFIX", "IDENTIFIER_WITH_SUFFIX", "TAG_NAME",
        "ELEMENT_NAME",
    },
    "numbers": {
        "INTEGER", "DECIMAL", "INTEGER_PART", "FRACTIONAL_PART", "DECIMAL_SEPARATOR", "ZERO_TO_NINE", "BINARY",
        "OCTAL", "HEX", "EXPONENT", "FRACTION", "NUMBER", "SIGNED", "SIGNED_INTEGER", "SIGNED_NUMBER",
        "NON_NEGATIVE", "NON_POSITIVE", "NON_ZERO", "EXPONENT_PART", "SCIENTIFIC", "RATIONAL_NUMBER", "PERCENTAGE",
        "PERMILLE", "DIGIT_NUMBER", "ONE_DIGIT_NUMBER", "TWO_DIGIT_NUMBER", "THREE_DIGIT_NUMBER",
        "FOUR_DIGIT_NUMBER", "ZERO", "POSITIVE", "NEGATIVE", "ZERO_TO_NINETY_NINE", "ZERO_TO_TWO_HUNDRED_FIFTY_FIVE",
        "PORT_NUMBER", "YEAR_NUMBER", "MONTH_NUMBER", "DAY_NUMBER", "HOUR_NUMBER", "MINUTE_NUMBER", "SECOND_NUMBER",
        "LATITUDE", "LONGITUDE",
    },
    "programming": {
        "NUMBER_LITERAL", "OPERATOR", "COMMENT", "STRING_LITERAL", "BOOLEAN_LITERAL", "NULL_LITERAL", "KEYWORD",
        "IMPORT", "Language",
    },
    "structured": {
        "OPENING_DELIMITER", "CLOSING_DELIMITER", "DELIMITED_BY", "LIST_OF", "SEQUENCE_OF", "PAIR_OF", "WRAPPED_BY",
        "KEY_VALUE_PAIR", "KEY_VALUE", "SEPARATOR", "DELIMITER", "COMMA_SEPARATED_LIST", "SEMICOLON_SEPARATED_LIST",
        "SPACE_SEPARATED_LIST", "TAB_SEPARATED_LIST",
    },
    "text": {
        "EMPTY_TEXT", "NON_EMPTY_TEXT", "CHARACTER", "CHARACTERS", "WORD", "SINGLE_WORD", "LINE", "SINGLE_LINE",
        "WHITESPACE_TEXT", "NON_WHITESPACE_TEXT", "ALPHANUMERIC_TEXT", "ALPHA_TEXT", "DIGIT_TEXT", "LOWERCASE_TEXT",
        "UPPERCASE_TEXT", "IDENTIFIER_LIKE_TEXT", "SINGLE_QUOTED_TEXT", "DOUBLE_QUOTED_TEXT", "PARENTHESIZED_TEXT",
        "BRACKETED_TEXT", "BRACED_TEXT", "QUOTED_TEXT", "WORDS", "SPACE_SEPARATED_WORDS", "WORD_LIST",
        "COMMA_SEPARATED_TEXT", "MULTILINE_TEXT", "WHOLE_WORD", "TEXT_BETWEEN", "PREFIXED_TEXT", "SUFFIXED_TEXT",
        "TEXT_OF_LENGTH", "TEXT_OF_LENGTH_RANGE", "MIXED_CASE_TEXT", "CSV_LINE", "TEXT_UNTIL", "TEXT_AFTER",
        "TEXT_BEFORE",
    },
    "times": {
        "HOUR", "MINUTE", "SECOND", "HOUR_12", "AM", "PM", "TIME", "TIME_WITH_COLONS", "TWENTY_FOUR_HOUR_TIME",
        "COMPACT_TIME", "TIME_WITHOUT_COLONS", "MILLISECOND", "MICROSECOND", "MERIDIEM", "TIMEZONE_OFFSET",
        "UTC_OFFSET", "TIMEZONE", "TIME_WITH_SECONDS", "TIME_WITH_FRACTION", "ISO_TIME", "TWELVE_HOUR_TIME",
        "TIMEZONE_TIME", "UTC_TIME", "DATE_TIME", "TIMESTAMP", "UNIX_TIMESTAMP",
    },
    "web": {
        "URL_SCHEME", "URL_CHARACTER", "URL_USERINFO", "DOMAIN_LABEL", "SUBDOMAIN", "SECOND_LEVEL_DOMAIN", "DOMAIN",
        "DOMAIN_NAME", "HOSTNAME", "QUERY_PARAMETER", "HTTP_METHOD", "HTTP_STATUS_CODE", "HTTP_VERSION",
        "HTTP_HEADER_NAME", "HTTP_HEADER_VALUE", "COOKIE_VALUE", "COOKIE_NAME", "HOST", "URL_HOST", "URL_PORT",
        "URL_PATH", "FRAGMENT_IDENTIFIER", "URL_FRAGMENT", "URL_QUERY", "URL_LOCATION", "URL", "HTTP_URL",
        "HTTPS_URL", "WEB_ADDRESS", "WEB_RESOURCE", "ENDPOINT", "API_ENDPOINT", "QUERY_STRING", "HTTP_HEADER",
        "COOKIE", "TOP_LEVEL_DOMAIN", "URI", "URN",
    },
}

# The presets of `simplibs-regex` that the root hands on
PRESETS: set[str] = {
    "END", "END_STRING", "NON_WORD_BOUNDARY", "START", "START_STRING", "WORD_BOUNDARY", "ANY", "DIGIT", "NON_DIGIT",
    "NON_WHITESPACE", "NON_WORD_CHARACTER", "WHITESPACE", "WORD_CHARACTER", "ALPHANUMERIC", "HEX_DIGIT", "LETTER",
    "LOWERCASE_LETTER", "UPPERCASE_LETTER", "ATOMIC_GROUP", "CASE_INSENSITIVE", "NAMED_GROUP", "NON_CAPTURING",
    "VERBOSE_GROUP", "WITH_FLAGS", "LOOKAHEAD", "LOOKBEHIND", "NEGATIVE_LOOKAHEAD", "NEGATIVE_LOOKBEHIND",
    "BACKSLASH", "BELL", "CARRIAGE_RETURN", "FORM_FEED", "NEWLINE", "TAB", "VERTICAL_TAB", "AT_LEAST", "BETWEEN",
    "EXACTLY", "ONE_OR_MORE", "OPTIONAL", "ZERO_OR_MORE",
}

EXPECTED: set[str] = {"SimplibsPatternsError"} | PRESETS | {name for names in DOMAINS.values() for name in names}

# Besides the public names the root shows only these sub-packages
SUBPACKAGES: set[str] = {*DOMAINS, "exceptions"}

# The parametrized factories
CALLABLES: tuple[str, ...] = (
    "BOOLEAN_LITERAL", "COMMENT", "DATE_WITH_SEPARATOR", "DELIMITED_BY", "DIGIT_NUMBER", "IDENTIFIER_WITH_PREFIX",
    "IDENTIFIER_WITH_SUFFIX", "IMPORT", "KEYWORD", "LIST_OF", "NULL_LITERAL", "OPERATOR", "PAIR_OF", "PREFIXED_TEXT",
    "QUALIFIED_IDENTIFIER_OF", "SEQUENCE_OF", "SIGNED", "STRING_LITERAL", "SUFFIXED_TEXT", "TEXT_AFTER",
    "TEXT_BEFORE", "TEXT_BETWEEN", "TEXT_OF_LENGTH", "TEXT_OF_LENGTH_RANGE", "TEXT_UNTIL", "WHOLE_WORD",
    "WRAPPED_BY",
)
CLASSES: tuple[str, ...] = ("SimplibsPatternsError", "Language")

# Every term of the root is the very object of its domain
ORIGINS: dict[str, str] = {name: domain for domain, names in DOMAINS.items() for name in names}


def test_the_public_names_are_exactly_the_agreed_ones() -> None:
    assert set(package.__all__) == EXPECTED


def test_no_name_is_listed_twice() -> None:
    assert len(package.__all__) == len(set(package.__all__))


@pytest.mark.parametrize("name", sorted(EXPECTED))
def test_every_public_name_exists(name: str) -> None:
    assert hasattr(package, name)


def test_a_star_import_brings_exactly_the_public_names() -> None:
    namespace: dict = {}
    exec(f"from simplibs.{PACKAGE_NAME} import *", namespace)
    namespace.pop("__builtins__")
    assert set(namespace) == EXPECTED


def test_nothing_else_is_public() -> None:
    # Besides the public names, the package shows only its own sub-packages.
    public = {name for name in dir(package) if not name.startswith("_")}
    assert public - set(package.__all__) <= SUBPACKAGES


@pytest.mark.parametrize("name", CALLABLES)
def test_the_functions_are_callable(name: str) -> None:
    assert callable(getattr(package, name))


@pytest.mark.parametrize("name", CLASSES)
def test_the_classes_are_classes(name: str) -> None:
    assert isinstance(getattr(package, name), type)


@pytest.mark.parametrize("domain", sorted(DOMAINS))
def test_a_sub_package_lists_exactly_its_agreed_names(domain: str) -> None:
    module = importlib.import_module(f"simplibs.{PACKAGE_NAME}.{domain}")
    assert set(module.__all__) == DOMAINS[domain]
    assert len(module.__all__) == len(set(module.__all__))
    assert all(hasattr(module, name) for name in module.__all__)


@pytest.mark.parametrize(("name", "origin"), sorted(ORIGINS.items()))
def test_a_root_name_is_the_very_object_of_its_sub_package(name: str, origin: str) -> None:
    module = importlib.import_module(f"simplibs.{PACKAGE_NAME}.{origin}")
    assert getattr(package, name) is getattr(module, name), name


def test_the_package_is_marked_as_typed() -> None:
    assert (Path(package.__file__).parent / "py.typed").is_file()


def test_every_preset_is_the_very_object_of_simplibs_regex() -> None:
    regex = importlib.import_module("simplibs.regex")
    assert [name for name in sorted(PRESETS) if getattr(package, name) is not getattr(regex, name)] == []
