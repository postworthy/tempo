"""Signage vendor expects stop codes in alphabetical order."""


def signs(run):
    if run == "local":
        return ["lake", "mill", "museum", "park", "pier"]
    if run == "express":
        return ["lake", "mill", "pier"]
    return []


def terminal_banner(run):
    return {"local": "Lake via Museum", "express": "Lake direct"}.get(run, "")
