from math import cos, radians, sin


def find_sequence(start, prisms):
    x, y, angle = start["x"], start["y"], start["angle"]
    sequence = []

    while True:
        dx, dy = cos(radians(angle)), sin(radians(angle))
        hits = []

        for prism in prisms:
            px, py = prism["x"] - x, prism["y"] - y
            forward = px * dx + py * dy
            sideways = abs(px * dy - py * dx)
            if forward > 1e-6 and sideways < 1e-3 * max(1, forward):
                hits.append((forward, prism))

        if not hits:
            return sequence

        prism = min(hits, key=lambda hit: hit[0])[1]
        sequence.append(prism["id"])
        x, y = prism["x"], prism["y"]
        angle = (angle + prism["angle"]) % 360