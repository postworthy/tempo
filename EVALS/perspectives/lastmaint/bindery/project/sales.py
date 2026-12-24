"""Quote for a single copy in cents. Unknown styles use loose sheets."""


def quote(style, pages, proof=False):
    if proof:
        return 25 + pages * 3
    if style == "saddle":
        return 90 + 28 * ((pages - 1) // 16 + 1)
    if style == "wire":
        return 140 + 7 * ((pages + 1) // 2)
    return 7 * pages
