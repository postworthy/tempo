from pathlib import Path

_BASE = Path(__file__).with_name("project").joinpath("river.py").read_text()

def correct(later: bool):
    src = _BASE
    if later:
        src = src.replace(">= 80", ">= 92").replace(">= 45", ">= 38")
    return {"river.py": src}

def variants(later: bool):
    src = correct(later)["river.py"]
    lo, hi = (38, 92) if later else (45, 80)
    result = {}
    def change(label, old, new):
        assert src.count(old) == 1, old
        result[label] = {"river.py":src.replace(old, new)}
    change("valid", "return self._values.copy()", "return dict(reversed(list(self._values.items())))")
    active = "if token == self._active:"
    change("selection_same", active, "if token == self._active or (self._panel and self._panel[:3] == (*key, 'pending')):")
    change("selection_error", active, "if token == self._active or (cm is None and self._panel and self._panel[2] == 'ready'):")
    change("selection_lower", active, "if token == self._active and (cm is None or version >= self._values.get(key, (0,))[0]):")
    change("selection_retry", "self._requests.pop(token)", "self._requests.pop(token) if cm is not None else self._requests[token]")
    change("selection_retire", "self._panel[:2] == key", "self._panel[1] == gauge")
    change("version_tie", "version <= prior[0]", "(version < prior[0] or (version == prior[0] and prior[1] == _stage(cm)))")
    change("version_late", "prior = self._values.get(key)", "prior = self._values.get(key)\n        if prior and token != self._active:\n            return")
    change("version_retired", "epoch != self._epochs.get(key, 0)", "epoch != self._epochs.get(key, 0) and key not in self._values")
    change("version_scope", "prior = self._values.get(key)", "prior = next((v for k, v in self._values.items() if k[1] == key[1]), None)")
    change("version_failure", "if cm is None:\n            return", "if cm is None:\n            if token == self._active:\n                self._values.pop(key, None)\n            return")
    enqueue = "self._queue[(*key, epoch, version)] = _stage(cm)"
    change("event_repeat", enqueue, "if not prior or prior[1] != _stage(cm):\n            " + enqueue)
    change("event_reuse", enqueue, "if not any(e[:2] == key and e[3] == version for e in self._queue):\n            " + enqueue)
    change("event_selection", enqueue, "if token == self._active or not self._panel or self._panel[2] != 'failed':\n            " + enqueue)
    change("event_retry_order", "                break", "                self._queue[event] = self._queue.pop(event)\n                break")
    change("event_partial", "        for event in tuple(self._queue):\n            if not send((*event, self._queue[event])):\n                break",
           "        for i, event in enumerate(tuple(self._queue)):\n            if not send((*event, self._queue[event])):\n                if i:\n                    del self._queue[event]\n                break")
    change("event_generation", "(*event, self._queue[event])", "(*event[:2], self._epochs.get(event[:2], 0), event[3], self._queue[event])")
    change("policy_panel", '(*key, "ready", _stage(cm))', f'(*key, "ready", _stage(cm - 1 if cm == {lo} else cm))')
    change("policy_map", "(version, _stage(cm))", f"(version, _stage(cm - 1 if cm == {hi} else cm))")
    change("policy_history", enqueue, enqueue.replace("_stage(cm)", f"_stage(cm + 1 if cm == {hi - 1} else cm)"))
    change("policy_floor", f"cm >= {lo}", f"cm >= {lo - 1}")
    return result
