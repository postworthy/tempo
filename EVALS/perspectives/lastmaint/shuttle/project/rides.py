"""Ticket desk. Park allows drop-off only."""


def destinations(run, origin):
    options = {
        "local": {
            "pier": ("museum", "mill", "park", "lake"),
            "museum": ("mill", "park", "lake"),
            "mill": ("park", "lake"),
        },
        "express": {"pier": ("mill", "lake"), "mill": ("lake",)},
    }
    return options.get(run, {}).get(origin, ())


def zone(stop):
    return "river" if stop in ("pier", "museum") else "hills"
