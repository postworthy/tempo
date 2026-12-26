"""Driving time to next stop, even at drop-off points."""


def leg(run, origin):
    if run == "local":
        return {"pier": 6, "museum": 4, "mill": 8, "park": 5}.get(origin)
    if run == "express":
        return {"pier": 8, "mill": 9}.get(origin)
    return None
