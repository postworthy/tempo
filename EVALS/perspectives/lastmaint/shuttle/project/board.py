"""Daily departure board. Times are integer minutes after midnight."""


def calls(run):
    if run == "local":
        return [("pier", 480), ("museum", 486), ("mill", 490),
                ("park", 498), ("lake", 503)]
    if run == "express":
        return [("pier", 540), ("mill", 548), ("lake", 557)]
    return []
