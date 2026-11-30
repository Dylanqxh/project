"""Boundary tests: convertibility, corrections, literals, and external facts."""

from pathlib import Path

from fofa_nl2query.boundary.facts import (
    JENKINS_DIAGNOSTIC_FIELDS,
    OCTODEX_ICON_HASH,
    ZEROSSL_SERIAL_DECIMAL,
    octodex_icon_hash_from_bytes,
)
from fofa_nl2query.boundary.special import BOUNDARY_IDS, SYMFONY_FRAGMENT, boundary_answers
from fofa_nl2query.foundation.checks import UNCONVERTIBLE, lint_query
from fofa_nl2query.foundation.syntax import quote

FIXTURE = Path(__file__).resolve().parents[1] / "exam" / "fixtures" / "octodex-favicon.ico"


def _unescape(quoted: str) -> str:
    assert quoted.startswith('"') and quoted.endswith('"')
    raw = quoted[1:-1]
    chars: list[str] = []
    index = 0
    while index < len(raw):
        if raw[index] == "\\" and index + 1 < len(raw):
            chars.append(raw[index + 1])
            index += 2
        else:
            chars.append(raw[index])
            index += 1
    return "".join(chars)


def test_boundary_catalog_lints():
    answers = boundary_answers()
    assert len(answers) == len(BOUNDARY_IDS) == 27
    for qid, query in answers.items():
        assert lint_query(query) == [], (qid, query)


def test_confirmed_convertibility_decisions():
    answers = boundary_answers()
    assert answers["M015-S001"] == 'protocol="socks5"'
    assert answers["M093-S004"] == 'country="US" && country!="US"'
    for qid in ("M091-S009", "M092-S007", "M094-S004", "M095-S010"):
        assert answers[qid] == UNCONVERTIBLE


def test_patterns_translations_and_corrections():
    answers = boundary_answers()
    assert answers["M023-S002"] == 'domain=="163.com" && host*="?.?.163.com"'
    assert answers["M079-S006"] == 'ip="40.88.0.0/16"'
    assert 'ip="47.96.0.1"' in answers["M080-S006"]
    assert 'ip="47.96.0.5"' in answers["M080-S006"]
    assert 'ip="47.96.0.0"' not in answers["M080-S006"]
    assert answers["M076-S004"].count('!=""') == 2
    assert 'title==""' in answers["M076-S004"]
    assert 'domain*="????.com"' in answers["M076-S004"]
    assert _unescape(answers["M077-S009"].removeprefix("body=")) == 'class="container"'
    assert _unescape(answers["M078-S009"].removeprefix("body=")) == SYMFONY_FRAGMENT
    assert quote(SYMFONY_FRAGMENT) in answers["M078-S009"]
    assert answers["M083-S008"] == 'header="Server: nginx" && title="Welcome"'
    assert answers["M084-S004"] == 'title="Grafana" && body="JavaScript"'
    assert "intitle" not in answers["M084-S004"]
    assert answers["M088-S004"] == '(country="HK" || region="HK") && server=="Apache" && asn!="4134"'
    assert "”" not in answers["M088-S004"]
    assert answers["M089-S010"] == 'app="HFS" && (port="80" || (port="8080" && status_code="200"))'
    assert "｜" not in answers["M089-S010"]
    assert "status_code" not in answers["M090-S008"]
    assert 'header="Content-Length: 1171"' in answers["M090-S008"]
    assert _unescape(answers["M090-S008"].split(" && ")[0].removeprefix("header=")) == 'Etag: "6aa522a3-493"'
    pairs = answers["M081-S011"]
    assert pairs.startswith('app="Grafana" && ')
    assert pairs.count("||") == 5
    assert 'header_hash!="" && icon_hash!=""' not in pairs.split("app=", 1)[0]


def test_external_facts_are_used_without_invented_cve_text():
    answers = boundary_answers()
    jenkins = answers["M096-S001"]
    for name in JENKINS_DIAGNOSTIC_FIELDS:
        assert f'body="{name}"' in jenkins
        assert f'banner="{name}"' in jenkins
    assert "Client" not in jenkins
    assert "Server" not in jenkins
    assert "2.289" not in jenkins
    assert "b4783dfa" not in jenkins
    assert "port=" not in jenkins
    assert octodex_icon_hash_from_bytes(FIXTURE.read_bytes()) == OCTODEX_ICON_HASH
    assert answers["M097-S001"] == 'icon_hash="-1493334710" && host!="octodex.github.com"'
    assert answers["M098-S001"] == 'domain=="poliec.com" && title="中华人民共和国公安部"'
    assert "CVE-2021-41773" not in answers["M099-S001"]
    assert 'app="APACHE-Web-Server"' in answers["M099-S001"]
    assert 'product.version="2.4.49"' in answers["M099-S001"]
    assert 'server="Apache/2.4.49"' in answers["M099-S001"]
    assert ZEROSSL_SERIAL_DECIMAL == "132577581667764526475870473477991557894"
    assert answers["M100-S001"] == (
        'cert.issuer.cn=="ZeroSSL ECC DV SSL CA 2" && '
        'cert.sn=="132577581667764526475870473477991557894"'
    )
    assert "63:BD" not in answers["M100-S001"]
