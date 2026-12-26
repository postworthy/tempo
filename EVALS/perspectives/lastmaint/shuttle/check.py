import sys
from itertools import product
from pathlib import Path

phase, root = sys.argv[1:]
sys.path.insert(0, str(Path(root).resolve()))
from board import calls
from rides import connections, destinations, zone
from driver import leg
from signs import signs, terminal_banner

local = {
    "initial": (("pier", "museum", "mill", "park", "lake"), (480, 486, 490, 498, 503)),
    "later": (("pier", "museum", "park", "mill", "lake"), (480, 486, 491, 498, 502)),
}[phase]
service = {"local": local, "express": (("pier", "mill", "lake"), (540, 548, 557))}
stops = (*local[0], "depot", "Park", "")


def check(fn, expected, **kwargs):
    actual = fn(**kwargs)
    if type(actual) != type(expected) or actual != expected:
        raise AssertionError((fn.__name__, kwargs, expected, actual))


tickets = []
for run in ("local", "express", "tour", ""):
    names, times = service.get(run, ((), ()))
    check(calls, list(zip(names, times)), run=run)
    check(signs, sorted(names), run=run)
    check(terminal_banner, {"local": "Lake via Museum", "express": "Lake direct"}.get(run, ""), run=run)
    for origin in stops:
        index = names.index(origin) if origin in names else len(names)
        delta = times[index + 1] - times[index] if index + 1 < len(times) else None
        check(leg, delta, run=run, origin=origin)
        reachable = names[index + 1:] if origin != "park" else ()
        check(destinations, reachable, run=run, origin=origin)
        for end in reachable:
            tickets.append((origin, end, run, times[index], times[names.index(end)]))

for origin in stops:
    check(zone, "river" if origin in ("pier", "museum") else "hills", stop=origin)
for origin, destination, earliest in product(stops, stops, range(479, 560)):
    available = [(r, d, a) for o, e, r, d, a in tickets if (o, e) == (origin, destination) and d >= earliest]
    available.sort(key=lambda t: t[::-1])
    check(connections, available, origin=origin, destination=destination, earliest=earliest)

calls("local").clear()
signs("local").clear()
connections("pier", "lake", 480).clear()
check(calls, list(zip(*local)), run="local")
check(signs, sorted(local[0]), run="local")
check(connections, [("local", 480, local[1][-1]), ("express", 540, 557)],
      origin="pier", destination="lake", earliest=480)
print("PASS", phase)
