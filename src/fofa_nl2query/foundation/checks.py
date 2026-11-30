"""Legality checks for ports, addresses, and finished queries."""

from __future__ import annotations

UNCONVERTIBLE = "该需求不能直接转换为FOFA搜索语句"


def is_legal_port(text: str) -> bool:
    if not text.isdigit():
        return False
    if len(text) > 1 and text.startswith("0"):
        return False
    return 0 <= int(text) <= 65535


def is_legal_ipv4_or_cidr(text: str) -> bool:
    if text.count("/") > 1:
        return False
    if "/" in text:
        address, prefix = text.split("/", 1)
        if not prefix.isdigit() or (len(prefix) > 1 and prefix.startswith("0")):
            return False
        if not 0 <= int(prefix) <= 32:
            return False
    else:
        address = text
    parts = address.split(".")
    if len(parts) != 4:
        return False
    for part in parts:
        if not part.isdigit() or (len(part) > 1 and part.startswith("0")):
            return False
        if not 0 <= int(part) <= 255:
            return False
    return True


def ipv4_b_segment(ip: str) -> str:
    """Return the /16 that contains ``ip``."""
    if not is_legal_ipv4_or_cidr(ip) or "/" in ip:
        raise ValueError(f"not a single IPv4 address: {ip}")
    first, second, _third, _fourth = ip.split(".")
    return f"{first}.{second}.0.0/16"


def lint_query(query: str) -> list[str]:
    """Return structural problems. An empty list means the text can be submitted."""
    problems: list[str] = []
    if query == UNCONVERTIBLE:
        return problems
    if not query or query != query.strip():
        problems.append("blank or padded query")
    if "\n" in query or "\r" in query:
        problems.append("query contains a newline")
    for marker in ("```", "该需求不能直接转换为FOFA搜索语句"):
        if marker in query:
            problems.append(f"query contains {marker}")
    for char in "“”‘’｜":
        if char in query:
            problems.append(f"illegal character {char}")
    if not _quotes_and_parens_balanced(query):
        problems.append("unbalanced quotes or parentheses")
    return problems


def _quotes_and_parens_balanced(query: str) -> bool:
    depth = 0
    in_string = False
    escaped = False
    for char in query:
        if in_string:
            if escaped:
                escaped = False
                continue
            if char == "\\":
                escaped = True
                continue
            if char == '"':
                in_string = False
            continue
        if char == '"':
            in_string = True
        elif char == "(":
            depth += 1
        elif char == ")":
            depth -= 1
            if depth < 0:
                return False
    return depth == 0 and not in_string and not escaped
