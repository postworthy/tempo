"""Transfer inventory tags between handheld readers."""

_LIMIT = 12


def _read(row):
    version, sep, body = row.partition("|")
    if version not in ("L", "N"):
        return None, "version"
    if not sep or not body or "|" in body:
        return None, "frame"
    if version == "L":
        return body.replace("+", " "), None

    pieces = body.split("%")
    name = pieces[0]
    for piece in pieces[1:]:
        char = {"25": "%", "7C": "|"}.get(piece[:2])
        if char is None:
            return None, "escape"
        name += char + piece[2:]
    return name, None


def _write(name, target):
    if target == "L":
        if "+" in name or "|" in name:
            return None
        return name.replace(" ", "+")
    return name.replace("%", "%25").replace("|", "%7C")


def transfer(rows, target):
    sent, retry, seen = [], [], set()
    left = 2 * _LIMIT
    for index, row in enumerate(rows):
        name, error = _read(row)
        if not error:
            body = _write(name, target)
            if body is None:
                error = "unsupported"
            else:
                cost = len(body.encode("utf-8"))
                if cost > _LIMIT:
                    error = "wide"
                elif name in seen:
                    error = "repeat"
                elif cost > left:
                    error = "full"
        if error:
            retry.append((index, error, row))
        else:
            sent.append(target + "|" + body)
            seen.add(name)
            left -= cost
    return {"sent": sent, "retry": retry, "left": left, "ready": left >= _LIMIT}
