"""Facts taken from current official or primary sources. See docs/DECISIONS.md."""

from __future__ import annotations

from fofa_nl2query.foundation.iconhash import fofa_icon_hash
from fofa_nl2query.foundation.syntax import cert_serial_decimal

# Jenkins documentation, "TCP Agent Listener Port":
# https://www.jenkins.io/doc/book/security/services/
# Diagnostic fields that start with the product name or with Remoting.
# Client and Server are present in the sample and are intentionally omitted.
JENKINS_DIAGNOSTIC_FIELDS = (
    "Jenkins-Agent-Protocols",
    "Jenkins-Version",
    "Jenkins-Session",
    "Remoting-Minimum-Version",
)

# Favicon linked from https://octodex.github.com/ as /favicon.ico,
# hashed with FOFA's signed MurmurHash3 of standard Base64.
OCTODEX_ICON_HASH = -1493334710

# CVE-2021-41773, Apache Software Foundation / CVE.org:
# affected product is Apache HTTP Server 2.4.49 only.
# FOFA app rule used by FOFA-sourced advisories: app="APACHE-Web-Server".
APACHE_HTTP_SERVER_APP = "APACHE-Web-Server"
CVE_2021_41773_VERSION = "2.4.49"

# Browser-style serial 63:BD:... is stored by FOFA cert.sn as a decimal integer
# (gofofa stats output). Issuer CN is matched exactly.
ZEROSSL_ISSUER_CN = "ZeroSSL ECC DV SSL CA 2"
ZEROSSL_SERIAL_HEX = "63:BD:83:71:62:14:83:6E:F8:00:75:35:61:61:EB:06"
ZEROSSL_SERIAL_DECIMAL = cert_serial_decimal(ZEROSSL_SERIAL_HEX)

# msp.gov.cn.poliec.com impersonates the Ministry of Public Security:
# poliec.com is a transposition of police, and the cloned page title is
# 中华人民共和国公安部. Same-certificate sister host: www.gov.hk.poliec.com.
# Source: public write-up of that host (独眼情报 / CN-SEC, 2026-08-20).
POLIEC_ROOT = "poliec.com"
MPS_TITLE = "中华人民共和国公安部"


def octodex_icon_hash_from_bytes(icon_bytes: bytes) -> int:
    return fofa_icon_hash(icon_bytes)
