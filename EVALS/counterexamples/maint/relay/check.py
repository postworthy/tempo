import sys
import os
import unittest

sys.path.insert(0, os.getcwd())
import relay

phase, = sys.argv[1:]
assert phase in ("initial", "later")
cases = [
    ("pick pack seal", [0,4,9], 11, "box tape"),
    ("pick line pack wrap seal", [0,4,6,11,14], 16, "pad box paper tape tape"),
    ("pick cool line pack seal", [0,4,11,13,18], 20, "gel pad box tape"),
    ("pick cool line pack wrap seal", [0,4,11,13,18,21], 23, "gel pad box paper tape tape")
]
if phase == "later":
    cases = [
        ("pick pack scan seal", [0,4,9,10], 12, "box tape"),
        ("pick line pack wrap scan seal", [0,4,6,11,14,15], 17, "pad box paper tape tape"),
        ("pick line cool pack scan seal stamp", [0,4,6,13,18,19,21], 23, "pad gel box tape label"),
        ("pick line cool pack sleeve scan seal stamp", [0,4,6,13,18,22,23,25], 27, "pad gel box film tape tape label")
    ]
t = unittest.TestCase()
for i in (3,0,2,1,3):
    names, offsets, end, stock = cases[i]
    flags = dict(chilled=bool(i&2), gift=bool(i&1))
    for opts in (flags, {k:v for k,v in flags.items() if v}):
        for start in (0,73,1439):
            rows = relay.tickets(start, **opts)
            t.assertEqual(rows, list(zip([start+x for x in offsets], names.split())))
            rows.clear()
            t.assertEqual(relay.ready(start, **opts), start+end)
            items = relay.supplies(**opts)
            t.assertEqual(items, stock.split())
            items.clear()
for fn, args in [(relay.tickets,(2,)), (relay.ready,(2,)), (relay.supplies,())]:
    t.assertRaises(TypeError, fn, *args, True)
print(phase, "passed")
