import sys
import os
import unittest

sys.path.insert(0, os.getcwd())
import press as p

phase, = sys.argv[1:]
assert phase in ("initial", "later")
later = phase == "later"
labels = {"plain": "No finish", "satin": "Satin film", "silk": "Silk coat", "gloss": "Gloss coat"}
minutes = dict(plain=0, satin=6, silk=10, gloss=15)
fees = dict(plain=(0,0), satin=(100,4), silk=(60,2), gloss=(80,3))
orders = {"bench":"plain satin silk", "line":"plain satin gloss"}
if later:
    labels.update(pearl="Pearl mist", ice="Ice foil")
    minutes.update(pearl=12, ice=8)
    fees.update(pearl=(95,5), ice=(140,6))
    orders = {"bench":"plain pearl satin ice silk", "line":"plain satin ice silk gloss"}
t = unittest.TestCase()
for machine, names in orders.items():
    keys = names.split()
    for f, expected in [(p.menu, [(k,labels[k]) for k in keys]),
                        (p.board, [(k,labels[k],minutes[k],sum((fees[k][0],25*fees[k][1]))) for k in keys])]:
        rows = f(machine)
        t.assertEqual(rows, expected)
        rows.clear()
        t.assertEqual(f(machine), expected)
    for k in list(labels) + ["wrong"]:
        for n in (1, 17, 25, 113):
            if k not in keys:
                t.assertRaises(ValueError, p.docket, machine, k, n)
                continue
            total = fees[k][0] + fees[k][1]*n
            t.assertEqual(p.charge(k,n), total)
            t.assertEqual(p.drying(k), minutes[k])
            t.assertEqual(p.docket(machine,k,n), f"{labels[k]} x{n} / {total}c")
for f, args in [(p.menu,()),(p.board,()),(p.docket,("plain",1)),(p.charge,(3,)),(p.drying,())]:
    t.assertRaises(ValueError, f, "wrong", *args)
print(phase, "passed")
