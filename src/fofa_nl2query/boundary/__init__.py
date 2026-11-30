"""Boundary: convertibility, patterns, translation, correction, and external facts.

Acceptance criteria
- Illegal port M091 and illegal address M092 use the fixed sentence.
- Subjective M094 and missing runtime data M095 use the fixed sentence.
- M015 is a SOCKS v5 protocol query. M093 is a legal empty-result query.
- Corrections drop curly quotes and illegal separators, and keep the stated intent.
- External items use looked-up Jenkins field names, the octodex icon hash,
  the poliec.com impersonation features, Apache HTTP Server 2.4.49, and the
  decimal certificate serial.

Test requirements
- tests/test_03_boundary.py checks those decisions, literal escaping, the
  at-least-two fingerprint query, and that every boundary query lints.
"""

from fofa_nl2query.boundary.special import BOUNDARY_IDS, boundary_answers

__all__ = ["BOUNDARY_IDS", "boundary_answers"]
