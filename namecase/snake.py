"""Convert names to snake_case."""
import re

_WORD = re.compile(r"[A-Z]+(?=[A-Z][a-z]|\d|\b|_)|[A-Z]?[a-z]+|[A-Z]+|\d+")


def to_snake_case(name: str) -> str:
    """Return name in snake_case.

    >>> to_snake_case("HelloWorld")
    'hello_world'
    >>> to_snake_case("parseHTTPResponse")
    'parse_http_response'
    >>> to_snake_case("kebab-case name")
    'kebab_case_name'
    >>> to_snake_case("")
    ''
    """
    return "_".join(w.lower() for w in _WORD.findall(name))
