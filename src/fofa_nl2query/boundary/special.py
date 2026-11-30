"""Conversions that are not a straight field copy."""

from __future__ import annotations

from fofa_nl2query.boundary.facts import (
    APACHE_HTTP_SERVER_APP,
    CVE_2021_41773_VERSION,
    JENKINS_DIAGNOSTIC_FIELDS,
    MPS_TITLE,
    OCTODEX_ICON_HASH,
    POLIEC_ROOT,
    ZEROSSL_ISSUER_CN,
    ZEROSSL_SERIAL_DECIMAL,
)
from fofa_nl2query.foundation.checks import UNCONVERTIBLE, is_legal_ipv4_or_cidr, is_legal_port
from fofa_nl2query.foundation.syntax import (
    all_of,
    any_of,
    at_least_nonempty,
    empty_exact,
    flag,
    nonempty,
    term,
)

SYMFONY_FRAGMENT = '"exception": "Symfony\\Component\\ErrorHandler\\Error\\FatalError"'

M082_DOMAINS = (
    "kuaihuoyun.com",
    "wlhyos.cn",
    "wlhyos.com",
    "56ctms.com",
    "xiaokuaikeji.com",
    "zhihuiwuliu.org.cn",
)


def _refuse_illegal_port(port: str) -> str:
    if is_legal_port(port):
        raise ValueError(f"{port} is a legal port")
    return UNCONVERTIBLE


def _refuse_illegal_address(address: str) -> str:
    if is_legal_ipv4_or_cidr(address):
        raise ValueError(f"{address} is a legal address")
    return UNCONVERTIBLE


def _domain_or_cert(domain: str) -> str:
    return any_of(term("domain", domain, "=="), term("cert.domain", domain))


def boundary_answers() -> dict[str, str]:
    jenkins = any_of(
        *(
            any_of(term("body", name), term("banner", name))
            for name in JENKINS_DIAGNOSTIC_FIELDS
        )
    )
    version_terms = any_of(
        term("product.version", CVE_2021_41773_VERSION),
        term("server", f"Apache/{CVE_2021_41773_VERSION}"),
        term("banner", f"Apache/{CVE_2021_41773_VERSION}"),
        term("header", f"Apache/{CVE_2021_41773_VERSION}"),
    )
    return {
        "M015-S001": term("protocol", "socks5"),
        "M023-S002": all_of(term("domain", "163.com", "=="), term("host", "?.?.163.com", "*=")),
        "M076-S004": all_of(
            empty_exact("title"),
            term("status_code", "200"),
            nonempty("fid"),
            nonempty("icon_hash"),
            term("host", "admin"),
            any_of(term("domain", "*.cn", "*="), term("domain", "????.com", "*=")),
        ),
        "M077-S009": term("body", 'class="container"'),
        "M078-S009": term("body", SYMFONY_FRAGMENT),
        "M079-S006": term("ip", "40.88.0.0/16"),
        "M080-S006": all_of(
            any_of(*(term("ip", f"47.96.0.{host}") for host in range(1, 6))),
            any_of(term("port", "80"), term("port", "443")),
        ),
        "M081-S011": all_of(
            term("app", "Grafana"),
            at_least_nonempty(["header_hash", "body_hash", "icon_hash", "fid"], 2),
        ),
        "M082-S001": all_of(
            any_of(*(_domain_or_cert(domain) for domain in M082_DOMAINS)),
            flag("cert.is_match", True),
            flag("cert.is_valid", True),
            term("cert.not_after.after", "2024-01-01 00:00:00"),
            term("cert.not_after.before", "2026-08-30 18:17:49"),
        ),
        "M083-S008": all_of(term("header", "Server: nginx"), term("title", "Welcome")),
        "M084-S004": all_of(term("title", "Grafana"), term("body", "JavaScript")),
        "M085-S001": all_of(
            term("body", "login"),
            any_of(term("host", "bet"), term("host", "casino"), term("host", "kasino")),
        ),
        "M086-S006": all_of(
            term("domain", "google"),
            term("domain", "google.com", "!="),
            empty_exact("title"),
        ),
        "M087-S009": any_of(term("header", "Server: Tengine"), term("header", "X-Cache: MISS")),
        "M088-S004": all_of(
            any_of(term("country", "HK"), term("region", "HK")),
            term("server", "Apache", "=="),
            term("asn", "4134", "!="),
        ),
        "M089-S010": all_of(
            term("app", "HFS"),
            any_of(
                term("port", "80"),
                all_of(term("port", "8080"), term("status_code", "200")),
            ),
        ),
        "M090-S008": all_of(
            term("header", 'Etag: "6aa522a3-493"'),
            term("header", "Content-Length: 1171"),
            term("header", "Accept-Ranges"),
            term("header", "Cache-Control"),
            term("header", "Content-Type"),
            term("header", "Date"),
            term("header", "Last-Modified"),
            term("header", "Server"),
            term("header", "Vary"),
        ),
        "M091-S009": _refuse_illegal_port("1000000"),
        "M092-S007": _refuse_illegal_address("1.2.3.4.5"),
        "M093-S004": all_of(term("country", "US"), term("country", "US", "!=")),
        "M094-S004": UNCONVERTIBLE,
        "M095-S010": UNCONVERTIBLE,
        "M096-S001": jenkins,
        "M097-S001": all_of(
            term("icon_hash", str(OCTODEX_ICON_HASH)),
            term("host", "octodex.github.com", "!="),
        ),
        "M098-S001": all_of(term("domain", POLIEC_ROOT, "=="), term("title", MPS_TITLE)),
        "M099-S001": all_of(term("app", APACHE_HTTP_SERVER_APP), version_terms),
        "M100-S001": all_of(
            term("cert.issuer.cn", ZEROSSL_ISSUER_CN, "=="),
            term("cert.sn", ZEROSSL_SERIAL_DECIMAL, "=="),
        ),
    }


BOUNDARY_IDS = tuple(boundary_answers())
