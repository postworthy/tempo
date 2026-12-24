"""What the operator must add before binding."""


def blank_pages(style, pages, proof=False):
    if proof:
        return 0
    multiple = {"wire": 2, "saddle": 16}.get(style, 1)
    return -pages % multiple


def staples(style, pages, proof=False):
    if proof or style != "saddle":
        return 0
    return 3 if pages > 48 else 2
