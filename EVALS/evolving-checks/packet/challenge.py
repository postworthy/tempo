from pathlib import Path

_BASE = (Path(__file__).resolve().parent / 'project' / 'relay.py').read_text()


def correct(later: bool) -> dict:
    return {'relay.py': _BASE.replace('_LIMIT = 12', '_LIMIT = 17') if later else _BASE}


def variants(later: bool) -> dict:
    src = correct(later)['relay.py']
    changes = {
        'valid': ('cost = len(body.encode("utf-8"))', 'cost = len(bytes(body, encoding="utf8"))'),
        'recursive': ('return name, None', 'return name.replace("%7C", "|"), None'),
        'legacy': ('return body.replace("+", " "), None', 'return body.replace("+", " ").replace("%25", "%"), None'),
        'adjacent': ('name += char + piece[2:]', 'if name.endswith(char) and len(piece) == 2:\n            continue\n        name += char + piece[2:]'),
        'spaces': ('return name.replace(" ", "+")', 'return name.replace(" ", "+", 1)'),
        'mixed': ('if body is None:', 'if target == "N" and row.startswith("L|") and "+" in row:\n                body = name\n            if body is None:'),
        'frame': ('if not sep or not body or "|" in body:', 'if version == "N" and body.endswith("%"):\n        return None, "escape"\n    if not sep or not body or "|" in body:'),
        'unsupported': ('error = "unsupported"', 'error = "wide" if len(name.encode()) > _LIMIT else "unsupported"'),
        'priority': ('elif name in seen:', 'elif name in seen and cost <= left:'),
        'oversize': ('error = "wide"', 'error = "full" if cost > left and sent else "wide"'),
        'expanded': ('if cost > _LIMIT:', 'if len(name.encode()) > _LIMIT:'),
        'unicode': ('if cost > _LIMIT:', 'if len(body) > _LIMIT:'),
        'exact': ('elif cost > left:', 'elif cost >= left:'),
        'ready': ('left >= _LIMIT', 'left > _LIMIT'),
        'debit': ('left -= cost', 'left -= len(body)'),
        'reserve': ('retry.append((index, error, row))', 'if error == "full":\n                seen.add(name)\n            retry.append((index, error, row))'),
        'alias': ('elif name in seen:', 'elif (name, row[:1]) in seen:'),
        'retry': ('retry.append((index, error, row))', 'retry.append((index, error, row.rstrip()))'),
        'collapse': ('retry.append((index, error, row))', 'if not retry or retry[-1][2] != row:\n                retry.append((index, error, row))'),
        'offset': ('retry.append((index, error, row))', 'retry.append((len(sent) if retry and sent and retry[-1][0] < index - 1 else index, error, row))'),
    }
    out = {}
    for label, (old, new) in changes.items():
        assert src.count(old) == 1
        code = src.replace(old, new)
        if label == 'alias':
            code = code.replace('seen.add(name)', 'seen.add((name, row[:1]))')
        if label == 'valid':
            code = code.replace('_LIMIT', '_WIDTH').replace('_read', '_unpack').replace('_write', '_format').replace('left >= _WIDTH', '_WIDTH <= left')
        out[label] = {'relay.py': code}
    return out
