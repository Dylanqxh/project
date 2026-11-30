"""Core mapping tests. Depend only on foundation plus the core catalog."""

from fofa_nl2query.core.geo import MAINLAND_EXCLUSIONS, mainland_china
from fofa_nl2query.core.mappings import CORE_IDS, core_answers
from fofa_nl2query.foundation.checks import UNCONVERTIBLE, lint_query


def test_core_catalog_is_unique_and_executable():
    answers = core_answers()
    assert len(answers) == len(CORE_IDS) == 73
    assert len(set(CORE_IDS)) == 73
    for qid, query in answers.items():
        assert query != UNCONVERTIBLE
        assert lint_query(query) == [], qid


def test_china_and_mainland_are_different():
    answers = core_answers()
    mainland = mainland_china()
    assert mainland == 'country="CN" && region!="HK" && region!="TW" && region!="MO"'
    assert set(MAINLAND_EXCLUSIONS) == {"HK", "TW", "MO"}
    for qid in ("M046-S013", "M055-S003", "M067-S008", "M071-S006"):
        assert 'region!="HK"' in answers[qid]
        assert 'region!="TW"' in answers[qid]
        assert 'region!="MO"' in answers[qid]
    assert 'region!="HK"' not in answers["M014-S002"]
    assert answers["M014-S002"] == 'country="CN" && protocol="dns"'
    assert 'region!="HK"' not in answers["M075-S006"]


def test_service_text_is_not_rewritten_as_status_code():
    query = core_answers()["M032-S010"]
    assert query == 'country="NL" && city="Amsterdam" && port="554" && banner="200 OK"'
    assert "status_code" not in query


def test_representative_exact_queries():
    answers = core_answers()
    assert answers["M001-S009"] == 'ip="20.247.40.92"'
    assert answers["M003-S002"] == 'domain=="zendesk.com"'
    assert answers["M004-S003"] == 'host=="www.amazon.com"'
    assert answers["M006-S002"] == 'country="GB"'
    assert answers["M008-S009"] == 'country="DE" && region="Bayern" && city="Munich"'
    assert answers["M018-S006"] == 'protocol="snmp"'
    assert "port=" not in answers["M018-S006"]
    assert answers["M020-S005"] == 'protocol="ftp" && base_protocol="tcp"'
    assert answers["M021-S010"] == 'protocol="ssh" && banner="OpenSSH_10.4"'
    assert answers["M047-S011"] == "cert.is_equal=false"
    assert answers["M048-S001"] == 'country="CA" && cert.is_match=false'
    assert answers["M051-S001"] == 'country="US" && org="OVH SAS" && port="2087" && title=="WHM 登录"'
    assert answers["M070-S003"].endswith('title=="HFS /" && cloud_name!="Amazon"')
    assert "status_code" not in answers["M013-S003"]
