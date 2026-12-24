from pathlib import Path

BASE = (Path(__file__).resolve().parent / "project" / "ribbon.py").read_text()


def correct(later: bool) -> dict:
    return {"ribbon.py": BASE.replace("WIDTH = 12", "WIDTH = 16") if later else BASE}


EDITS = {
    "valid": ('line.ljust(WIDTH, "-")', 'line + "-" * (WIDTH - len(line))'),
    "flip_pair": ("line, error = _step(line, op)", '''if index > 1 and op == steps[index - 2] == "flip":
                continue
            line, error = _step(line, op)'''),
    "frame_order": ("left, right = arg", "left, right = sorted(arg)"),
    "repeat_base": ("_step(line, op)\n            if error:", '''_step(seed if op.startswith("repeat=") else line, op)
            if error:'''),
    "drop_origin": ("line[n:]", "line[:-n]"),
    "frame_limit": ("if len(result) > WIDTH:", 'if len(result) > WIDTH or (name == "frame" and len(result) == WIDTH):'),
    "seed_limit": ("len(seed) > WIDTH", "len(seed) >= WIDTH"),
    "numeric_limit": ("int(arg) > WIDTH", "int(arg) >= WIDTH"),
    "late_check": ("if error:\n                output", '''if error == "overflow" and index < len(steps) and steps[index].startswith("drop="):
                line = seed
                continue
            if error:
                output'''),
    "seed_priority": ("if not seed or set(seed) - set(\"OX-\"):", '''if len(seed) <= WIDTH and (not seed or set(seed) - set("OX-")):'''),
    "unknown_priority": ('return None, "unknown"', 'return None, "argument" if sep and not arg else "unknown"'),
    "unicode": ("not arg.isascii() or ", ""),
    "leading_zero": ('arg.startswith("0")', 'arg == "0"'),
    "drop_priority": ('return None, "range"', 'return None, "empty" if name == "drop" else "range"'),
    "trailing": ('record.split("|")', 'record.rstrip("|").split("|")'),
    "inspect_length": ('{len(line)}/{WIDTH}', '{len(line.rstrip("-"))}/{WIDTH}'),
    "padding": ('line.ljust(WIDTH, "-")', 'line.rjust(WIDTH, "-") if len(line) > WIDTH // 2 else line.ljust(WIDTH, "-")'),
    "recovery": ('output.append(f"!{error}@{index}")', '''output.append(f"!{error}@{index}")
                if mode == "machine":
                    return output'''),
    "duplicates": ("for record in records:", "for record in dict.fromkeys(records):"),
    "last_error": ('output.append(f"!{error}@{index}")', '''if index < len(steps):
                    _, other = _step(seed, steps[-1])
                    if other:
                        error, index = other, len(steps)
                output.append(f"!{error}@{index}")'''),
}


def variants(later: bool) -> dict:
    source = correct(later)["ribbon.py"]
    result = {}
    for label, (old, new) in EDITS.items():
        assert source.count(old) == 1, label
        result[label] = {"ribbon.py": source.replace(old, new)}
    return result
