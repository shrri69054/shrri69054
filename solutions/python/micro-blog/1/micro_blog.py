from itertools import islice
from unicodedata import bidirectional, iter_graphemes


def is_rtl(text):
    for char in text:
        direction = bidirectional(char)
        if direction in ("R", "AL"):
            return True
        if direction == "L":
            return False
    return False


def truncate(phrase):
    first_five = islice(iter_graphemes(phrase), 5)
    result = "".join(str(grapheme) for grapheme in first_five)
    return result.lstrip() if is_rtl(phrase) else result.rstrip()