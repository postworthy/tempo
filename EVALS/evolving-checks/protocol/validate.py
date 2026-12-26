from challenge import correct, variants


def load(files):
    ns = {}
    exec(files["ribbon.py"], ns)
    return ns["convert"]


for later in (False, True):
    w = 16 if later else 12
    cases = {
        "flip_pair": "OX|flip|flip",
        "frame_order": "O|frame=XO",
        "repeat_base": "OX|flip|repeat=2",
        "drop_origin": "OX|drop=1",
        "frame_limit": "O" * (w-2) + "|frame=OX",
        "seed_limit": "O" * w,
        "numeric_limit": f"X|repeat={w}",
        "late_check": "O" * (w-1) + "|frame=OX|drop=2",
        "seed_priority": "X" * w + "?",
        "unknown_priority": "O|turn=",
        "unicode": "O|repeat=٢",
        "leading_zero": "O|repeat=02",
        "drop_priority": f"O|drop={w+1}",
        "trailing": "X|flip|",
        "inspect_length": "OX|flip|frame=--",
        "padding": "O" * (w-1),
        "recovery": ["X|flip=1", "O"],
        "duplicates": ["X", "X"],
        "last_error": "O|flip|drop=1|repeat=0",
    }
    ref = load(correct(later))
    pool = {k: load(v) for k,v in variants(later).items()}
    assert set(pool) == set(cases) | {"valid"}
    for label, record in cases.items():
        mode = "machine" if label in ("recovery", "padding") else "inspect"
        inputs = record if isinstance(record, list) else [record]
        expected = ref(inputs, mode)
        killed = [k for k,f in pool.items() if f(inputs, mode) != expected]
        assert killed == [label], (label, killed)
    print(w, len(cases), "isolated witnesses passed")
