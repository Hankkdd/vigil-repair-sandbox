import re


def parse_amount(text):
    """Return the amount in whole dollars."""
    cleaned = text.strip().removeprefix("NT$")
    if re.fullmatch(r"[+-]?\d{1,3}(,\d{3})+", cleaned.strip()):
        cleaned = cleaned.replace(",", "")
    return int(cleaned)
