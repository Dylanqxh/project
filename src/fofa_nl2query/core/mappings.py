"""Direct conversions for questions that map onto FOFA fields."""

from __future__ import annotations

from fofa_nl2query.core.geo import mainland_china
from fofa_nl2query.foundation.syntax import all_of, any_of, flag, nonempty, term


def _web_words(field: str, words: list[str]) -> str:
    return any_of(*(term(field, word) for word in words))


def core_answers() -> dict[str, str]:
    cn = mainland_china()
    answers = {
        "M001-S009": term("ip", "20.247.40.92"),
        "M002-S004": term("ip", "124.255.254.0/24"),
        "M003-S002": term("domain", "zendesk.com", "=="),
        "M004-S003": term("host", "www.amazon.com", "=="),
        "M005-S004": all_of(term("host", "vpn"), term("type", "subdomain")),
        "M006-S002": term("country", "GB"),
        "M007-S007": all_of(term("country", "KR"), term("region", "Gangwon")),
        "M008-S009": all_of(term("country", "DE"), term("region", "Bayern"), term("city", "Munich")),
        "M009-S008": term("asn", "4134"),
        "M010-S009": all_of(term("country", "NL"), term("cloud_name", "Amazon")),
        "M011-S005": all_of(
            any_of(term("region", "Hebei"), term("region", "河北")),
            term("cloud_name", "HuaWeiCloud"),
        ),
        "M012-S009": term("port", "3000"),
        "M013-S003": all_of(
            any_of(term("title", "Jenkins"), term("body", "jenkins")),
            term("country", "CN", "!="),
            term("after", "2026-08-01"),
        ),
        "M014-S002": all_of(term("country", "CN"), term("protocol", "dns")),
        "M016-S006": all_of(term("protocol", "ssh"), term("port", "22022")),
        "M017-S001": term("base_protocol", "tcp"),
        "M018-S006": term("protocol", "snmp"),
        "M019-S010": all_of(term("protocol", "memcached"), term("country", "US")),
        "M020-S005": all_of(term("protocol", "ftp"), term("base_protocol", "tcp")),
        "M021-S010": all_of(term("protocol", "ssh"), term("banner", "OpenSSH_10.4")),
        "M022-S007": all_of(term("country", "JP"), term("app", "HIKVISION-视频监控")),
        "M024-S005": term("product.version", "10.0.0"),
        "M025-S010": term("category", "中间件"),
        "M026-S002": term("body", "NoSuchUpload"),
        "M027-S008": term("header", "Content-Security-Policy-Report-Only"),
        "M028-S011": all_of(term("status_code", "308"), term("type", "subdomain")),
        "M029-S010": term("banner", "SSH-2.0-OpenSSH_6.1"),
        "M030-S003": term("header", "Set-Cookie:PHPSESSID"),
        "M031-S009": term("body", "jquery.min.js"),
        "M032-S010": all_of(
            term("country", "NL"),
            term("city", "Amsterdam"),
            term("port", "554"),
            term("banner", "200 OK"),
        ),
        "M033-S003": all_of(term("cert.issuer.org", "GlobalSign"), flag("cert.is_expired", False)),
        "M034-S007": all_of(
            term("cert.subject.cn", "apple.com", "=="),
            term("domain", "apple.com", "!="),
            flag("is_domain", True),
        ),
        "M035-S010": term("cert", "TrustAsia"),
        "M036-S007": term("cert.subject.org", "Alibaba"),
        "M037-S008": all_of(
            term("domain", "sohu.com"),
            nonempty("banner"),
            term("banner", "apache", "!="),
        ),
        "M038-S009": term("cert.domain", "adobe.com"),
        "M039-S001": any_of(
            term("cert.subject.cn", "qq.com", "=="),
            term("cert.subject.cn", "*.qq.com", "*="),
        ),
        "M040-S011": all_of(term("cert", "godaddy"), term("domain", "godaddy.com", "!=")),
        "M041-S001": all_of(
            term("cert", "google.com"),
            flag("is_honeypot", False),
            flag("is_fraud", False),
        ),
        "M042-S003": any_of(
            term("cert.subject.cn", "example.com"),
            term("cert.subject", "example.com"),
            term("cert", "example.com"),
        ),
        "M043-S004": all_of(term("tls.version", "TLS 1.0"), flag("cert.is_expired", False)),
        "M044-S007": all_of(
            term("jarm", "21d21d00021d21d00021d21d21d21dce319294781f0e12867fd06896a000ea"),
            term("status_code", "307"),
            term("header", "Content-Length: 0"),
        ),
        "M045-S001": term("os", "linux"),
        "M046-S013": all_of(cn, flag("is_domain", False), term("type", "subdomain")),
        "M047-S011": flag("cert.is_equal", False),
        "M048-S001": all_of(term("country", "CA"), flag("cert.is_match", False)),
        "M049-S010": all_of(
            term("country", "TR"),
            term("tls.ja3s", "f4febc55ea12b31ae17cfb7e614afda8"),
        ),
        "M050-S004": term("org", "Inc"),
        "M051-S001": all_of(
            term("country", "US"),
            term("org", "OVH SAS"),
            term("port", "2087"),
            term("title", "WHM 登录", "=="),
        ),
        "M052-S002": all_of(
            term("app", "WordPress"),
            any_of(term("host", "*.io", "*="), term("domain", "*.io", "*=")),
        ),
        "M053-S009": all_of(
            any_of(term("city", "Xiamen"), term("city", "厦门")),
            term("port", "80"),
            term("status_code", "200"),
        ),
        "M054-S009": all_of(
            term("country", "GB"),
            term("org", "DigitalOcean"),
            any_of(term("body", "/api/show"), term("header", "/api/show")),
        ),
        "M055-S003": all_of(cn, term("header", "Set-Cookie"), term("body", "/admin")),
        "M056-S008": all_of(
            term("domain", "baidu.com"),
            any_of(
                term("body", "Login"),
                term("body", "admin"),
                term("body", "Dashboard"),
                term("body", "管理"),
                term("header", "Set-Cookie"),
            ),
        ),
        "M057-S012": all_of(
            term("ip", "13.0.0.0/8"),
            term("type", "subdomain"),
            term("status_code", "200"),
            _web_words("body", ["Welcome", "Sign in", "Dashboard"]),
        ),
        "M058-S012": all_of(
            term("country", "DE"),
            any_of(
                term("host", "amazonaws.com"),
                term("domain", "amazonaws.com"),
                term("cname_domain", "amazonaws.com"),
                term("cert", "amazonaws.com"),
                term("cert.domain", "amazonaws.com"),
            ),
        ),
        "M059-S006": all_of(
            term("port", "143"),
            term("cert.sn", "1"),
            any_of(
                term("cert", "TAK"),
                term("cert", "ATAK"),
                term("cert", "WinTAK"),
                term("cert", "Squad"),
                term("cert", "CoT"),
            ),
        ),
        "M060-S010": all_of(
            term("ip", "113.247.228.0/24"),
            any_of(
                term("port", "80"),
                term("port", "443"),
                term("port", "8080"),
                term("port", "8443"),
            ),
        ),
        "M061-S005": all_of(
            any_of(term("title", "Sign in"), term("title", "Login")),
            term("port", "80"),
            flag("is_ipv6", False),
        ),
        "M062-S010": all_of(
            term("country", "NZ"),
            any_of(term("port", "80"), term("port", "443")),
            flag("is_cloud", True),
        ),
        "M063-S001": any_of(
            all_of(term("banner", "IIS"), term("banner", "1.")),
            term("header", "IIS"),
        ),
        "M064-S004": all_of(
            term("country", "JP"),
            flag("is_domain", True),
            term("type", "subdomain"),
            term("port", "443"),
            term("status_code", "200"),
            flag("cert.is_valid", True),
            any_of(
                term("title", "大学"),
                term("title", "学部"),
                term("title", "研究"),
                term("body", "入学案内"),
                term("body", "学生"),
            ),
        ),
        "M065-S004": all_of(
            term("domain", "baidu.com", "=="),
            any_of(
                term("title", "系统"),
                term("title", "平台"),
                term("title", "登录"),
                term("title", "管理"),
                term("title", "API"),
                term("host", "api"),
                term("host", "admin"),
                term("host", "dev"),
                term("host", "test"),
                term("host", "uat"),
                term("host", "pre"),
            ),
        ),
        "M066-S006": all_of(
            term("category", "邮件系统"),
            term("title", "Mail"),
            term("country", "US", "!="),
        ),
        "M067-S008": all_of(cn, term("port", "8888")),
        "M068-S005": all_of(term("body", "Jenkins"), term("title", "Jenkins", "!=")),
        "M069-S001": all_of(
            any_of(term("country", "TW"), term("region", "TW")),
            term("asn", "20940"),
            term("port", "443"),
            term("tls.version", "TLS 1.3"),
            term("cert.issuer.org", "Let's Encrypt", "!="),
            term("cert.issuer.org", "ZeroSSL", "!="),
        ),
        "M070-S003": all_of(
            term("app", "HFS"),
            term("country", "JP", "!="),
            term("status_code", "200"),
            term("title", "HFS /", "=="),
            term("cloud_name", "Amazon", "!="),
        ),
        "M071-S006": all_of(cn, term("app", "Grafana")),
        "M072-S008": all_of(
            term("host", "*.edu.ar", "*="),
            any_of(term("port", "80"), term("port", "443")),
            term("server", "nginx", "!="),
            term("app", "Nginx", "!="),
            term("product", "NGINX", "!="),
            term("server", "WAF", "!="),
            term("app", "WAF", "!="),
            term("product", "WAF", "!="),
        ),
        "M073-S003": all_of(term("ip", "1.1.1.1"), flag("is_domain", True)),
        "M074-S008": all_of(
            term("cert.domain", "aliyun.com"),
            flag("cert.is_valid", True),
            flag("is_domain", False),
        ),
        "M075-S006": all_of(
            term("country", "CN"),
            flag("is_domain", True),
            term("header", "x-qiniu-zone"),
            term("domain", "qiniudn.com", "!="),
        ),
    }
    return answers


CORE_IDS = tuple(core_answers())
