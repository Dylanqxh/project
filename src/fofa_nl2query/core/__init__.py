"""Core: direct field mapping and boolean composition.

Acceptance criteria
- Each core question becomes one executable query.
- Country, region, product, certificate, and protocol words use FOFA fields
  from the current official grammar.
- 中国大陆 queries exclude HK/TW/MO. Queries that only say 中国 do not.
- 200 OK text stays in banner/body and is not rewritten as status_code
  when the question says the text is returned by the service.
- No core answer is the fixed inability sentence.

Test requirements
- tests/test_02_core.py checks every core id, mainland exclusions, the
  200 OK text case, and representative exact queries.
"""

from fofa_nl2query.core.mappings import CORE_IDS, core_answers

__all__ = ["CORE_IDS", "core_answers"]
