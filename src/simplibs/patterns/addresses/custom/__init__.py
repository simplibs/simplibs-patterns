_DESIGN_NOTES = """
# Addresses Custom Terms Sub-Package

## Purpose
Terms that needed a semantic decision (ranges, locales, languages).

## Internal Components Registry

| Component | Type | Description |
| :-------- | :--- | :---------- |
| `EMAIL_ADDRESS` | Regex Expression | Regex expression matching an email address. |
| `INTERNATIONAL_PHONE_NUMBER` | Regex Expression | Regex expression matching an international phone number in E.164 form. |
| `PHONE_NUMBER` | Regex Expression | Regex expression matching a phone number in a lenient written form. |
| `POSTAL_CODE` | Regex Expression | Regex expression matching a postal code in a generic international form. |
| `STREET_ADDRESS` | Regex Expression | Regex expression matching a street address line in a lenient form. |
| `ZIP_CODE` | Regex Expression | Regex expression matching a US ZIP code. |
"""
