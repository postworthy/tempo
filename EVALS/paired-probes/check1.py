from check import A, B, T, L, R, Loan, Rate, Archive, Correction, Decimal, done, views

room = Loan("2", "a", "07", A, "room")
rates = (R, Rate("a", "room", A, Decimal(".75")),
         Rate("a", "room", T, Decimal("1.25")))
for status in ("returned", "active", "void"):
    events = (Correction("2", T, "12", status), Correction("2", T, "11", "returned"))
    award = (100, 2) if status == "returned" else (25, 1)
    views(status, Archive((L, room), events, rates), [("a", "07", *award)])
views("untouched", Archive((room,), (), rates), [])
views("next month", Archive((room,), (Correction("2", B, "1", "returned"),), rates), [])
views("standalone", Archive((room,), (Correction("2", T, "1", "returned"),), rates),
      [("a", "07", 75, 1)])
done()
