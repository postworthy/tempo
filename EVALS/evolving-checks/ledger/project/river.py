"""Manual completion adapter for an in-memory river monitor."""


def _stage(cm):
    if cm >= 80:
        return "close"
    if cm >= 45:
        return "watch"
    return "clear"


class Monitor:
    def __init__(self):
        self._epochs = {}
        self._requests = {}
        self._serial = 0
        self._active = None
        self._panel = None
        self._values = {}
        self._queue = {}

    def request(self, basin, gauge):
        key = basin, gauge
        self._serial += 1
        token = self._serial
        self._requests[token] = key, self._epochs.get(key, 0)
        self._active = token
        self._panel = (basin, gauge, "pending", None)
        return token

    def finish(self, token, version, cm):
        if token not in self._requests:
            return
        key, epoch = self._requests.pop(token)
        if epoch != self._epochs.get(key, 0):
            return
        if token == self._active:
            self._panel = (*key, "failed", None) if cm is None else (*key, "ready", _stage(cm))
        if cm is None:
            return
        prior = self._values.get(key)
        if prior is not None and version <= prior[0]:
            return
        self._values[key] = (version, _stage(cm))
        self._queue[(*key, epoch, version)] = _stage(cm)

    def replace(self, basin, gauge):
        key = basin, gauge
        self._epochs[key] = self._epochs.get(key, 0) + 1
        self._values.pop(key, None)
        if self._panel and self._panel[:2] == key:
            self._panel = None
            self._active = None

    def panel(self):
        return self._panel

    def readings(self):
        return self._values.copy()

    def deliver(self, send):
        for event in tuple(self._queue):
            if not send((*event, self._queue[event])):
                break
            del self._queue[event]
