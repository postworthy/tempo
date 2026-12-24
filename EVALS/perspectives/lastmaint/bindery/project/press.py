"""Press sheets per completed copy. Page counts are positive integers."""


def sheets(style, pages, proof=False):
    if proof:
        return pages
    if style == "saddle":
        return ((pages + 15) // 16) * 4
    if style == "wire":
        return (pages + 1) // 2
    return pages
