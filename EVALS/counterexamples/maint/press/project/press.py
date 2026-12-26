"""Print room finish options. Prices are integer cents."""


def menu(machine):
    if machine == "bench":
        return [("plain", "No finish"), ("silk", "Silk coat")]
    if machine == "line":
        return [("plain", "No finish"), ("gloss", "Gloss coat")]
    raise ValueError(machine)


def charge(finish, sheets):
    if finish == "plain":
        return 0
    if finish == "silk":
        return 60 + 2 * sheets
    if finish == "gloss":
        return 80 + 3 * sheets
    raise ValueError(finish)


def docket(machine, finish, sheets):
    labels = dict(menu(machine))
    if finish not in labels:
        raise ValueError(finish)
    return f"{labels[finish]} x{sheets} / {charge(finish, sheets)}c"
