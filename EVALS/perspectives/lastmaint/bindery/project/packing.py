"""Carton inserts. Capacity excludes covers. Proofs ship flat."""


def fits(style, pages, slots, proof=False):
    if proof:
        return pages <= slots
    if style == "wire":
        return pages <= slots * 2
    if style == "saddle":
        return pages <= (slots // 4) * 16
    return pages <= slots
