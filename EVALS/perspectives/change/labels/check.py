import runpy
import sys

if len(sys.argv) != 3 or sys.argv[1] not in ("initial", "later"):
    sys.exit("usage: check.py initial|later MODULE_PATH")
later = sys.argv[1] == "later"
labels = runpy.run_path(sys.argv[2])


def field(text):
    if later:
        return "%d:%s" % (len(text.encode("utf8")), text)
    return "".join({"%": "%25", "|": "%7C"}.get(c, c) for c in text)


def check(name, args, marker, fields):
    want = "|".join([marker, args[0], *map(field, fields)])
    got = labels[name](*args)
    assert got == want, (name, args, got, want)


samples = ["", "a", "%7C||%", "é|", "🌱", "e\u0301", "12:a\n", "東京%"]
for code in ("", "A%25", "é:02"):
    check("barcode", (code,), "B", [])
    check("crate", (code,), "C", [])
    check("crate", (code, None), "C", [])
    for index, text in enumerate(samples):
        city = samples[index - 1]
        check("shelf", (code, text), "S", [text])
        check("crate", (code, text), "C", [text])
        check("parcel", (code, text, city), "P", [text, city])
        for note in [None, *samples]:
            fields = [text, city] + ([] if note is None else [note])
            check("parcel", (code, text, city, note), "P", fields)
    for titles in ([], [""], samples + samples[::-1]):
        check("bundle", (code, iter(titles)), "T", titles)
        check("bundle", (code, list(titles)), "T", titles)
print(sys.argv[1], "passed")
