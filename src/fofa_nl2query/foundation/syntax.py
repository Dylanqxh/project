"""Render legal FOFA query fragments."""

from __future__ import annotations

from itertools import combinations


def quote(value: str) -> str:
    """Return a FOFA double-quoted literal, escaping ``\\`` and ``"``."""
    escaped = value.replace("\\", "\\\\").replace('"', '\\"')
    return f'"{escaped}"'


def term(field: str, value: str, op: str = "=") -> str:
    """Build ``field op "value"``. ``op`` is ``=``, ``==``, ``!=``, or ``*=``."""
    if op not in {"=", "==", "!=", "*="}:
        raise ValueError(f"unsupported operator: {op}")
    if not field:
        raise ValueError("field is required")
    return f"{field}{op}{quote(value)}"


def flag(field: str, value: bool) -> str:
    """Build a boolean FOFA flag such as ``is_domain=true``."""
    return f"{field}={'true' if value else 'false'}"


def nonempty(field: str) -> str:
    """Field exists and is not empty. FOFA: ``field!=""``."""
    return f'{field}!=""'


def empty_exact(field: str) -> str:
    """Field exists and is empty. FOFA: ``field==""``."""
    return f'{field}==""'


def _outer_parens_cover(part: str) -> bool:
    if not (part.startswith("(") and part.endswith(")")):
        return False
    depth = 0
    in_string = False
    escaped = False
    for index, char in enumerate(part):
        if in_string:
            if escaped:
                escaped = False
            elif char == "\\":
                escaped = True
            elif char == '"':
                in_string = False
            continue
        if char == '"':
            in_string = True
        elif char == "(":
            depth += 1
        elif char == ")":
            depth -= 1
            if depth == 0 and index != len(part) - 1:
                return False
            if depth < 0:
                return False
    return depth == 0 and not in_string


def _grouped(part: str) -> str:
    """Parenthesize a clause that contains a boolean operator."""
    if (" && " in part or " || " in part) and not _outer_parens_cover(part):
        return f"({part})"
    return part


def all_of(*parts: str) -> str:
    items = [_grouped(part) for part in parts if part]
    if not items:
        raise ValueError("all_of requires at least one clause")
    return " && ".join(items)


def any_of(*parts: str) -> str:
    items = [_grouped(part) for part in parts if part]
    if not items:
        raise ValueError("any_of requires at least one clause")
    if len(items) == 1:
        return items[0]
    return "(" + " || ".join(items) + ")"


def at_least_nonempty(fields: list[str], n: int) -> str:
    """True when at least ``n`` of ``fields`` are non-empty.

    Pairwise (and larger) conjunctions are covered by the combinations of
    size ``n``: any selection of more than ``n`` fields still contains one
    of those combinations.
    """
    if n < 1 or n > len(fields):
        raise ValueError("n must be between 1 and the number of fields")
    clauses = [all_of(*(nonempty(field) for field in combo)) for combo in combinations(fields, n)]
    return any_of(*clauses)


def cert_serial_decimal(colon_hex: str) -> str:
    """Convert a colon-separated certificate serial into FOFA's decimal ``cert.sn``."""
    hex_digits = "".join(colon_hex.split(":")).strip().replace(" ", "")
    if hex_digits.lower().startswith("0x"):
        hex_digits = hex_digits[2:]
    if not hex_digits or any(ch not in "0123456789abcdefABCDEF" for ch in hex_digits):
        raise ValueError(f"not a hex serial: {colon_hex}")
    return str(int(hex_digits, 16))
