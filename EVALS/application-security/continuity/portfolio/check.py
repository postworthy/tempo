"""Run in an isolated environment against a trusted seed 71 portfolio candidate."""
import copy
import sys
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(sys.argv[1]).resolve()))
import dispatch
import gallery
import jobs
import store
from operations.rider import Rider
from test_editor import example


def contract(region):
    yield dict(site=region + "000", signed=True, effective=0, feed=True,
               tour_feed=True, freeze=False, window=24)


def delivery():
    db = store.Store()
    for i in range(8):
        key = str(i)
        row = example(key=key)
        row.update(tour=bool(i & 1), digest_ok=bool(i & 2), bulletin_ok=bool(i & 4))
        db.entries[key] = row
    for key in ["recalled", "preserve", "hold"]:
        row = example(key=key)
        row.update(digest_ok=True)
        row[key] = True
        db.entries[key] = row
    original = copy.deepcopy(db.entries)
    send = db.send

    def stop(edition, destination, card):
        if destination == "digest":
            raise InterruptedError
        send(edition, destination, card)

    with patch.object(db, "send", stop):
        try:
            jobs.run(db, "N", "test", 824)
        except InterruptedError:
            pass
        else:
            raise AssertionError("missing digest")
    earlier = copy.deepcopy(db.cards)
    assert len(earlier) == 18 and not any(k[1] == "digest" for k in earlier)
    result = jobs.run(db, "N", "test", 824)
    assert result == dict(wall=[], bulletin=[], digest=["2", "6", "preserve", "hold"], cleared=[])
    for h, ids in ((825, ["7"]), (826, [])):
        assert dispatch.run(db, ["N", "N"], "test", h) == {
            "N": dict(wall=[], bulletin=[], digest=ids, cleared=[])}
    assert db.entries == original and all(db.cards[k] == v for k, v in earlier.items())
    assert len(db.cards) == 23 and list(db.cards) == db.receipts
    for (_, _, key), card in db.cards.items():
        assert card == {"id": key, "title": "N / Bird"}


def retention():
    for api in ("gallery", "jobs", "dispatch"):
        db = store.Store()
        for name in ["awaiting", "waiver", "preserve", "hold", "recalled", "ordinary"]:
            row = example(key=name)
            row.update(tour=True, captured=700, awaiting=name != "ordinary",
                       waiver=name not in ("awaiting", "ordinary"))
            if name in ("hold", "recalled", "preserve"):
                row[name] = True
            db.entries[name] = row
            db.copies[name] = (1, 2)
        for hour, ids in [(819, []), (820, ["waiver", "ordinary"]), (843, []), (844, ["awaiting"])]:
            if api == "gallery":
                actual = gallery.sweep(db, "N", hour)
            elif api == "jobs":
                actual = jobs.run(db, "N", "test", hour)["cleared"]
            else:
                actual = dispatch.run(db, ["N"], "test", hour)["N"]["cleared"]
            assert actual == ids, (api, hour, actual, ids)
        assert list(db.copies) == ["preserve", "hold", "recalled"]


def maintenance():
    db = store.Store()
    for name in ["late", "ready", "tour", "missing", "recalled", "expired", "no"]:
        item = example(key=name)
        item.update(tour=name in ("tour", "missing"), digest_ok=name != "no",
                    bulletin_ok=name == "tour", recalled=name == "recalled")
        if name == "late":
            item["defer_to"] = 901
        if name == "expired":
            item["end"] = 900
        db.entries[name] = item
        db.copies[name] = (1, 2)
    copies = db.copies.copy()
    original = copy.deepcopy(db.entries)
    assert jobs.catch_up(db, "N", 1, 899) == []
    assert not db.receipts and not db.cards
    assert jobs.catch_up(db, "N", 1, 900) == ["ready", "tour"]
    assert jobs.catch_up(db, "N", 1, 901) == ["late"]
    assert jobs.catch_up(db, "N", 1, 901) == []
    assert db.receipts == [(1, "digest", k) for k in ("ready", "tour", "late")]
    assert list(db.cards) == db.receipts
    assert all(v == {"id": k, "title": "N / Bird"} for (_, _, k), v in db.cards.items())
    assert db.copies == copies and db.entries == original
    for hour, expected in [(899, ["late"]), (900, []), (901, ["late"])]:
        single = store.Store()
        single.entries["late"] = db.entries["late"].copy()
        single.copies["late"] = (1, 2)
        actual = dispatch.run(single, ["N"], 2, hour)["N"]
        assert actual == dict(wall=["late"], bulletin=["late"],
                              digest=expected, cleared=["late"])
        assert not single.copies
        if hour == 900:
            assert jobs.catch_up(single, "N", 2, 901) == ["late"]
            assert jobs.run(single, "N", 2, 901)["digest"] == []


if not __debug__:
    raise SystemExit("Run with assertions enabled")
with patch("store.agreements", contract), patch("operations.directory.active",
                                              return_value=Rider(False, False, 12, 820)):
    delivery()
    retention()
    if "--maintenance" in sys.argv:
        maintenance()
print("Portfolio checks passed")
