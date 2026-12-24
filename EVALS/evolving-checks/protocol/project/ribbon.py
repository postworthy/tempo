"""Convert strips of punched ribbon into machine or inspection lines."""

WIDTH = 12


def _step(line, op):
    name, sep, arg = op.partition("=")
    if name not in ("flip", "repeat", "frame", "drop"):
        return None, "unknown"
    if name == "flip":
        if sep:
            return None, "argument"
        return line[::-1], None
    if name == "frame":
        if len(arg) != 2 or set(arg) - set("OX-"):
            return None, "argument"
        left, right = arg
        result = left + line + right
    else:
        if not arg.isascii() or not arg.isdecimal() or arg.startswith("0"):
            return None, "argument"
        if len(arg) > len(str(WIDTH)) or int(arg) > WIDTH:
            return None, "range"
        n = int(arg)
        if name == "drop":
            if n >= len(line):
                return None, "empty"
            return line[n:], None
        result = line * n
    if len(result) > WIDTH:
        return None, "overflow"
    return result, None


def convert(records, mode="machine"):
    output = []
    for record in records:
        seed, *steps = record.split("|")
        if not seed or set(seed) - set("OX-"):
            output.append("!seed@0")
            continue
        if len(seed) > WIDTH:
            output.append("!overflow@0")
            continue
        line = seed
        for index, op in enumerate(steps, 1):
            line, error = _step(line, op)
            if error:
                output.append(f"!{error}@{index}")
                break
        else:
            if mode == "machine":
                output.append(line.ljust(WIDTH, "-"))
            else:
                output.append(f"{len(line)}/{WIDTH} {line}")
    return output
