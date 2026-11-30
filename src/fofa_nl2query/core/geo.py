"""Geographic fragments confirmed against FOFA's own filter examples."""

from fofa_nl2query.foundation.syntax import all_of, term

# FOFA's own tutorial excludes 港澳台 inside country="CN" with these region codes:
# region!="HK" && region!="TW" && region!="MO"
MAINLAND_EXCLUSIONS = ("HK", "TW", "MO")


def mainland_china() -> str:
    return all_of(
        term("country", "CN"),
        *(term("region", code, "!=") for code in MAINLAND_EXCLUSIONS),
    )
