from unicodedata import iter_graphemes


def reverse(text):
    graphemes = [str(grapheme) for grapheme in iter_graphemes(text)]
    return "".join(reversed(graphemes))