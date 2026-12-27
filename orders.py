def parse_amount(text):
    """Return the amount in whole dollars."""
    cleaned = text.strip().removeprefix("NT$")
    return int(cleaned)
