_DESIGN_NOTES = """
# Web Composed Terms Sub-Package

## Purpose
Explicit combinations of other terms, and parametrized factories.

## Internal Components Registry

| Component | Type | Description |
| :-------- | :--- | :---------- |
| `API_ENDPOINT` | Regex Expression | Regex expression matching an API endpoint path. |
| `COOKIE` | Regex Expression | Regex expression matching a cookie pair. |
| `ENDPOINT` | Regex Expression | Regex expression matching an endpoint path. |
| `FRAGMENT_IDENTIFIER` | Regex Expression | Regex expression matching the text after the # of a URL. |
| `HOST` | Regex Expression | Regex expression matching a host: IPv4, IPv6 or host name. |
| `HTTPS_URL` | Regex Expression | Regex expression matching an https:// URL. |
| `HTTP_HEADER` | Regex Expression | Regex expression matching an HTTP header line. |
| `HTTP_URL` | Regex Expression | Regex expression matching an http:// URL. |
| `QUERY_STRING` | Regex Expression | Regex expression matching a query string made of key=value parameters. |
| `URL` | Regex Expression | Regex expression matching a URL with a scheme and ://. |
| `URL_FRAGMENT` | Regex Expression | Regex expression matching the fragment part of a URL. |
| `URL_HOST` | Regex Expression | Regex expression matching the host part of a URL. |
| `URL_LOCATION` | Regex Expression | Regex expression matching everything of a URL after the scheme and ://. |
| `URL_PATH` | Regex Expression | Regex expression matching the path part of a URL. |
| `URL_PORT` | Regex Expression | Regex expression matching the port part of a URL. |
| `URL_QUERY` | Regex Expression | Regex expression matching the query part of a URL. |
| `WEB_ADDRESS` | Regex Expression | Regex expression matching a web address (http or https). |
| `WEB_RESOURCE` | Regex Expression | Regex expression matching a web resource. |
"""
