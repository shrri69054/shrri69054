COLORS = ["black", "brown", "red", "orange", "yellow",
          "green", "blue", "violet", "grey", "white"]

TOLERANCES = {"grey": "0.05", "violet": "0.1", "blue": "0.25", "green": "0.5",
              "brown": "1", "red": "2", "gold": "5", "silver": "10"}


def label_decoder(colors):
    if len(colors) == 1:
        return "0 ohms"

    *digits, multiplier, tolerance = colors

    value = 0
    for color in digits:
        value = value * 10 + COLORS.index(color)
    value *= 10 ** COLORS.index(multiplier)

    for size, unit in ((10**9, "gigaohms"), (10**6, "megaohms"), (10**3, "kiloohms"), (1, "ohms")):
        if value >= size or size == 1:
            return f"{value / size:g} {unit} ±{TOLERANCES[tolerance]}%"