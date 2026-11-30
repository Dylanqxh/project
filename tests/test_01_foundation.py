"""Foundation tests. These do not depend on question catalogs."""

from pathlib import Path

from fofa_nl2query.foundation.checks import (
    UNCONVERTIBLE,
    ipv4_b_segment,
    is_legal_ipv4_or_cidr,
    is_legal_port,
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
    quote,
    term,
)

FIXTURE = Path(__file__).resolve().parents[1] / "exam" / "fixtures" / "octodex-favicon.ico"
M100_SERIAL = "63:BD:83:71:62:14:83:6E:F8:00:75:35:61:61:EB:06"


def test_quote_preserves_quotes_and_backslashes():
    fragment = '"exception": "Symfony\\Component\\ErrorHandler\\Error\\FatalError"'
    rendered = quote(fragment)
    assert rendered == (
        '"\\"exception\\": \\"Symfony\\\\Component\\\\ErrorHandler\\\\Error\\\\FatalError\\""'
    )


def test_operators_and_boolean_flags():
    assert term("ip", "20.247.40.92") == 'ip="20.247.40.92"'
    assert term("title", "WHM 登录", "==") == 'title=="WHM 登录"'
    assert term("country", "CN", "!=") == 'country!="CN"'
    assert term("host", "?.?.163.com", "*=") == 'host*="?.?.163.com"'
    assert flag("is_domain", True) == "is_domain=true"
    assert flag("is_ipv6", False) == "is_ipv6=false"
    assert nonempty("fid") == 'fid!=""'
    assert empty_exact("title") == 'title==""'


def test_and_or_precedence():
    query = all_of(
        any_of(term("title", "Jenkins"), term("body", "jenkins")),
        term("country", "CN", "!="),
    )
    assert query == '(title="Jenkins" || body="jenkins") && country!="CN"'
    assert any_of(term("port", "80")) == 'port="80"'
    mixed = any_of(
        term("port", "80"),
        all_of(term("port", "8080"), term("status_code", "200")),
    )
    assert mixed == '(port="80" || (port="8080" && status_code="200"))'


def test_at_least_two_covers_every_pair_and_not_a_single_field():
    query = at_least_nonempty(["header_hash", "body_hash", "icon_hash", "fid"], 2)
    assert query.count("||") == 5
    assert '(header_hash!="" && body_hash!="")' in query
    assert 'icon_hash!="" && fid!=""' in query
    assert query.startswith("(") and query.endswith(")")


def test_port_and_address_legality():
    assert is_legal_port("3000")
    assert is_legal_port("0")
    assert is_legal_port("65535")
    assert not is_legal_port("1000000")
    assert not is_legal_port("65536")
    assert not is_legal_port("-1")
    assert not is_legal_port("080")
    assert is_legal_ipv4_or_cidr("20.247.40.92")
    assert is_legal_ipv4_or_cidr("124.255.254.0/24")
    assert is_legal_ipv4_or_cidr("40.88.0.0/16")
    assert not is_legal_ipv4_or_cidr("1.2.3.4.5")
    assert not is_legal_ipv4_or_cidr("1.2.3.256")
    assert not is_legal_ipv4_or_cidr("1.2.3.4/33")
    assert ipv4_b_segment("40.88.14.254") == "40.88.0.0/16"


def test_certificate_serial_becomes_decimal():
    assert cert_serial_decimal(M100_SERIAL) == "132577581667764526475870473477991557894"


def test_octodex_icon_hash_matches_fofa_algorithm():
    icon = FIXTURE.read_bytes()
    assert len(icon) == 6518
    assert fofa_icon_hash(icon) == -1493334710


def test_lint_accepts_executable_query_and_fixed_sentence_only():
    assert lint_query(UNCONVERTIBLE) == []
    assert lint_query('ip="1.1.1.1" && port="80"') == []
    assert lint_query('body="class=\\"container\\""') == []
    problems = lint_query('region=”HK” && server==”Apache”')
    assert problems
    assert lint_query("ip=\"1.1.1.1\"\nport=\"80\"")
    assert any("newline" in item for item in lint_query('ip="1.1.1.1"\n'))
