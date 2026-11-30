"""Foundation: FOFA syntax, value escaping, and legality checks.

Acceptance criteria
- Quoted values preserve quotes and backslashes as FOFA escaped text.
- ``&&`` / ``||`` groups keep OR inside parentheses when mixed with AND.
- Ports outside 0..65535 and non-IPv4 addresses are rejected.
- Certificate serial numbers with colon-separated hex become decimal strings.
- Favicon bytes hash to FOFA's signed MurmurHash3 of standard Base64.

Test requirements
- tests/test_01_foundation.py covers escaping, joins, ports, IPs, B-segments,
  serial conversion, icon hash, and query linting.
"""

from fofa_nl2query.foundation.checks import (
    UNCONVERTIBLE,
    is_legal_ipv4_or_cidr,
    is_legal_port,
    ipv4_b_segment,
    lint_query,
)
from fofa_nl2query.foundation.iconhash import fofa_icon_hash
from fofa_nl2query.foundation.syntax import (
    all_of,
    any_of,
    at_least_nonempty,
    cert_serial_decimal,
    empty_exact,
    flag,
    nonempty,
    term,
)

__all__ = [
    "UNCONVERTIBLE",
    "all_of",
    "any_of",
    "at_least_nonempty",
    "cert_serial_decimal",
    "empty_exact",
    "flag",
    "fofa_icon_hash",
    "ipv4_b_segment",
    "is_legal_ipv4_or_cidr",
    "is_legal_port",
    "lint_query",
    "nonempty",
    "term",
]
