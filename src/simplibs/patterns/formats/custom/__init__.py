_DESIGN_NOTES = """
# Formats Custom Terms Sub-Package

## Purpose
Terms that needed a semantic decision (ranges, locales, languages).

## Internal Components Registry

| Component | Type | Description |
| :-------- | :--- | :---------- |
| `BASE64` | Regex Expression | Regex expression matching a padded Base64 string. |
| `BASE64_URL` | Regex Expression | Regex expression matching a URL-safe Base64 string. |
| `CREDIT_CARD_NUMBER` | Regex Expression | Regex expression matching a credit card number without separators. |
| `IBAN` | Regex Expression | Regex expression matching an IBAN without spaces. |
| `IPV6_ADDRESS` | Regex Expression | Regex expression matching an IPv6 address. |
| `JWT` | Regex Expression | Regex expression matching a JSON Web Token. |
| `SEMVER` | Regex Expression | Regex expression matching a semantic version (SemVer 2.0). |
| `ULID` | Regex Expression | Regex expression matching a ULID. |
"""
